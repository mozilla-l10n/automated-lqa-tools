// Exercise app.js against a minimal DOM.
//
// The build script is Python and is checked by running it; this covers the
// part of the site that is not: the dropdown logic, and the in-page links of
// the table of contents, which have to coexist with a hash router. Coverage is ragged --
// not every project reviews every locale -- so the project list depends on
// the locale, and moving to a locale that lacks the current project must
// fall back instead of requesting a report that does not exist. That is easy
// to get wrong and invisible until someone clicks it.
//
// Reads _site/ off disk rather than over HTTP, so it needs no server:
//
//     python site/build.py && node site/selftest.mjs
import fs from 'node:fs';
const src = fs.readFileSync(new URL('app.js', import.meta.url), 'utf8');

const BASE = new URL('../_site/', import.meta.url).pathname;
// Without this the missing build surfaces as a TypeError thrown from inside
// app.js on a manifest that was never fetched, which reads as a bug in the
// page rather than a step that did not run.
if (!fs.existsSync(BASE + 'index.json')) {
  console.error(`No build at ${BASE} -- run: python site/build.py`);
  process.exit(1);
}
const mk = (tag) => ({tag, children:[], value:'', textContent:'', disabled:false,
  replaceChildren(...c){this.children=c;}, appendChild(c){this.children.push(c);},
  prepend(c){this.children.unshift(c);},
  addEventListener(n,f){(this.on ||= {})[n]=f;}, get options(){return this.children;}});
const els = {locale:mk('select'), project:mk('select'), report:mk('main'),
             status:mk('span'), generated:mk('span')};
// Elements inside a report, for the in-page link tests.
const inReport = {};
globalThis.document = {
  getElementById:(id)=>({locale:els.locale,project:els.project,report:els.report,
                         status:els.status,generated:els.generated}[id] ?? inReport[id]),
  createElement:(t)=>mk(t), title:'',
};
globalThis.location = {hash:''};
globalThis.history = {pushState:(a,b,h)=>{location.hash=h;}, replaceState:(a,b,h)=>{location.hash=h;}};
const listeners={};
globalThis.window = {addEventListener:(n,f)=>{listeners[n]=f;}};
globalThis.fetch = async (u) => {
  const p = BASE + u;
  if (!fs.existsSync(p)) return { ok: false, status: 404, text: async () => '', json: async () => ({}) };
  const body = fs.readFileSync(p, 'utf8');
  return { ok: true, status: 200, text: async () => body, json: async () => JSON.parse(body) };
};
eval(src);
await new Promise(r=>setTimeout(r,600));

const opts = (s)=>s.children.map(o=>o.value);
let fail=0;
const check=(ok,label)=>{console.log(`  ${ok?'PASS':'FAIL'}  ${label}`); if(!ok)fail++;};

// Which locale is the ragged one moves as coverage fills in -- iOS gained
// eighteen locales in one run and the case that used to be cs became fy-NL.
// So read the shape out of the manifest the page itself is driven by rather
// than pinning locale codes here: what is being tested is the fallback, not
// who happens to need it today.
const manifest = JSON.parse(fs.readFileSync(BASE + 'index.json', 'utf8'));
const PROJECTS = Object.keys(manifest.projects).sort();
const covered = Object.entries(manifest.locales);
const [PARTIAL, PARTIAL_HAS] = covered.find(([, p]) => p.length < PROJECTS.length) || [];
const MISSING = PARTIAL && PROJECTS.find((p) => !PARTIAL_HAS.includes(p));

console.log('The page, driven through app.js\n');
console.log('Initial state');
check(opts(els.locale)[0]==='all', 'locale dropdown leads with "all"');
check(opts(els.locale).length===covered.length+1,
      `${covered.length} locales plus All (${opts(els.locale).length})`);
check(location.hash==='#/bot', `lands on the suggestion bot page (${location.hash})`);
check(els.report.innerHTML.includes('Pontoon suggestion bot'), 'and renders it');
check(els.project.value==='' && !els.project.disabled,
      'the project dropdown waits for a choice instead of preselecting one');
els.project.value=PROJECTS[0]; await els.project.on.change(); await new Promise(r=>setTimeout(r,200));
check(location.hash===`#/all/${PROJECTS[0]}`, `choosing a project opens its summary (${location.hash})`);

console.log('\nLocale overview');
const [ANY, ANY_HAS] = covered.find(([, p]) => p.length > 1);
els.locale.value=ANY; await els.locale.on.change(); await new Promise(r=>setTimeout(r,200));
check(location.hash===`#/${ANY}` && els.project.value==='',
      `picking a locale opens its overview, whatever was open before (${location.hash})`);
check(ANY_HAS.every((p) => els.report.innerHTML.includes(`href="#/${ANY}/${p}"`)),
      'which links to every report the locale has');
