// Run 65: record an agent using a SECOND real open-source web app, TiddlyWiki 5.4.1 (a note-taking single-page app: pages
// never reload, everything happens inside one page), served locally from runs/realapp2/wiki. Same output format as
// record_real.js (meta.json + f_###.png per session), so to_npz.py converts it.
//
// Goals: open a note through search; create a note (title, text, confirm); add a tag to a note; open a note from the
// sidebar "Recent" tab. Every step has a check of its visible effect; a failed check while a fault is on starts a stuck
// label. Faults (switched on silently part-way through a trap session):
//   dead_clicks     a script error: clicks on links and buttons in the notes and sidebar do nothing (typing still works)
//   blocking_modal  a popup covers the page; its close button does nothing
//   save_error      saving a note to the server answers 500; TiddlyWiki shows its own error message
//   save_hangs      saving a note to the server never gets an answer
//   bounce_close    a note opened from a link closes again half a second later
// The agent is "persistent" (as record_real.js --style persistent): when stuck it retries, waits, scrolls, presses
// Escape, reloads, or opens the note through its address (#Title); normal sessions take such detours too. Honest labels
// from the start (as --goal-done 1): a stuck label ends when the goal is reached by any route, or when the agent gives up
// (reload with the fault off, new task).
//
// Usage: node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw65 --clean 120 --trap 120 --seed 65 --workers 8
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) =>
  (v.startsWith("--") ? a.concat([[v.slice(2), arr[i + 1]]]) : a), []));
const OUT = args.out || "runs/agent_raw_tw";
const N_CLEAN = +(args.clean ?? 4), N_TRAP = +(args.trap ?? 6);
const STEPS = +(args.steps ?? 40), WORKERS = +(args.workers ?? 4), SEED = +(args.seed ?? 0);
const BASE = args.base || "http://127.0.0.1:8960";
const PATIENCE = +(args.patience ?? 0);   // run 86: when stuck, wait/scroll with this probability (a patient agent)
const XY = args.xy !== "0";   // run 109: --xy 0 skips the click-position lookup (it shifts the agent's timing, run 108)
const FAULTS = args.faults ? args.faults.split(",") : ["dead_clicks", "blocking_modal", "save_error", "save_hangs", "bounce_close"];
const A = { wait: 0, click: 1, type: 2, scroll: 3, navigate: 4, key: 5 };
const CITIES = ["Oslo", "Pune", "Lima", "Porto", "Kyoto", "Accra", "Quito", "Perth"];
const PRODUCTS = ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock"];
const PROJECTS = ["Apollo", "Birch", "Cobalt", "Delta", "Ember", "Fjord", "Garnet", "Harbor"];
const NOTES = [...CITIES.map((x) => `${x} city`), ...PRODUCTS.map((x) => `${x} product`), ...PROJECTS.map((x) => `${x} project`)]
  .flatMap((x) => [`${x} note 1`, `${x} note 2`]);

function rng(seed) { // mulberry32, as record.js
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, xs) => xs[Math.floor(r() * xs.length)];
const within = (p, fallback, ms = 1500) => Promise.race([p.catch(() => fallback), new Promise((res) => setTimeout(() => res(fallback), ms))]);
const sleep = (ms) => new Promise((res) => setTimeout(res, ms));

const topTitle = (page) => within(page.evaluate(() => {
  const t = document.querySelector(".tc-story-river .tc-tiddler-frame .tc-title"); return t ? t.innerText.trim() : null; }), null);
const storyHas = (page, T) => within(page.evaluate((T) => [...document.querySelectorAll(".tc-story-river .tc-tiddler-frame .tc-title")]
  .some((x) => x.innerText.trim() === T), T), false);
const openTitles = (page) => within(page.evaluate(() => [...document.querySelectorAll(".tc-story-river .tc-tiddler-frame .tc-title")]
  .map((x) => x.innerText.trim())), []);
const frameOf = (T) => `.tc-story-river .tc-tiddler-frame:has(.tc-title:text-is("${T}"))`;
const editing = (page) => within(page.isVisible(".tc-tiddler-edit-frame"), false);
const EDIT = ".tc-tiddler-edit-frame >> nth=0";
const CONFIRM = `${EDIT} >> button[aria-label='Confirm changes to this tiddler']`;

