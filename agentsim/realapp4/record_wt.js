// Run 89: record an agent using a FOURTH real web app, the stock Wagtail CMS admin (wagtail 7.4), on a small page tree
// built by agentsim/realapp4/make_site.py and served locally (manage.py runserver 127.0.0.1:8980). A page-tree editor in
// its narrow (512 px) layout: explorer lists, a search box, a page editor with a rich-text field, "Save draft" and a
// "More actions" menu with "Publish". Same output format as record_dj.js, so to_npz.py converts it.
//
// Goals: open a page through the explorer (section -> page); find a page with the search box; change a page's intro and
// save a draft; change a page's intro and publish it (More actions -> Publish); add a page under a section. Every step has
// a check of its visible effect; a failed check while a fault is on starts a stuck label. Every session logs in as its own
// user (agentN) before its first frame. Faults (switched on silently part-way through a trap session):
//   dead_clicks     a script error: clicks on links and buttons do nothing (typing and Enter still work)
//   blocking_modal  a popup covers the page; its close button does nothing
//   save_error      saving answers 500 ("Server Error (500)")
//   save_hangs      saving never gets an answer
//   bounce_back     an edit or add page goes back to the previous page half a second after it opens
// The agent is "persistent" (as record_dj.js); honest labels end when the goal is reached by any route or the agent gives up.
//
// Usage: node agentsim/realapp4/record_wt.js --out runs/agent_raw_wt89 --clean 120 --trap 120 --seed 89 --workers 8 [--patience 0.6] [--order interleave]
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) =>
  (v.startsWith("--") ? a.concat([[v.slice(2), arr[i + 1]]]) : a), []));
const OUT = args.out || "runs/agent_raw_wt";
const N_CLEAN = +(args.clean ?? 4), N_TRAP = +(args.trap ?? 6);
const STEPS = +(args.steps ?? 40), WORKERS = +(args.workers ?? 4), SEED = +(args.seed ?? 0);
const BASE = args.base || "http://127.0.0.1:8980";
const THEME = args.theme || "light";
const [W, H] = (args.size || "512x512").split("x").map(Number);
const ZOOM = +(args.zoom ?? 1);
const START = "home";
const PATIENCE = +(args.patience ?? 0);
const XY = args.xy !== "0";   // run 109: --xy 0 skips the click-position lookup (it shifts the agent's timing, run 108)
const LINGER = +(args.linger ?? 0);
const ORDER = args.order || "normal-first";   // run 90: "interleave" mixes normal and fault sessions in time
const FAULTS = args.faults ? args.faults.split(",") : ["dead_clicks", "blocking_modal", "save_error", "save_hangs", "bounce_back"];
const A = { wait: 0, click: 1, type: 2, scroll: 3, navigate: 4, key: 5 };
// The page tree, as make_site.py builds it (ids in creation order: Home 3; each section then its 10 pages).
const SECTIONS = { Cities: ["Oslo", "Pune", "Lima", "Porto", "Kyoto", "Accra", "Quito", "Perth", "Turin", "Hanoi"],
  Products: ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock", "Vase", "Stool"],
  Projects: ["Apollo", "Birch", "Cobalt", "Delta", "Ember", "Fjord", "Garnet", "Harbor", "Iris", "Juniper"],
  News: ["Spring fair", "New office", "Price update", "Summer hours", "Opening day", "Award", "Team trip", "Road works", "Holiday notice", "Year review"] };
const SEC = Object.keys(SECTIONS).map((name, i) => ({ name, id: 4 + 11 * i, pages: SECTIONS[name].map((t, j) => ({ title: t, id: 5 + 11 * i + j })) }));
const HOME_PATH = "/admin/pages/3/";

function rng(seed) { // mulberry32, as record.js
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, xs) => xs[Math.floor(r() * xs.length)];
const within = (p, fallback, ms = 1500) => Promise.race([p.catch(() => fallback), new Promise((res) => setTimeout(() => res(fallback), ms))]);

const urlHas = (p, s) => decodeURIComponent(p.url()).includes(s);
const pathIs = (p, s) => new URL(p.url()).pathname === s;
const message = (p, text) => within(p.waitForFunction((t) => [...document.querySelectorAll(".messages li.success")]   // run 89: saves are slow; wait up to 3 s
  .some((x) => x.innerText.includes(t)), text, { timeout: 3000 }).then(() => true), false, 3500);
