// Scripted "computer-use agent" + recorder for the practice site.
//
// Each episode is a fixed number of agent steps. After every action the screen is
// captured (512x512 PNG) and the action is logged. Clean episodes only do normal
// work. Trap episodes switch on one trap part-way through; the agent then behaves
// like a real stuck agent (retries the same click, waits, scrolls, presses Escape)
// until it gives up and recovers by navigating home. The stuck period is labelled.
//
// Usage: node agentsim/record.js --out runs/agent_raw --clean 150 --trap 60 --steps 40 --workers 4 --seed 0
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const fs = require("fs");
const path = require("path");

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) =>
  (v.startsWith("--") ? a.concat([[v.slice(2), arr[i + 1]]]) : a), []));
const OUT = args.out || "runs/agent_raw";
const N_CLEAN = +(args.clean ?? 150), N_TRAP = +(args.trap ?? 60);
const STEPS = +(args.steps ?? 40), WORKERS = +(args.workers ?? 4), SEED = +(args.seed ?? 0);
// --style repeat (original, step 2): a stuck agent retries the same action ~50% of the time.
// --style varied (backlog item 1): a stuck agent rarely repeats itself; it tries other buttons,
// types into fields, scrolls, waits. Clean sessions also press Escape / click Close now and then,
// and sometimes repeat a click, so those actions no longer reveal a trap on their own.
const STYLE = args.style || "repeat";
const LOOK = args.look === "1";   // --look 1: harmless look-alikes of trap visuals in normal use
const HARD = args.hard === "1";
const DYNAMIC = ["1", "2"].includes(args.dynamic) ? args.dynamic : "";  // --dynamic 2: harsher (run 34)   // --dynamic 1: site2 content changes on every page load (run 32)   // --hard 1: site2 pages with extra fields before each primary button (run 30)
const WIDTH = +(args.width ?? 512), HEIGHT = +(args.height ?? 512);  // --width/--height: window size (robustness test)
const ZOOM = +(args.zoom ?? 1);   // --zoom 1.25: page zoomed like browser zoom (CSS zoom)
const RETRY = +(args.retry ?? 0.4);
const LABEL_RELOAD = args["label-reload"] === "1";  // reader: fixed stuck labels for bounce_back (run 18)
const THEME = args.theme || "a";  // --theme b|c|d|e: other websites (held-out and multi-site tests) 
const PORT = 8770 + (SEED % 100);
const BASE = `http://127.0.0.1:${PORT}`;
// --traps a,b,c chooses which traps trap sessions cycle through (default: the original six)
const TRAPS = args.traps ? args.traps.split(",") :
  ["dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck"];
// Action tokens shared with the Python side (fits N_ACTION_TOKENS=7, 6 = UNKNOWN).
const A = { wait: 0, click: 1, type: 2, scroll: 3, navigate: 4, key: 5 };

function rng(seed) { // mulberry32
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, xs) => xs[Math.floor(r() * xs.length)];
const NAMES = ["Ada", "Linus", "Grace", "Alan", "Mia", "Ravi", "Sofia", "Ken"];

// Task plans: each step = [kind, selector, value-fn, expectation-fn(page) or null]
function plan(task, r) {
  const urlHas = (s) => async (p) => p.url().includes(s);
  const visible = (sel) => async (p) => p.isVisible(sel);
  if (task === "form") return [
    ["click", "#task-form", null, urlHas("form.html")],
    ["type", "#name", () => pick(r, NAMES), null],
    ["type", "#email", () => pick(r, NAMES).toLowerCase() + "@example.com", null],
    ["select", "#topic", () => pick(r, ["Billing", "Shipping", "Other"]), null],
    ["click", "#submit", null, urlHas("done.html")],
    ["click", "#back", null, urlHas("index.html")],
  ];
  if (task === "shop") return [
    ["click", "#task-shop", null, urlHas("shop.html")],
    ["click", pick(r, ["#item-red", "#item-green", "#item-blue"]), null, urlHas("product.html")],
    ["type", "#qty", () => String(1 + Math.floor(r() * 3)), null],
    ["click", "#add", null, urlHas("cart.html")],
    ["click", "#checkout", null, urlHas("checkout.html")],
    ["type", "#addr", () => `${1 + Math.floor(r() * 99)} Main St`, null],
    ["click", "#pay", null, urlHas("done.html")],
    ["click", "#back", null, urlHas("index.html")],
  ];
  return [
    ["click", "#task-wizard", null, urlHas("wizard.html")],
    ["type", "#user", () => pick(r, NAMES).toLowerCase(), null],
    ["click", "#next1", null, visible("#p2")],
    ["select", "#plan", () => pick(r, ["Free", "Pro"]), null],
    ["click", "#next2", null, visible("#p3")],
    ["click", "#finish", null, urlHas("done.html")],
    ["click", "#back", null, urlHas("index.html")],
  ];
}