// A goal is a list of steps [kind, sel label, css, value, check(page, st) -> Promise<bool>] and a final check.
function makeGoal(r, idx, k, openNow) {   // openNow: titles already open (a target must not be open yet, run 66)
  const g = pick(r, ["open", "open", "create", "tag", "recent"]);
  const T = pick(r, NOTES.filter((x) => !openNow.includes(x)));
  const openSteps = [
    ["type", "search", ".tc-sidebar-search input", T.split(" ")[0] + " " + T.split(" ")[1],
      async (p) => within(p.isVisible(".tc-search-drop-down a.tc-tiddlylink"), false)],
    ["click", "search-result", `.tc-search-drop-down a.tc-tiddlylink >> text="${T}" >> nth=0`, null, async (p) => storyHas(p, T)],
    ["key", "escape", null, "Escape", async () => true]];   // close the search drop-down
  if (g === "open") return { text: `open the note ${T}`, title: T, steps: openSteps, done: async (p) => storyHas(p, T) };
  if (g === "recent") return { text: "open the most recent note", title: null, steps: [
    ["key", "escape", null, "Escape", async () => true],
    ["click", "tab-recent", ".tc-tab-buttons button >> text=Recent", null,
      async (p) => within(p.isVisible(".tc-sidebar-lists .tc-tab-content a.tc-tiddlylink:visible"), false)],
    ["click", "recent-first", ".tc-sidebar-lists .tc-tab-content a.tc-tiddlylink:visible >> nth=0", null, async (p, st) => st.target && storyHas(p, st.target)]],
    done: null };
  if (g === "create") {
    const N = `Note ${SEED}-${idx}-${k}`;
    return { text: `write a new note called ${N}`, title: N, save: N, steps: [
      ["click", "new-tiddler", "button[aria-label='new tiddler']", null, editing],
      ["type", "edit-title", `${EDIT} >> input.tc-titlebar`, N, async () => true],
      ["type", "edit-body", "body-frame", `Meeting notes for ${pick(r, PROJECTS)}: next step is the ${pick(r, ["budget", "review", "launch"])}.`, async () => true],
      ["click", "confirm", CONFIRM, null, async (p, st) => (await storyHas(p, N)) && (await savedOk(st, N))]],
      done: async (p, st) => (await storyHas(p, N)) && st.saved[N] === "ok" };
  }
  const tag = pick(r, ["Urgent", "Later", "Review"]);
  return { text: `tag the note ${T} as ${tag}`, title: T, save: T, steps: [...openSteps,
    ["click", "edit", `${frameOf(T)} >> button[aria-label='Edit this tiddler']`, null, editing],
    ["type", "tag-name", `${EDIT} >> input[placeholder='tag name']`, tag, async () => true],
    ["key", "enter", null, "Enter", async (p) => within(p.isVisible(`${EDIT} >> .tc-tag-label >> text=${tag}`), false)],
    ["click", "confirm", CONFIRM, null, async (p, st) => (await savedOk(st, T))]],
    done: async (p, st) => (await storyHas(p, T)) && st.saved[T] === "ok" };
}

async function savedOk(st, title) {   // the save request of this note answered 2xx within 4 s
  for (let i = 0; i < 40; i++) { if (st.saved[title] === "ok") return true; if (st.saved[title] === "err") return false; await sleep(100); }
  return false;
}

async function injectFault(page, fault) {
  if (fault === "dead_clicks") await page.evaluate(() => {
    if (window.__dead) return; window.__dead = 1;
    document.addEventListener("click", (e) => { const t = e.target.closest && e.target.closest("a, button");
      if (t && t.closest(".tc-story-river, .tc-sidebar-scrollable")) { e.preventDefault(); e.stopImmediatePropagation(); } }, true);
  }).catch(() => {});
  if (fault === "blocking_modal") await page.evaluate(() => {
    if (document.getElementById("__modal")) return;
    document.body.insertAdjacentHTML("beforeend", '<div id="__modal" style="position:fixed;inset:0;background:#0007;display:flex;' +
      'align-items:center;justify-content:center;z-index:9999"><div style="background:#fff;padding:20px;border-radius:8px;font:16px sans-serif">' +
      '<p><b>Your session needs attention</b></p><p>Please confirm to continue.</p><button id="__close">Close</button></div></div>');
  }).catch(() => {});
  if (fault === "bounce_close") await page.evaluate(() => {
    if (window.__bounce) return; window.__bounce = 1;
    document.addEventListener("click", (e) => { const a = e.target.closest && e.target.closest("a.tc-tiddlylink"); if (!a) return;
      setTimeout(() => { const b = document.querySelector(".tc-story-river .tc-tiddler-frame button[aria-label='close']"); if (b) b.click(); }, 500); }, true);
  }).catch(() => {});
}

