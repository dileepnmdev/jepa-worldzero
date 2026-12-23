// Run 72: record an agent using a THIRD real web app, the stock Django admin (django 5.2), on a small shop built by
// agentsim/realapp3/make_site.py and served locally (manage.py runserver 127.0.0.1:8970). A form-heavy admin: every click
// loads a new page, saving posts a form, success shows as a green message. Same output format as record_tw.js (meta.json +
// f_###.png per session), so to_npz.py converts it.
//
// Goals: open a customer through search; show orders with one status (filter link); add an order (four form fields,
// Save); change an order's status (search, open, select, Save). Every step has a check of its visible effect; a failed
// check while a fault is on starts a stuck label. Every session logs in as its own user (agentN) before its first frame,
// so no session sees another one's "Recent actions" (the run-69 lesson: sessions must not leak into each other).
// Faults (switched on silently part-way through a trap session):
//   dead_clicks     a script error: clicks on links and buttons do nothing (typing, selecting and Enter still work)
//   blocking_modal  a popup covers the page; its close button does nothing
//   save_error      saving a form answers 500 ("Server Error (500)", as Django shows with DEBUG off)
//   save_hangs      saving a form never gets an answer
//   bounce_back     a change or add page goes back to the previous page half a second after it opens
// The agent is "persistent" (as record_tw.js): when stuck it retries, waits, scrolls, presses Escape, reloads, or types
// the target's address; normal sessions take such detours too. Honest labels: a stuck label ends when the goal is
// reached by any route, or when the agent gives up (start page, fault off, new task).
//
// Usage: node agentsim/realapp3/record_dj.js --out runs/agent_raw_dj72 --clean 120 --trap 120 --seed 72 --workers 8 [--theme dark] [--zoom 1.25] [--size 768x512] [--start random] [--linger 3] [--patience 0.6]
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) =>
  (v.startsWith("--") ? a.concat([[v.slice(2), arr[i + 1]]]) : a), []));
const OUT = args.out || "runs/agent_raw_dj";
const N_CLEAN = +(args.clean ?? 4), N_TRAP = +(args.trap ?? 6);
const STEPS = +(args.steps ?? 40), WORKERS = +(args.workers ?? 4), SEED = +(args.seed ?? 0);
const BASE = args.base || "http://127.0.0.1:8970";
const THEME = args.theme || "light";
const [W, H] = (args.size || "512x512").split("x").map(Number);   // run 80: window size (to_npz squeezes frames to square)
const ZOOM = +(args.zoom ?? 1);
const START = args.start || "home";
const PATIENCE = +(args.patience ?? 0);   // run 84: when stuck, wait/scroll with this probability (a patient agent)
const XY = args.xy !== "0";   // run 109: --xy 0 skips the click-position lookup (it shifts the agent's timing, run 108)
const LINGER = +(args.linger ?? 0);   // run 82: the first N actions are waits/scrolls on the start page (worst case for the look check)   // run 80: "random" = each session starts on a random list or change page, not the home page   // run 78: CSS zoom on every page (as a user zooming the browser); frames stay 512x512   // run 75: "dark" = the browser asks for dark mode; Django admin follows it by default
const FAULTS = args.faults ? args.faults.split(",") : ["dead_clicks", "blocking_modal", "save_error", "save_hangs", "bounce_back"];
const A = { wait: 0, click: 1, type: 2, scroll: 3, navigate: 4, key: 5 };
// The shop's data, as make_site.py builds it (customer ids 1-40 in this order; orders "Order 1".."Order 60").
const FIRST = ["Ada", "Ben", "Cleo", "Dev", "Eli", "Fay", "Gus", "Hana", "Ivo", "Jun"], LAST = ["Moss", "Park", "Rossi", "Sato"];
const CUSTOMERS = LAST.flatMap((l) => FIRST.map((f) => `${f} ${l}`));
const ITEMS = ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock"];
const STATUS = ["new", "paid", "shipped", "cancelled"];

function rng(seed) { // mulberry32, as record.js
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, xs) => xs[Math.floor(r() * xs.length)];
const within = (p, fallback, ms = 1500) => Promise.race([p.catch(() => fallback), new Promise((res) => setTimeout(() => res(fallback), ms))]);