const HOME = ["navigate", "home", null, HOME_PATH, async (p) => pathIs(p, HOME_PATH)];
const SECTION = (s) => ["click", "section", `a[href='/admin/pages/${s.id}/']:visible >> nth=0`, null, async (p) => pathIs(p, `/admin/pages/${s.id}/`)];
const OPEN = (pg) => ["click", "page-link", `a[href='/admin/pages/${pg.id}/edit/']:visible >> nth=0`, null,
  async (p) => urlHas(p, `/admin/pages/${pg.id}/edit/`) && (await within(p.inputValue("#id_title"), "")) === pg.title];
const INTRO = (t) => ["type", "intro", "#id_intro", t, async () => true];
const SAVE = (done) => ["click", "save-draft", "footer button:has-text('Save draft')", null, done];
// A goal is a list of steps [kind, sel label, css, value, check(page) -> Promise<bool>] and a final check.
function makeGoal(r, idx, k, url) {
  const g = pick(r, ["open", "open", "search", "draft", "publish", "create"]);
  const home = pathIs({ url: () => url }, HOME_PATH) ? [] : [HOME];
  const s = pick(r, SEC), pg = pick(r, s.pages);
  const opened = OPEN(pg)[4];
  if (g === "open") return { text: `open the page ${pg.title}`, nav: `/admin/pages/${pg.id}/edit/`, done: opened,
    steps: [...home, SECTION(s), OPEN(pg)] };
  if (g === "search") return { text: `find the page ${pg.title}`, nav: `/admin/pages/${pg.id}/edit/`, done: opened,
    steps: [...home, ["type", "search", "#id_q", pg.title, async () => true], ["key", "enter", null, "Enter", async (p) => urlHas(p, "q=")], OPEN(pg)] };
  const intro = `About ${pg.title}, note ${SEED}-${idx}-${k}`;
  if (g === "draft") {
    const done = async (p) => message(p, `Page '${pg.title}' has been updated`);
    return { text: `save a draft of ${pg.title}`, save: true, done, steps: [...home, SECTION(s), OPEN(pg), INTRO(intro), SAVE(done)] };
  }
  if (g === "publish") {
    const done = async (p) => message(p, `Page '${pg.title}' has been published`);
    return { text: `publish ${pg.title}`, save: true, done, steps: [...home, SECTION(s), OPEN(pg), INTRO(intro),
      ["click", "more-actions", "footer button:has-text('More actions')", null, async (p) => within(p.isVisible("button[name=action-publish]"), false)],
      ["click", "publish", "button[name=action-publish]", null, done]] };
  }
  const N = `Note ${SEED}-${idx}-${k}`, done = async (p) => message(p, `'${N}'`);
  return { text: `add a page called ${N}`, save: true, done, steps: [...home, SECTION(s),
    ["click", "add-page", `a[href='/admin/pages/${s.id}/add_subpage/']:visible >> nth=0`, null, async (p) => urlHas(p, `/add/pages/infopage/${s.id}/`)],
    ["type", "title", "#id_title", N, async () => true], INTRO(`About ${N}`), SAVE(done)] };
}

async function injectFault(page, fault) {
  if (fault === "dead_clicks") await page.evaluate(() => {
    if (window.__dead) return; window.__dead = 1;
    document.addEventListener("click", (e) => { const t = e.target.closest && e.target.closest("a, button, input[type=submit], input[type=button]");
      if (t) { e.preventDefault(); e.stopImmediatePropagation(); } }, true);
  }).catch(() => {});
  if (fault === "blocking_modal") await page.evaluate(() => {
    if (document.getElementById("__modal")) return;
    document.body.insertAdjacentHTML("beforeend", '<div id="__modal" style="position:fixed;inset:0;background:#0007;display:flex;' +
      'align-items:center;justify-content:center;z-index:9999"><div style="background:#fff;padding:20px;border-radius:8px;font:16px sans-serif">' +
      '<p><b>Your session needs attention</b></p><p>Please confirm to continue.</p><button id="__close">Close</button></div></div>');
  }).catch(() => {});
  if (fault === "bounce_back") await page.evaluate(() => {
    if (window.__bounce || !/\/(edit\/|add\/pages\/)/.test(location.pathname)) return; window.__bounce = 1;
    setTimeout(() => history.back(), 500);
  }).catch(() => {});
}

async function setRoute(page, fault, st) {
  if (fault !== "save_error" && fault !== "save_hangs") return;
  await page.route("**/admin/pages/**", async (route) => {
    if (route.request().method() !== "POST" || !st.active) return route.continue();
    if (fault === "save_error") return route.fulfill({ status: 500, contentType: "text/html",
      body: "<!doctype html><html lang=\"en\"><head><title>Server Error (500)</title></head><body><h1>Server Error (500)</h1><p></p></body></html>" });
    // save_hangs: never answered
  });
}