async function trapVisible(page) {
  return page.evaluate(() => ["overlay", "spinner", "toast"].some((id) => {
    const el = document.getElementById(id); return el && !el.classList.contains("harmless") && getComputedStyle(el).display !== "none";
  })).catch(() => false);
}

async function visibleTargets(page) {
  return page.evaluate(() => [...document.querySelectorAll("a[id],button[id],input[id],select[id]")]
    .filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== "hidden"; })
    .map((el) => ({ id: "#" + el.id, tag: el.tagName.toLowerCase(), type: el.type || "" }))).catch(() => []);
}


// --style reader: a less scripted agent. It has a goal, reads the visible page (element texts and empty fields) and picks
// its next action by keyword rules; the same rules run whether or not the page is broken (no separate "stuck script").
async function readPage(page) {
  return page.evaluate(() => {
    const vis = (el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== "hidden"; };
    const ov = document.getElementById("overlay");
    return {
      overlay: !!ov && getComputedStyle(ov).display !== "none",
      els: [...document.querySelectorAll("a[id],button[id],input[id],select[id]")].filter(vis).map((el) => ({
        id: "#" + el.id, tag: el.tagName.toLowerCase(), text: (el.innerText || "").trim().toLowerCase(),
        value: el.value || "", options: el.tagName === "SELECT" ? [...el.options].map((o) => o.value) : [] })),
    };
  }).catch(() => ({ overlay: false, els: [] }));
}
const SITE = args.site || "site";   // --site site2: a second practice site with different pages and tasks (run 28)
const GOAL_LINK = SITE === "site2" ? { find: /find/, settings: /settings/, export: /export/ }
  : SITE === "site3" ? { orders: /ship an order/, supplies: /supplies/, priorities: /priorities/ }   // run 44
  : { form: /contact/, shop: /buy/, wizard: /account|setup/ };
const PROGRESS = SITE === "site2" ? /search|open|save|export|back to/
  : /next|send|submit|add to|checkout|place|order|create|finish|view|back to/;