const urlHas = (p, s) => decodeURIComponent(p.url()).includes(s);
const message = (p, text) => within(p.evaluate((t) => [...document.querySelectorAll(".messagelist li.success")]
  .some((x) => x.innerText.includes(t)), text), false);
const onList = (model) => async (p) => new URL(p.url()).pathname === `/admin/shop/${model}/`;
const HOME = ["click", "home", ".breadcrumbs a >> nth=0", null, async (p) => new URL(p.url()).pathname === "/admin/"];
const LINK = (model) => ["click", `link:${model}s`, `#content-main a[href='/admin/shop/${model}/']`, null, onList(model)];
const SEARCH = (q) => [["type", "search", "#searchbar", q, async () => true],
  ["key", "enter", null, "Enter", async (p) => urlHas(p, "q=")]];
const selectStep = (sel, css, val, byLabel = false) => ["select", sel, css, byLabel ? { label: val } : val,
  async (p) => within(p.evaluate(([c, v, l]) => { const s = document.querySelector(c); return !!s && (l ? s.selectedOptions[0]?.text === v : s.value === v); },
    [css, val, byLabel]), false)];

// A goal is a list of steps [kind, sel label, css, value, check(page) -> Promise<bool>] and a final check.
function makeGoal(r, idx, k, url) {
  const g = pick(r, ["open", "open", "filter", "create", "edit"]);
  const home = new URL(url).pathname === "/admin/" ? [] : [HOME];
  if (g === "open") {
    const i = Math.floor(r() * CUSTOMERS.length), C = CUSTOMERS[i];
    const done = async (p) => urlHas(p, `/admin/shop/customer/${i + 1}/change/`) && (await within(p.inputValue("#id_name"), "")) === C;
    return { text: `open the customer ${C}`, nav: `/admin/shop/customer/${i + 1}/change/`, done, steps: [...home, LINK("customer"),
      ...SEARCH(C), ["click", "result", `#result_list a >> text="${C}"`, null, done]] };
  }
  if (g === "filter") {
    const s = pick(r, STATUS), done = async (p) => (await onList("order")(p)) && urlHas(p, `status__exact=${s}`);
    return { text: `show the orders that are ${s}`, nav: `/admin/shop/order/?status__exact=${s}`, done, steps: [...home, LINK("order"),
      ["click", "filter", `#changelist-filter a[href='?status__exact=${s}']`, null, done]] };
  }
  if (g === "create") {
    const N = `Order ${SEED}-${idx}-${k}`, done = async (p) => message(p, `“${N}” was added`);
    return { text: `add an order called ${N}`, save: true, done, steps: [...home,
      ["click", "add-order", "#content-main a[href='/admin/shop/order/add/']", null, async (p) => urlHas(p, "/admin/shop/order/add/")],
      selectStep("customer", "#id_customer", pick(r, CUSTOMERS), true), selectStep("item", "#id_item", pick(r, ITEMS)),
      ["type", "quantity", "#id_quantity", String(1 + Math.floor(r() * 9)), async () => true],
      ["type", "note", "#id_note", N, async () => true],
      ["click", "save", "input[name=_save]", null, done]] };
  }
  const O = `Order ${1 + Math.floor(r() * 60)}`, s = pick(r, STATUS), done = async (p) => message(p, `“${O}” was changed`);
  return { text: `mark ${O} as ${s}`, save: true, done, steps: [...home, LINK("order"), ...SEARCH(O),
    ["click", "result", `#result_list a >> text="${O}"`, null, async (p) => (await within(p.inputValue("#id_note"), "")) === O],
    selectStep("status", "#id_status", s), ["click", "save", "input[name=_save]", null, done]] };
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
    if (window.__bounce || !/\/(change|add)\/$/.test(location.pathname)) return; window.__bounce = 1;
    setTimeout(() => history.back(), 500);
  }).catch(() => {});
}