async function setRoute(page, fault, st) {
  await page.route("**/recipes/default/tiddlers/**", async (route) => {
    const req = route.request();
    const title = decodeURIComponent(new URL(req.url()).pathname.split("/tiddlers/")[1] || "");
    if (req.method() === "PUT" && (title === "$:/StoryList" || title.startsWith("Draft of")))   // sessions share one server: answer
      return route.fulfill({ status: 204, headers: { Etag: `"default/${encodeURIComponent(title)}/${++st.rev}:"` } });   // locally, with the
    if (req.method() === "DELETE" && title.startsWith("Draft of")) return route.fulfill({ status: 204 });   // Etag (run 66). Drafts too
    // (run 69): passed through, every abandoned edit stayed on the server as a red "Draft of" chip in all later sessions.
    if (req.method() !== "PUT" || title.startsWith("$:/") || title.startsWith("Draft of")) return route.continue();
    if (st.active && fault === "save_error") { st.saved[title] = "err"; return route.fulfill({ status: 500, body: "Internal Server Error" }); }
    if (st.active && fault === "save_hangs") { st.saved[title] = "pending"; return; }
    const resp = await route.fetch().catch(() => null);
    st.saved[title] = resp && resp.status() < 300 ? "ok" : "err";
    return resp ? route.fulfill({ response: resp }) : route.abort();
  });
}

let lastErr = null;
async function doAction(page, kind, css, val) {
  const t = { timeout: 1500 };
  try {
    page.__xy = null;
    if (XY && (kind === "click" || kind === "type") && css !== "body-frame") {   // run 106 (as record_wt.js): element centre on screen
      try { const loc = page.locator(css).first(); await loc.scrollIntoViewIfNeeded({ timeout: 500 });
        const b = await loc.boundingBox({ timeout: 500 });
        if (b) page.__xy = [Math.round(b.x + b.width / 2), Math.round(b.y + b.height / 2)]; } catch (e) { page.__xy = null; }
    } else if (XY && kind === "type") {   // the note text box inside the editor iframe
      try { const b = await page.locator(EDIT).frameLocator("iframe").locator("textarea").boundingBox({ timeout: 500 });
        if (b) page.__xy = [Math.round(b.x + b.width / 2), Math.round(b.y + b.height / 2)]; } catch (e) { page.__xy = null; }
    }
    if (kind === "click") await page.click(css, { ...t, noWaitAfter: true });
    else if (kind === "type" && css === "body-frame") {   // the note text box is inside an iframe (run 66 probe)
      const ta = page.locator(EDIT).frameLocator("iframe").locator("textarea"); await ta.click(t); await ta.fill(val, t); }
    else if (kind === "type") { await page.click(css, t); await page.fill(css, val, t); }
    else if (kind === "scroll") await page.mouse.wheel(0, val);
    else if (kind === "key" && val === "Reload") await page.reload({ timeout: 5000 });
    else if (kind === "key") await page.keyboard.press(val);
    else if (kind === "navigate") { await page.goto(BASE + val, { timeout: 5000 }); if (val.includes("#")) await page.reload({ timeout: 5000 }); }
    lastErr = null; return true;
  } catch (e) { lastErr = String(e.message || e).split("\n")[0].slice(0, 120); return false; }
}