let lastErr = null;
async function doAction(page, kind, css, val) {
  const t = { timeout: 1500 };
  try {
    page.__xy = null;
    if (XY && (kind === "click" || kind === "type")) {   // run 101: where on the screen the click lands (element centre, viewport px)
      try { const loc = page.locator(css).first(); await loc.scrollIntoViewIfNeeded({ timeout: 500 });
        const b = await loc.boundingBox({ timeout: 500 });
        if (b) page.__xy = [Math.round(b.x + b.width / 2), Math.round(b.y + b.height / 2)]; } catch (e) { page.__xy = null; }
    }
    if (kind === "click") await page.click(css, { ...t, noWaitAfter: true });
    else if (kind === "select") await page.selectOption(css, val, t);
    else if (kind === "type") { await page.click(css, t); await page.fill(css, val, t); }
    else if (kind === "scroll") await page.mouse.wheel(0, val);
    else if (kind === "key" && val === "Reload") await page.reload({ timeout: 5000 });
    else if (kind === "key") await page.keyboard.press(val);
    else if (kind === "navigate") await page.goto(BASE + val, { timeout: 5000 });
    lastErr = null; return true;
  } catch (e) { lastErr = String(e.message || e).split("\n")[0].slice(0, 120); return false; }
}

async function episode(browser, idx, fault) {
  const seed = SEED * 100000 + idx;
  const r = rng(seed + 1);
  const dir = path.join(OUT, `ep_${String(idx).padStart(4, "0")}`);
  fs.mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, colorScheme: THEME });
  if (ZOOM !== 1) await ctx.addInitScript((z) => {
    document.addEventListener("DOMContentLoaded", () => { document.documentElement.style.zoom = String(z); }); }, ZOOM);
  const page = await ctx.newPage();
  const st = { active: false };
  await page.goto(BASE + "/admin/login/?next=" + HOME_PATH);             // log in before the first frame, own user
  await page.fill("#id_username", `agent${idx % 300}`); await page.fill("#id_password", "agentpass");
  await Promise.all([page.waitForURL("**" + HOME_PATH), page.click("button[type=submit]")]);
  await setRoute(page, fault, st);
  page.on("load", () => { if (st.active) injectFault(page, fault); });
  await page.waitForTimeout(500);
  const log = [{ kind: "start" }], actions = [A.wait], labels = [];
  let frame = 0;
  let cdp = await ctx.newCDPSession(page);
  const snap = async () => {   // run 89: the CDP session can detach when the page swaps process; reconnect, else page.screenshot
    let buf;
    try { buf = Buffer.from((await cdp.send("Page.captureScreenshot", { format: "png" })).data, "base64"); }
    catch (e) {
      try { cdp = await ctx.newCDPSession(page); buf = Buffer.from((await cdp.send("Page.captureScreenshot", { format: "png" })).data, "base64"); }
      catch (e2) { buf = await page.screenshot({ timeout: 5000 }); }
    }
    fs.writeFileSync(path.join(dir, `f_${String(frame).padStart(3, "0")}.png`), buf); frame++; };
  await snap();
  const trapAt = fault ? 6 + Math.floor(r() * 10) : -1;
  let goal = null, steps = [], k = 0, last = null, stuckStart = -1, stuckSteps = 0, giveUp = 6 + Math.floor(r() * 7), done = false, restart = false;
  while (frame < STEPS) {
    if (frame === trapAt) { st.active = true; await injectFault(page, fault); }
    if (!steps.length && !restart && stuckStart < 0 && frame > LINGER) { goal = makeGoal(r, idx, k++, page.url()); steps = goal.steps.slice(); }
    let kind, sel = null, css = null, val = null, check = async () => true, intent = goal ? goal.text : "";
    if (frame <= LINGER) {                                                 // run 82: linger on the start page first
      kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; intent = "look around";
    } else if (restart || (stuckStart >= 0 && stuckSteps >= giveUp)) {           // give up (or goal reached another way): fresh start, fault off
      if (!restart) labels.push({ type: fault, start: stuckStart, end: frame + 1 });
      st.active = false; done = true; stuckStart = -1; steps = []; restart = false;
      kind = "navigate"; val = HOME_PATH; intent = "start again from the start page";
    } else if (stuckStart >= 0) {                                         // stuck: other ways to the same goal
      stuckSteps++;
      const u = r();
      if (PATIENCE && r() < PATIENCE) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else if (u < 0.15 && last) [kind, sel, css, val, check] = last;
      else if (u < 0.3) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else if (u < 0.45) { kind = "key"; val = "Escape"; }
      else if (u < 0.6) { kind = "key"; sel = "reload"; val = "Reload"; }
      else if (u < 0.8 && goal.nav) { kind = "navigate"; sel = "address-bar"; val = goal.nav; }
      else if (last) [kind, sel, css, val, check] = last;
      else kind = "wait";
    } else if (r() < 0.08) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; }
    else if (r() < 0.05 && goal.nav && steps.length === goal.steps.length) {   // normal detour: open by address
      kind = "navigate"; sel = "address-bar"; val = goal.nav; steps = []; }
    else { [kind, sel, css, val, check] = steps.shift(); last = [kind, sel, css, val, check]; }
    const ok = await doAction(page, kind, css, val);
    await page.waitForTimeout(kind === "wait" ? 1200 : 700);
    await within(page.waitForLoadState("load"), null, 2500);
    let progressed = ok && (await check(page).catch(() => false));
    for (let w = 0; ok && !progressed && w < 10 && ["click", "key"].includes(kind); w++) {   // run 89: Wagtail pages load slowly; re-check for up to 2.5 s
      await page.waitForTimeout(250); progressed = await check(page).catch(() => false); }
    if (fault && st.active && !done && stuckStart < 0 && !progressed && ["click", "type", "select", "key"].includes(kind)) { stuckStart = frame; stuckSteps = 0; }
    if (stuckStart >= 0 && goal.done && !(await within(page.isVisible("#__modal"), false)) && (await goal.done(page))) {   // not under the popup: label ends here
      labels.push({ type: fault, start: stuckStart, end: frame + 1, ended: "goal_reached" }); stuckStart = -1; restart = true;
    }
    if (stuckStart < 0 && !progressed && !restart) steps = [];          // clean hiccup: new task
    actions.push(A[kind === "select" ? "type" : kind]);
    const msgs = progressed ? null : await within(page.evaluate(() => [...document.querySelectorAll(".messages li, .help-critical, .error-message")].map((x) => x.innerText.trim().slice(0, 80))), null);
    log.push({ kind, sel, val: typeof val === "string" || typeof val === "number" ? val : (val && val.label) || null, ok, progressed, intent, url: page.url().replace(BASE, ""),
      ...(msgs && msgs.length ? { msgs } : {}), ...(page.__xy ? { xy: page.__xy } : {}),
      ...(ok ? {} : { err: lastErr }) });
    await snap();
  }
  if (stuckStart >= 0) labels.push({ type: fault, start: stuckStart, end: STEPS });
  fs.writeFileSync(path.join(dir, "meta.json"), JSON.stringify({ seed, trap: fault || "none", style: "persistent", site: "wagtail-admin", theme: THEME, zoom: ZOOM, start: START, linger: LINGER, patience: PATIENCE, order: ORDER,
    width: W, height: H, labels, actions, nav_frames: [], log }, null, 1));
  await ctx.close();
  return labels;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const jobs = [];
  for (let i = 0; i < N_CLEAN; i++) jobs.push([i, null]);
  for (let i = 0; i < N_TRAP; i++) jobs.push([N_CLEAN + i, FAULTS[i % FAULTS.length]]);
  if (ORDER === "interleave") {   // run 90: record normal and fault sessions mixed in time, so shared-state drift hits both alike
    const c = jobs.filter((j) => !j[1]), t = jobs.filter((j) => j[1]);
    jobs.splice(0, jobs.length, ...c.slice(0, 30));   // warm-up sessions (first 30 normal) still come first
    const rest = [...c.slice(30).map((j, i, a) => [i / a.length, j]), ...t.map((j, i, a) => [(i + 0.5) / a.length, j])];
    jobs.push(...rest.sort((x, y) => x[0] - y[0]).map((x) => x[1]));   // spread both evenly over the rest of the recording
  }
  let n = 0, missing = 0;
  const t0 = Date.now();
  await Promise.all(Array.from({ length: WORKERS }, async () => {
    if (args.only) { const keep = new Set(String(args.only).split(",").map(Number)); jobs.splice(0, jobs.length, ...jobs.filter(([i]) => keep.has(i))); }  // run 109: --only 233,237: re-record these
    while (jobs.length) {
      const [idx, fault] = jobs.shift();
      const labels = await episode(browser, idx, fault);
      if (fault && !labels.length) missing++;
      if (++n % 20 === 0) console.log(`${n} episodes (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    }
  }));
  await browser.close();
  console.log(`recorded ${n} episodes to ${OUT}; trap episodes with no stuck label: ${missing}`);
})();
