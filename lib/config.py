"""Configuration and path helpers.

One project = one directory next to this repo's root (``firefox/``), holding
its own config, prompts, locale instructions, state and reports. Adding a
second project means adding a sibling directory, not touching this module.
"""

from __future__ import annotations

import glob
import os
from dataclasses import dataclass
from fnmatch import fnmatch

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The mode recorded for a run that skipped the model. Lives here because the
# runner writes it, and the report and the cross-locale page both have to
# recognise it and say so rather than print "baseline" over an unread tree.
CHECKS_ONLY = "checks-only"


@dataclass
class Project:
    """One automation: its config, prompts, locale instructions and state.

    Everything format-agnostic lives in ``lib/``; a project directory holds
    only what differs -- its configuration, its prompts, and the checks that
    are specific to its file format.
    """

    name: str
    root: str
    data: dict
    _baseline_override: str = ""

    # --- config accessors -------------------------------------------------
    @property
    def locales(self) -> list[str]:
        return list(self.data.get("locales", []))

    @property
    def extensions(self) -> list[str]:
        return list(self.data.get("extensions", [".ftl"]))

    @property
    def exclude(self) -> list[str]:
        return list(self.data.get("exclude", []))

    @property
    def llm(self) -> dict:
        return dict(self.data.get("llm", {}))

    def locale_subpath(self, locale: str) -> str:
        """Where a locale's tree sits in the localization repository.

        ``{locale}`` is the Mozilla code as configured (``pt-BR``);
        ``{locale_underscore}`` is the same code with underscores
        (``pt_BR``), which is how fxa-content-server-l10n names its
        directories. Everything else -- state, reports, Pontoon -- keeps
        the Mozilla code; only the path on disk changes.
        """
        return self.data["repos"]["l10n"]["locale_path"].format(
            locale=locale, locale_underscore=locale.replace("-", "_"),
        )

    def source_subpath(self) -> str:
        """Where the reference tree sits inside the source repository.

        Empty for Firefox, whose reference is a repository of its own;
        ``locale/en`` for Mozilla accounts, whose reference sits beside the
        locales. Only the mirrored layout reads it.
        """
        return (self.data["repos"].get("source") or {}).get("locale_path", "")

    def variant_of(self, locale: str) -> str | None:
        """The source locale this one is a variant of, if any."""
        return (self.data.get("variants") or {}).get(locale)

    def is_variant(self, locale: str) -> bool:
        return self.variant_of(locale) is not None

    def pontoon_readonly(self, locale: str) -> bool:
        """Whether the locale is read-only in this project's Pontoon projects.

        Pontoon's API does not say: an upload is simply refused with 403. So
        it is listed in config, and nothing is asked of the model for a
        locale whose fixes could never be sent.
        """
        return locale in (self.data.get("pontoon") or {}).get("readonly_locales", [])

    def check_skipped(self, check: str, locale: str) -> bool:
        ov = self.data.get("check_overrides", {}).get(check, {})
        return locale in ov.get("skip_locales", [])

    def check_skips_path(self, check: str, rel: str) -> bool:
        ov = self.data.get("check_overrides", {}).get(check, {})
        return any(fnmatch(rel, pat) for pat in ov.get("skip_paths", []))

    @property
    def systemic_threshold(self) -> int:
        return int(self.data.get("systemic_threshold", 25))

    # --- paths ------------------------------------------------------------
    def state_dir(self, locale: str) -> str:
        return os.path.join(self.root, "state", locale)

    def locale_dir(self, locale: str) -> str:
        return os.path.join(self.root, "locales", locale)

    # Reports live at the repository root, grouped by locale rather than by
    # project: reports/it/firefox.md beside reports/it/android.md. A locale
    # usually has one team, and they want everything about their language in
    # one place rather than split across project directories.
    @property
    def reports_root(self) -> str:
        return os.path.join(REPO_ROOT, "reports")

    def report_path(self, locale: str) -> str:
        return os.path.join(self.reports_root, locale, f"{self.name}.md")

    @property
    def summary_path(self) -> str:
        return os.path.join(self.reports_root, f"{self.name}.md")

    @property
    def tools_dir(self) -> str:
        return os.path.join(self.root, "tools")

    @property
    def display_name(self) -> str:
        """What to call this project in a report heading.

        Falls back to the directory name capitalized, which is right for
        `firefox` and `android` but renders `firefox_ios` as "Firefox_ios".
        """
        return self.data.get("display_name") or self.name.capitalize()

    @property
    def supports_agent_baseline(self) -> bool:
        """Can a subagent be handed readable slices of this project?

        False where a locale is one large file and no partition can make it
        smaller -- an XLIFF holding every string, for instance.
        """
        return bool(self.data.get("supports_agent_baseline", True))

    @property
    def baseline_strategy(self) -> str:
        """How a from-scratch review is run: "agent" or "batched".

        "agent" gives a subagent whole files to read, which is what the
        manual Firefox reviews did and what catches drift across a surface.
        It needs files small enough to read. Android's Fenix resource holds
        thousands of strings, so that project batches instead.
        """
        return self._baseline_override or self.data.get("baseline", "agent")

    @property
    def checks(self) -> list[str]:
        """Checks this project runs, in report order."""
        return list(self.data.get("checks", []))

    def prompt(self, name: str) -> str:
        with open(os.path.join(self.root, "prompts", name), encoding="utf-8") as fh:
            return fh.read()

    def conventions(self, locale: str) -> str:
        path = os.path.join(self.locale_dir(locale), "conventions.md")
        if not os.path.exists(path):
            return ""
        with open(path, encoding="utf-8") as fh:
            return fh.read()


def project_names() -> list[str]:
    """Every project: the directories with a ``config.yaml``."""
    return sorted(os.path.basename(os.path.dirname(p))
                  for p in glob.glob(os.path.join(REPO_ROOT, "*", "config.yaml")))


def load(project: str = "firefox", root: str | None = None) -> Project:
    root = root or os.path.join(REPO_ROOT, project)
    with open(os.path.join(root, "config.yaml"), encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    p = Project(name=project, root=root, data=data)
    _check_prompts(p)
    return p


def _check_prompts(project: Project) -> None:
    """Every prompt the config commits to must exist, checked up front.

    A prompt is opened at the moment the reviewer is about to be called,
    which for a from-scratch run is after the whole tree has been parsed and
    checked -- and for a variant, after every other locale has already
    finished. Android declared `variants:` without shipping
    `variant_review.md` and the two en-* locales died there, one at a time,
    with nothing written. Missing files are a configuration error and belong
    at load, next to the unknown-check error.
    """
    needed = ["incremental_review.md", "finding_schema.json"]
    if project.data.get("variants"):
        needed.append("variant_review.md")
    missing = [
        name for name in needed
        if not os.path.exists(os.path.join(project.root, "prompts", name))
    ]
    if missing:
        raise SystemExit(
            f"{project.name}/prompts/: missing {', '.join(missing)}. "
            "A project that declares `variants:` needs variant_review.md; "
            "every project needs incremental_review.md and "
            "finding_schema.json."
        )