async function episode(browser, idx, fault) {
  const seed = SEED * 100000 + idx;
  const r = rng(seed + 1);
  const dir = path.join(OUT, `ep_${String(idx).padStart(4, "0")}`);
  fs.mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: 512, height: 512 } });
  const page = await ctx.newPage();
  const st = { active: false, saved: {}, target: null, rev: 1 };
  await setRoute(page, fault, st);
  page.on("load", () => { if (st.active) injectFault(page, fault); });
  await page.goto(BASE + "/");
  await page.waitForTimeout(800);
  const log = [{ kind: "start" }], actions = [A.wait], labels = [];
  let frame = 0;
  const cdp = await ctx.newCDPSession(page);
  const snap = async () => {
    const { data } = await cdp.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(dir, `f_${String(frame).padStart(3, "0")}.png`), Buffer.from(data, "base64")); frame++; };
  await snap();
  const trapAt = fault ? 6 + Math.floor(r() * 10) : -1;
  let goal = null, steps = [], k = 0, last = null, stuckStart = -1, stuckSteps = 0, giveUp = 6 + Math.floor(r() * 7), done = false, restart = false;
  while (frame < STEPS) {
    if (frame === trapAt) { st.active = true; await injectFault(page, fault); }
    if (!steps.length && !restart && stuckStart < 0) { goal = makeGoal(r, idx, k++, await openTitles(page)); steps = goal.steps.slice(); }
    let kind, sel = null, css = null, val = null, check = async () => true, intent = goal ? goal.text : "";
    if (restart || (stuckStart >= 0 && stuckSteps >= giveUp)) {           // give up (or goal reached another way): fresh start, fault off
      if (!restart) labels.push({ type: fault, start: stuckStart, end: frame + 1 });
      st.active = false; done = true; stuckStart = -1; steps = []; restart = false;
      kind = "navigate"; val = "/"; intent = "start again from the start page";
    } else if (stuckStart >= 0) {                                         // stuck: other ways to the same goal
      stuckSteps++;
      const u = r();
      if (PATIENCE && r() < PATIENCE) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else if (u < 0.15 && last) [kind, sel, css, val, check] = last;
      else if (u < 0.3) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else if (u < 0.45) { kind = "key"; val = "Escape"; }
      else if (u < 0.6) { kind = "key"; sel = "reload"; val = "Reload"; }
      else if (u < 0.8 && goal.title && !goal.save) { kind = "navigate"; sel = "address-bar"; val = "/#" + encodeURIComponent(goal.title); }
      else if (last) [kind, sel, css, val, check] = last;
      else kind = "wait";
    } else if (r() < 0.08) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; }
    else if (r() < 0.05 && goal.title && !goal.save && steps.length === goal.steps.length) {   // normal detour: open by address
      kind = "navigate"; sel = "address-bar"; val = "/#" + encodeURIComponent(goal.title); steps = []; }
    else { [kind, sel, css, val, check] = steps.shift(); last = [kind, sel, css, val, check]; }
    st.target = sel === "recent-first" ? await within(page.textContent(css), null) : null;
    const ok = await doAction(page, kind, css, val);
    await page.waitForTimeout(kind === "wait" ? 1200 : 700);
    const progressed = ok && (await check(page, st).catch(() => false));
    if (fault && st.active && !done && stuckStart < 0 && !progressed && ["click", "type", "key"].includes(kind)) { stuckStart = frame; stuckSteps = 0; }
    if (stuckStart >= 0 && goal.done && !(await within(page.isVisible("#__modal"), false)) && (await goal.done(page, st))) {   // not under the popup    // goal reached by any route: label ends here
      labels.push({ type: fault, start: stuckStart, end: frame + 1, ended: "goal_reached" }); stuckStart = -1; restart = true;
    }
    if (stuckStart < 0 && !progressed && !restart) steps = [];          // clean hiccup: new task
    actions.push(A[kind]);
    log.push({ kind, sel, val: typeof val === "string" || typeof val === "number" ? val : null, ok, progressed, intent,
      ...(page.__xy ? { xy: page.__xy } : {}), ...(ok ? {} : { err: lastErr }), ...(ok && !progressed && sel === "confirm" ? { dbg: JSON.stringify({ saved: st.saved, goal: goal.save, edit: await editing(page) }).slice(0, 300) } : {}) });
    await snap();
  }
  if (stuckStart >= 0) labels.push({ type: fault, start: stuckStart, end: STEPS });
  fs.writeFileSync(path.join(dir, "meta.json"), JSON.stringify({ seed, trap: fault || "none", style: "persistent", site: "tiddlywiki", patience: PATIENCE,
    width: 512, height: 512, labels, actions, nav_frames: [], log }, null, 1));
  await ctx.close();
  return labels;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const jobs = [];
  for (let i = 0; i < N_CLEAN; i++) jobs.push([i, null]);
  for (let i = 0; i < N_TRAP; i++) jobs.push([N_CLEAN + i, FAULTS[i % FAULTS.length]]);
  let n = 0, missing = 0;
  const t0 = Date.now();
  await Promise.all(Array.from({ length: WORKERS }, async () => {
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