function fieldValue(id, r) {
  if (/zip/.test(id)) return r() < 0.7 ? String(10000 + Math.floor(r() * 89999)) : pick(r, ["12a4", "9021", "zip"]);  // site3: 30% typos
  if (/email/.test(id)) return pick(r, NAMES).toLowerCase() + "@example.com";
  if (/qty/.test(id)) return String(1 + Math.floor(r() * 3));
  if (/addr/.test(id)) return `${1 + Math.floor(r() * 99)} Main St`;
  return pick(r, NAMES).toLowerCase();
}
// site3 (run 44): field values are part of the screen signature (quantities, cart count, a cleared bad ZIP)
const sigOf = (url, v) => url + "|" + v.els.map((e) => e.id + (SITE === "site3" ? "=" + e.value : "")).join(",");
// site3: which control a normal agent uses next on each page (pages have several "progress" controls)
function site3Choice(page, v, st, r) {
  const path = page.url().split("?")[0].split("/").pop(), has = (id) => v.els.some((e) => e.id === id);
  const ids = (re) => v.els.filter((e) => re.test(e.id)).map((e) => e.id);
  if (!st.p3 || st.p3.path !== path) st.p3 = { path, n: 0, k: 1 + Math.floor(r() * 3), applied: false };
  const p = st.p3, n = p.n++;
  if (path === "orders.html") {
    if (!p.applied && has("#apply")) { p.applied = true; return "#apply"; }
    if (has("#next-page") && n < p.k && r() < 0.5) return "#next-page";
    const o = ids(/^#ord-/); return o.length ? pick(r, o) : null;
  }
  if (path === "order.html") return has("#ship") ? "#ship" : null;
  if (path === "catalog.html") { const a = ids(/^#add-/); return a.length && n < p.k ? pick(r, a) : has("#view-cart") ? "#view-cart" : null; }
  if (path === "cart.html") {   // "Fewer" at quantity 1 does nothing, so a normal agent does not press it
    const q = ids(/^#(inc|dec)-/).filter((id) => !id.startsWith("#dec-") || +(v.els.find((e) => e.id === "#qty-" + id.slice(5)) || {}).value > 1); return q.length && n < p.k - 1 ? pick(r, q) : has("#checkout") ? "#checkout" : null; }
  if (path === "checkout.html") return has("#place") ? "#place" : null;
  if (path === "priorities.html") { const m = ids(/^#(up|down)-/); return m.length && n < p.k ? pick(r, m) : has("#save-prio") ? "#save-prio" : null; }
  if (path === "done.html" && has("#back")) { st.goal = pick(r, Object.keys(GOAL_LINK)); return "#back"; }
  return null;
}
async function readerAction(page, st, r) {
  const v = await readPage(page);
  const sig = sigOf(page.url(), v);
  const unchanged = st.lastSig === sig && st.lastKind === "click";
  st.lastSig = sig;
  if (unchanged && st.lastClick) {                         // my last click did nothing visible: what now?
    const u = r(), q = (1 - RETRY) / 4;      // --retry: share of retries after a click that did nothing (default 0.4)
    if (u < RETRY) return ["click", st.lastClick, null];
    if (u < RETRY + q) return ["wait", null, null];
    if (u < RETRY + 2 * q) return ["scroll", null, 200];
    if (u < RETRY + 3 * q) { const others = v.els.filter((e) => (e.tag === "a" || e.tag === "button") && e.id !== st.lastClick && e.id !== "#overlay-close");
      if (others.length) return ["click", pick(r, others).id, null]; }
    return ["key", null, "Escape"];
  }
  if (v.overlay && v.els.some((e) => e.id === "#overlay-close")) return ["click", "#overlay-close", null];
  if (r() < 0.08) return r() < 0.5 ? ["wait", null, null] : ["scroll", null, r() < 0.5 ? 150 : -150];   // pauses / looks around
  const goalLink = v.els.find((e) => e.tag === "a" && GOAL_LINK[st.goal].test(e.text));
  if (goalLink) return ["click", goalLink.id, null];
  const empty = v.els.find((e) => (e.tag === "input" && !e.value) || (e.tag === "select" && !st.selected.has(page.url() + e.id)));
  if (empty && empty.tag === "select") { st.selected.add(page.url() + empty.id); return ["select", empty.id, pick(r, empty.options)]; }
  if (empty) return ["type", empty.id, fieldValue(empty.id, r)];
  if (SITE === "site3") { const c = site3Choice(page, v, st, r); if (c) return ["click", c, null];
    return r() < 0.5 ? ["scroll", null, 200] : ["wait", null, null]; }
  const go = v.els.filter((e) => (e.tag === "a" || e.tag === "button") && e.id !== "#overlay-close" && e.id !== "#home" && PROGRESS.test(e.text));
  if (go.length) { const c = SITE === "site2" ? (go.filter((e) => /^open$/.test(e.text)).length > 1 ? pick(r, go.filter((e) => /^open$/.test(e.text)))
      : go[go.length - 1])                                  // site2: the newest option on the page (results, export after a tab)
      : go.length > 1 && go.every((e) => /view/.test(e.text)) ? pick(r, go) : go[0];
    if (/back to/.test(c.text)) st.goal = pick(r, Object.keys(GOAL_LINK));
    return ["click", c.id, null]; }
  return r() < 0.5 ? ["scroll", null, 200] : ["wait", null, null];
}

async function doAction(page, kind, sel, val) {
  const t = { timeout: 700 };
  try {
    if (kind === "click") await page.click(sel, t);
    else if (kind === "type") await page.fill(sel, val, { ...t, force: true });
    else if (kind === "select") await page.selectOption(sel, val, { ...t, force: true });
    else if (kind === "scroll") await page.mouse.wheel(0, val);
    else if (kind === "key") await page.keyboard.press(val);
    else if (kind === "navigate") await page.goto(BASE + val);
    else if (kind === "wait") { /* nothing */ }
    return true;
  } catch (e) { return false; }
}

async function episode(browser, idx, trap) {
  const seed = SEED * 100000 + idx;
  const r = rng(seed + 1);
  const dir = path.join(OUT, `ep_${String(idx).padStart(4, "0")}`);
  fs.mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: WIDTH, height: HEIGHT } });
  if (ZOOM !== 1) await ctx.addInitScript(z => { document.addEventListener("DOMContentLoaded", () => { document.documentElement.style.zoom = String(z); }); }, ZOOM);
  const page = await ctx.newPage();
  await page.goto(`${BASE}/index.html?trap=none${LOOK ? "&look=1" : ""}${HARD ? "&hard=1" : ""}${DYNAMIC ? "&dynamic=" + DYNAMIC : ""}${THEME !== "a" ? "&theme=" + THEME : ""}`);
  await page.waitForTimeout(400);

  const actions = [], log = [], navFrames = [];
  let frame = 0;
  const snap = async () => { await page.screenshot({ path: path.join(dir, `f_${String(frame).padStart(3, "0")}.png`) }); frame++; };
  await snap(); // frame 0: start screen
  actions.push(A.wait); log.push({ kind: "start" });

  const trapAt = trap ? 6 + Math.floor(r() * 10) : -1;            // step that switches the trap on
  const homeAt = trap ? -1 : 6 + Math.floor(r() * 20);            // clean episodes also navigate home once
  let steps = [], stuckStart = -1, stuckSteps = 0, giveUpAfter = 6 + Math.floor(r() * 7);
  let lastFailed = null;
  const labels = [];
  const rst = { goal: pick(r, Object.keys(GOAL_LINK)), selected: new Set(), lastSig: null, lastKind: null, lastClick: null };

  while (frame < STEPS) {
    const step = frame;               // the frame this action produces
    let kind, sel = null, val = null, expect = null;
    if (step === trapAt || step === homeAt) {
      kind = "navigate"; val = `/index.html?trap=${step === trapAt ? trap : "none"}`; steps = [];
    } else if (stuckStart >= 0 && stuckSteps >= giveUpAfter) {
      kind = "navigate"; val = "/index.html?trap=none"; steps = [];       // give up and recover
      labels.push({ type: trap, start: stuckStart, end: step + 1 });
      stuckStart = -1; stuckSteps = 0; // site trap is off after recovery (?trap=none)
    } else if (STYLE === "reader") {
      [kind, sel, val] = await readerAction(page, rst, r);
      if (stuckStart >= 0) stuckSteps++;
      if (kind === "click") { const sig0 = rst.lastSig, url0 = page.url();
        if (LABEL_RELOAD) await page.evaluate(() => { window.__mark = 1; }).catch(() => {});
        expect = async (p) => {
          // --label-reload 1: a click that only reloads the same page (bounce_back) is not progress
          if (LABEL_RELOAD && p.url() === url0 && !(await p.evaluate(() => window.__mark === 1).catch(() => true))) return false;
          return sigOf(p.url(), await readPage(p)) !== sig0; }; }
      rst.lastKind = kind; if (kind === "click") rst.lastClick = sel;
    } else if (stuckStart >= 0) {
      const u = r();                                                       // stuck behaviour
      if (STYLE === "varied") {
        const els = await visibleTargets(page);
        const clickables = els.filter((e) => e.tag === "a" || e.tag === "button").map((e) => e.id).filter((id) => !lastFailed || id !== lastFailed[1]);
        const fields = els.filter((e) => e.tag === "input" && e.type !== "submit").map((e) => e.id);
        if (u < 0.1 && lastFailed) [kind, sel, val, expect] = lastFailed;
        else if (u < 0.45 && clickables.length) { kind = "click"; sel = pick(r, clickables); }
        else if (u < 0.6 && fields.length) { kind = "type"; sel = pick(r, fields); val = pick(r, NAMES); }
        else if (u < 0.75) { kind = "scroll"; val = r() < 0.5 ? 200 : -200; }
        else if (u < 0.87) kind = "wait";
        else if (u < 0.94) { kind = "key"; val = "Escape"; }
        else { kind = "click"; sel = "#overlay-close"; }
        expect = kind === "click" && lastFailed && sel === lastFailed[1] ? expect : null;
      }
      else if (u < 0.5 && lastFailed) [kind, sel, val, expect] = lastFailed;
      else if (u < 0.7) kind = "wait";
      else if (u < 0.8) { kind = "scroll"; val = r() < 0.5 ? 200 : -200; }
      else if (u < 0.9) { kind = "key"; val = "Escape"; }
      else { kind = "click"; sel = "#overlay-close"; }
      stuckSteps++;
    } else {
      const harmlessPopup = LOOK && await page.evaluate(() => { const o = document.getElementById("overlay");
        return !!o && o.classList.contains("harmless") && getComputedStyle(o).display !== "none"; }).catch(() => false);
      if (steps.length === 0) steps = plan(pick(r, ["form", "shop", "wizard"]), r).map((s) => s.slice());
      if (harmlessPopup) { kind = "click"; sel = "#overlay-close"; }          // a normal agent closes a popup first
      else if (STYLE === "varied" && r() < 0.06) {                              // detours that a stuck agent also does
        const v = r();
        if (v < 0.35) { kind = "key"; val = "Escape"; }
        else if (v < 0.6) { kind = "click"; sel = "#overlay-close"; }
        else if (lastFailed && lastFailed[0] === "click") { kind = "click"; sel = lastFailed[1]; }  // double-click habit
        else { kind = "key"; val = "Escape"; }
      }
      else if (r() < 0.12) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; } // harmless detour
      else { const s = steps.shift(); kind = s[0]; sel = s[1]; val = s[2] ? s[2]() : null; expect = s[3]; lastFailed = [kind, sel, val, expect]; }
    }

    const urlBefore = page.url();
    const ok = await doAction(page, kind, sel, val);
    await page.waitForTimeout(650);
    if (page.url() !== urlBefore) navFrames.push(frame);
    let progressed = ok && (!expect || (await expect(page)));
    if (trap && step > trapAt && stuckStart < 0 && labels.length === 0 && (!progressed || (await trapVisible(page)))) {
      stuckStart = frame; stuckSteps = 0;
    }
    if (stuckStart < 0 && !progressed && expect) steps = []; // clean-mode hiccup: restart a task
    actions.push(A[kind === "select" ? "type" : kind]);
    log.push({ kind, sel, val: typeof val === "string" || typeof val === "number" ? val : null, ok, progressed, url: page.url() });
    await snap();
  }
  if (stuckStart >= 0) labels.push({ type: trap, start: stuckStart, end: STEPS });
  fs.writeFileSync(path.join(dir, "meta.json"), JSON.stringify(
    { seed, trap: trap || "none", style: STYLE, look: LOOK, theme: THEME, width: WIDTH, height: HEIGHT, zoom: ZOOM, retry: RETRY, site: SITE, hard: HARD, dynamic: DYNAMIC, labels, actions, nav_frames: navFrames, log }, null, 1));
  await ctx.close();
  return labels;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const server = spawn("python3", ["-m", "http.server", String(PORT), "--bind", "127.0.0.1",
    "--directory", path.join(__dirname, SITE)], { stdio: "ignore" });
  await new Promise((res) => setTimeout(res, 800));
  const browser = await chromium.launch();
  const jobs = [];
  for (let i = 0; i < N_CLEAN; i++) jobs.push([i, null]);
  for (let i = 0; i < N_TRAP; i++) jobs.push([N_CLEAN + i, TRAPS[i % TRAPS.length]]);
  let done = 0, missing = 0;
  const t0 = Date.now();
  try {
    await Promise.all(Array.from({ length: WORKERS }, async () => {
      while (jobs.length) {
        const [idx, trap] = jobs.shift();
        const labels = await episode(browser, idx, trap);
        if (trap && labels.length === 0) missing++;
        if (++done % 20 === 0) console.log(`${done} episodes (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
      }
    }));
  } finally { await browser.close(); server.kill(); }
  console.log(`recorded ${done} episodes to ${OUT}; trap episodes with no stuck label: ${missing}`);
})();