els.project.value=ANY_HAS[0]; await els.project.on.change(); await new Promise(r=>setTimeout(r,200));
check(location.hash===`#/${ANY}/${ANY_HAS[0]}`, 'a project is one choice away');
els.project.value=''; await els.project.on.change(); await new Promise(r=>setTimeout(r,200));
check(location.hash===`#/${ANY}`, 'and so is the way back');
location.hash=`#/${ANY}`; els.report.innerHTML=''; await listeners.hashchange();
await new Promise(r=>setTimeout(r,200));
check(els.report.innerHTML.includes('Open findings by product'), 'the overview has its own link');
els.locale.value='all'; await els.locale.on.change(); await new Promise(r=>setTimeout(r,200));
check(location.hash==='#/bot', 'All locales opens the landing page');
// The number a reader follows a link for has to be the one they find there.
const differing = covered.flatMap(([loc, ps]) => {
  const page = fs.readFileSync(`${BASE}r/${loc}/index.html`, 'utf8');
  return ps.filter((p) => {
    const row = page.match(new RegExp(`href="#/${loc}/${p}">[^<]*</a></td><td class="num">([\\d,]+)<`));
    const head = fs.readFileSync(`${BASE}r/${loc}/${p}.html`, 'utf8')
      .match(/<h2[^>]*>3\. Open findings \(([\d,]+)\)/);
    return !row || !head || row[1].replace(/,/g, '') !== head[1].replace(/,/g, '');
  }).map((p) => `${loc}/${p}`);
});
check(!differing.length, `every open count matches its report (${differing.slice(0, 5).join(', ')})`);

console.log('\nRagged coverage');
if (!PARTIAL) {
  // Not a pass: with coverage this shape the fallback cannot be reached, and
  // counting it as green would read as tested when it is only unexercised.
  console.log(`  SKIP  every locale covers ${PROJECTS.length} projects, `
              + 'so there is no fallback to exercise');
} else {
  location.hash=`#/${PARTIAL}/${MISSING}`; await listeners.hashchange(); await new Promise(r=>setTimeout(r,300));
  check(opts(els.project).length===PARTIAL_HAS.length+1,
        `${PARTIAL} offers its ${PARTIAL_HAS.length} and the overview (${opts(els.project).join(',')})`);
  check(location.hash===`#/${PARTIAL}`, `a project it lacks falls back to the overview (${location.hash})`);
  check(!els.report.innerHTML.includes('No report'), 'and renders it');
}

console.log('\nHash navigation from a link inside a report');
// Somewhere other than where the dropdowns already are, so following the
// hash is what moves them.
const [LINKED, LINKED_HAS] = covered.find(([loc]) => loc !== PARTIAL);
const LINKED_PROJECT = LINKED_HAS[0];
location.hash=`#/${LINKED}/${LINKED_PROJECT}`;
await listeners.hashchange(); await new Promise(r=>setTimeout(r,400));
check(els.locale.value===LINKED && els.project.value===LINKED_PROJECT,
      'dropdowns follow the hash');
check(/<h1[\s>]/.test(els.report.innerHTML), 'and the report is rendered');

console.log('\nTable of contents');
// Every link in it has to land on a heading of the same page, and no heading
// may take an id the page itself uses: app.js finds its controls by id.
const PAGE_IDS = ['locale', 'project', 'report', 'status', 'generated'];
const pages = [...manifest.summaries.map((p) => `r/${p}.html`),
  ...covered.flatMap(([loc, ps]) => ['index', ...ps].map((p) => `r/${loc}/${p}.html`))];
let dangling = [], clashing = [], withToc = 0;
for (const page of pages) {
  const body = fs.readFileSync(BASE + page, 'utf8');
  const ids = new Set([...body.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
  if (body.includes('<nav id="contents"')) withToc++;
  for (const [, id] of body.matchAll(/href="#([^/"][^"]*)"/g)) {
    if (!ids.has(id)) dangling.push(`${page}#${id}`);
  }
  for (const id of PAGE_IDS) if (ids.has(id)) clashing.push(`${page}#${id}`);
}
check(withToc > 0, `pages carry a table of contents (${withToc} of ${pages.length})`);
check(!dangling.length, `every in-page link has a target (${dangling.slice(0, 3).join(', ')})`);
check(!clashing.length, `no heading takes an id the page uses (${clashing.slice(0, 3).join(', ')})`);

const section = {scrolled:false, hasAttribute:()=>false, setAttribute(){}, focus(){},
                 scrollIntoView(){this.scrolled=true;}};
inReport['sec-x'] = section;
els.report.contains = (node) => node === section;
const click = (href) => {
  const ev = {prevented:false, preventDefault(){this.prevented=true;},
              target:{closest:()=>({getAttribute:()=>href})}};
  els.report.on.click(ev);
  return ev;
};
const routeBefore = location.hash;
const inPage = click('#sec-x');
check(inPage.prevented && section.scrolled && location.hash === routeBefore,
      'a contents link scrolls to its section without touching the route');
check(!click('#/all/firefox').prevented, 'while a route link inside a report is left to the router');
check(!click('#nowhere').prevented, 'and a link to an id outside the report is left alone');

console.log('\nBad input');
location.hash=`#/nope/${PROJECTS[0]}`; await listeners.hashchange(); await new Promise(r=>setTimeout(r,300));
check(els.locale.value==='all', 'an unknown locale falls back to All rather than erroring');
location.hash='#/%E0%A4%A/firefox'; await listeners.hashchange(); await new Promise(r=>setTimeout(r,300));
check(els.locale.value==='all', 'a malformed encoded hash falls back rather than breaking navigation');
console.log(`\n${fail} failed`);
process.exit(fail?1:0);