async function setRoute(page, fault, st) {
  if (fault !== "save_error" && fault !== "save_hangs") return;
  await page.route("**/admin/shop/**", async (route) => {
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
    if (XY && (kind === "click" || kind === "type")) {   // run 103 (as record_wt.js, run 101): element centre on screen, viewport px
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
  await page.goto(BASE + "/admin/login/?next=/admin/");                  // log in before the first frame, own user
  await page.fill("#id_username", `agent${idx % 300}`); await page.fill("#id_password", "agentpass");
  await Promise.all([page.waitForURL("**/admin/"), page.click("input[type=submit]")]);
  await setRoute(page, fault, st);
  page.on("load", () => { if (st.active) injectFault(page, fault); });
  if (START === "random") {   // run 80 (for slice 2): open a random page before the first frame (rng from this session's seed)
    const rs = rng(seed + 7), u = rs();
    const where = u < 0.25 ? "/admin/shop/customer/" : u < 0.5 ? "/admin/shop/order/" : u < 0.75
      ? `/admin/shop/customer/${1 + Math.floor(rs() * 40)}/change/` : `/admin/shop/order/${1 + Math.floor(rs() * 60)}/change/`;
    await page.goto(BASE + where);
  }
  await page.waitForTimeout(500);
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
    if (!steps.length && !restart && stuckStart < 0 && frame > LINGER) { goal = makeGoal(r, idx, k++, page.url()); steps = goal.steps.slice(); }
    let kind, sel = null, css = null, val = null, check = async () => true, intent = goal ? goal.text : "";
    if (frame <= LINGER) {                                                 // run 82: linger on the start page first
      kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; intent = "look around";
    } else if (restart || (stuckStart >= 0 && stuckSteps >= giveUp)) {           // give up (or goal reached another way): fresh start, fault off
      if (!restart) labels.push({ type: fault, start: stuckStart, end: frame + 1 });
      st.active = false; done = true; stuckStart = -1; steps = []; restart = false;
      kind = "navigate"; val = "/admin/"; intent = "start again from the start page";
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
    const progressed = ok && (await check(page).catch(() => false));
    if (fault && st.active && !done && stuckStart < 0 && !progressed && ["click", "type", "select", "key"].includes(kind)) { stuckStart = frame; stuckSteps = 0; }
    if (stuckStart >= 0 && goal.done && !(await within(page.isVisible("#__modal"), false)) && (await goal.done(page))) {   // not under the popup: label ends here
      labels.push({ type: fault, start: stuckStart, end: frame + 1, ended: "goal_reached" }); stuckStart = -1; restart = true;
    }
    if (stuckStart < 0 && !progressed && !restart) steps = [];          // clean hiccup: new task
    actions.push(A[kind === "select" ? "type" : kind]);
    log.push({ kind, sel, val: typeof val === "string" || typeof val === "number" ? val : (val && val.label) || null, ok, progressed, intent,
      ...(page.__xy ? { xy: page.__xy } : {}), ...(ok ? {} : { err: lastErr }) });
    await snap();
  }
  if (stuckStart >= 0) labels.push({ type: fault, start: stuckStart, end: STEPS });
  fs.writeFileSync(path.join(dir, "meta.json"), JSON.stringify({ seed, trap: fault || "none", style: "persistent", site: "django-admin", theme: THEME, zoom: ZOOM, start: START, linger: LINGER, patience: PATIENCE,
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
  if (args.only) { const keep = new Set(String(args.only).split(",").map(Number)); jobs.splice(0, jobs.length, ...jobs.filter(([i]) => keep.has(i))); }  // run 120: --only 158,163: re-record these
  let n = 0, missing = 0; const failed = [];
  const t0 = Date.now();
  await Promise.all(Array.from({ length: WORKERS }, async () => {
    while (jobs.length) {
      const [idx, fault] = jobs.shift();
      let labels;
      try { labels = await episode(browser, idx, fault); }
      catch (e) {   // run 120: a page that detaches (browser tab crash) used to kill the whole recording
        failed.push(idx); console.log(`episode ${idx} failed: ${String(e.message).split("\n")[0]}`);
        fs.rmSync(path.join(OUT, `ep_${String(idx).padStart(4, "0")}`), { recursive: true, force: true }); continue; }
      if (fault && !labels.length) missing++;
      if (++n % 20 === 0) console.log(`${n} episodes (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    }
  }));
  await browser.close();
  console.log(`recorded ${n} episodes to ${OUT}; trap episodes with no stuck label: ${missing}${failed.length ? `; failed (dropped): ${failed.join(",")}` : ""}`);
})();
