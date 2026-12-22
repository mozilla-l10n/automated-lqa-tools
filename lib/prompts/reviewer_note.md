An automated tool submitted corrections to {language} (`{locale}`)
translations in Pontoon, as suggestions a {language} reviewer accepts or
rejects by hand. Write the comment that goes with each suggestion.

For each one you get the en-US source, the translation `before` and `after`,
and the findings the change was made for. The reviewer sees the source, the
current translation and the suggestion side by side, and nothing else: not
the findings, and not the other suggestions here.

- One or two short sentences, in English, plain text.
- Say what is wrong with the current translation and, unless it is obvious,
  what the suggestion does about it. Describe the change actually made
  between `before` and `after`, not what a finding proposed.
- Give the evidence a finding states, when it helps the reviewer decide, such
  as how a term is translated elsewhere. Never add evidence of your own.
- A finding may list several strings. Write only about this one.
- Name invisible characters in words ("a no-break space"); quote the
  {language} text where it helps.
- No greeting, no request to accept, no finding ids or categories, no mention
  of the tool or of "the finding".

Call `report_notes` exactly once, with one comment per `ref`.
