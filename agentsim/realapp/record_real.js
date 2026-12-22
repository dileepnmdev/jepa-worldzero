// Run 47: record an agent using a REAL open-source web app (Datasette, a data browser) served locally, with faults made
// the way they happen in practice: requests intercepted with Playwright (page.route) or a script injected into the page.
//
// Faults (switched on silently part-way through a trap session, then kept until the agent gives up and starts over):
//   request_hangs   page requests (except the home page) never get an answer; the old page stays on screen
//   server_error    page requests answer "500 Internal Server Error"
//   slow_then_error page requests wait 2.5 s, then answer 500
//   dead_clicks     a script error: clicks on links and buttons in the page body do nothing
//   blocking_modal  a popup covers the page; its close button does nothing
//   bounce_back     page requests are redirected back to the page the agent came from
//
// The agent has goals (filter orders, sort products, facet orders, run a SQL query), uses the page through CSS selectors
// and, when an action does not lead anywhere, behaves like a stuck agent (retries, waits, scrolls, goes back, presses Escape,
// clicks something else) until it gives up and starts again from the home page. Output matches record.js (meta.json +
// f_###.png per session), so to_npz.py converts it.
//
// Usage: node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_real47 --clean 4 --trap 6 --seed 47
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const fs = require("fs");
const path = require("path");

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, arr) =>
  (v.startsWith("--") ? a.concat([[v.slice(2), arr[i + 1]]]) : a), []));
const OUT = args.out || "runs/agent_raw_real";
const DB = args.db || "runs/realapp/data.db";
const N_CLEAN = +(args.clean ?? 4), N_TRAP = +(args.trap ?? 6);
const STEPS = +(args.steps ?? 40), WORKERS = +(args.workers ?? 4), SEED = +(args.seed ?? 0);
const PORT = 8900 + (SEED % 90);
// --style persistent (run 48): a less predictable agent. When stuck it tries OTHER ways to reach the same goal (types the
// address, reloads, goes through the database page, re-types the filter, looks at another table) and rarely repeats the
// failed action; normal sessions sometimes take the same detours. Default "real" = run 47 behaviour.
const STYLE = args.style || "real";
const PATIENCE = +(args.patience ?? 0);   // run 86: when stuck (persistent style), wait/scroll with this probability
// --human-typing 1 (run 51): typing first clicks the field (a normal click, so a popup covering it blocks the typing),
// as a person would have to. Default 0 = Playwright fill, which types into a field even under a popup.
const HUMAN_TYPING = args["human-typing"] === "1";
// --intent 1 (run 52, docs/INTENT_SIGNAL.md): log what the agent says it is trying to do at each step. Written only from
// the agent's own plan, never from the fault state. Noise fixed in advance: 30% of plan steps get other wording; a stuck
// agent switches to a new goal with probability 0.15 per step. Uses its own random stream, so the actions are the same
// as without --intent.
const INTENT = args.intent === "1";
// --intent-noise high (run 54 stress test, fixed before recording): 60% reworded plan steps (not 30%); a stuck agent rewords
// its held goal on each step with p = 0.5 ("try again: X", "X again", "X (another way)", "retry: X"); goal switch p = 0.3.
// --intent-noise paraphrase (run 56 stress test, table fixed before recording): as high, and in addition with p = 0.3 a
// reworded plan step, and a stuck agent's restated goal, use a paraphrase with different words (PARA below).
const PARA_ON = args["intent-noise"] === "paraphrase";
// --goal-done 1 (run 59 label fix): a stuck agent whose address-bar visit to its goal URL really shows the goal page (same
// URL after loading, no error page, no popup) has worked around the fault: the stuck label ends at that step, the fault is
// switched off and the agent starts a new task from the start page next step. Default off, so old recordings reproduce.
const GOAL_DONE = args["goal-done"] === "1";
const XY = args.xy !== "0";   // run 108: --xy 0 skips the click-position lookup (run 104), to test whether it changes behaviour
const sameUrl = (a, b) => { try { return new URL(a).href === new URL(b, a).href; } catch { return false; } };
const NOISE_HIGH = args["intent-noise"] === "high" || PARA_ON;
const P_PARA = 0.3;
const PARA = [
  [/^open the (\w+) page$/, (m) => [`navigate to ${m[1]}`, `bring up the ${m[1]} listing`, `head over to ${m[1]}`]],
  [/^filter orders where (\w+) is (.+)$/, (m) => [`only want orders whose ${m[1]} equals ${m[2]}`, `narrow down to ${m[2]} orders`, `find just the ${m[2]} ones`]],
  [/^sort products by (\w+)$/, (m) => [`rank items by ${m[1]}`, `arrange product list by ${m[1]}`]],
  [/^group orders by (\w+)$/, (m) => [`count orders per ${m[1]}`, `break down sales by ${m[1]}`]],
  [/^run the query (.+)$/, (m) => [`execute SQL: ${m[1]}`, `submit ${m[1]}`]],
  [/^look at the next page of results$/, () => ["page forward", "show further rows"]],
  [/^open one of the rows$/, () => ["inspect a single record", "click into an entry"]],
  [/^go back to the start page$/, () => ["head home", "return to the beginning"]]];
const paraphrase = (t, rI) => { for (const [re, f] of PARA) { const m = t.match(re); if (m) return pick(rI, f(m)); } return t; };
const P_REWORD = NOISE_HIGH ? 0.6 : 0.3, P_SWITCH = NOISE_HIGH ? 0.3 : 0.15;
const RETRY_WORDS = [(x) => `try again: ${x}`, (x) => `${x} again`, (x) => `${x} (another way)`, (x) => `retry: ${x}`];
const SYN = [["open the", "go to the"], ["filter orders where", "show only orders where"], ["sort products by", "order the products by"],
  ["group orders by", "see order counts by"], ["run the query", "execute"], ["look at the next page of results", "see more results"],
  ["open one of the rows", "look at a single record"], ["go back to the start page", "return home"]];
function intentFor(sel, goalText) {
  if (/^link:/.test(sel)) return `open the ${{ "link:orders": "orders", "link:products": "products", "link:data": "database" }[sel]} page`;
  if (sel === "next-page") return "look at the next page of results";
  if (sel === "row-link") return "open one of the rows";
  if (sel === "home") return "go back to the start page";
  return goalText;
}
const reword = (t, rI) => { if (rI() >= P_REWORD) return t; if (PARA_ON && rI() < P_PARA) return paraphrase(t, rI); const sw = SYN.find(([a]) => t.startsWith(a)); return sw ? sw[1] + t.slice(sw[0].length) : t; };
const BASE = `http://127.0.0.1:${PORT}`;
const DATASETTE = args.datasette || process.env.DATASETTE || "/home/user/.venv/bin/datasette";
const FAULTS = args.faults ? args.faults.split(",") :
  ["request_hangs", "server_error", "slow_then_error", "dead_clicks", "blocking_modal", "bounce_back"];
const A = { wait: 0, click: 1, type: 2, scroll: 3, navigate: 4, key: 5 };

function rng(seed) { // mulberry32, as record.js
  let s = seed >>> 0;
  return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const pick = (r, xs) => xs[Math.floor(r() * xs.length)];
// Page checks can wait forever while a page load is pending (request_hangs): give each one 1.5 s (run 48).
const within = (p, fallback, ms = 1500) => Promise.race([p.catch(() => fallback), new Promise((res) => setTimeout(() => res(fallback), ms))]);

// A plan step: [kind, sel label (stable name, used by the detector), css selector, value]. Clicks are expected to load a new page.
const goalUrl = { url: "/", text: "" };
function plan(goal, r) {
  const p = planSteps(goal, r);
  return p;
}
function planSteps(goal, r) {
  if (goal === "filter") {
    const col = pick(r, ["status", "city"]);
    const val0 = col === "status" ? pick(r, ["Pending", "Packed", "Shipped", "Late"]) : pick(r, ["Lisbon", "Oslo", "Pune", "Austin", "Lagos"]);
    const val = val0; goalUrl.url = `/data/orders?${col}=${val}`; goalUrl.text = `filter orders where ${col} is ${val}`;
    return [["click", "link:orders", 'a[href="/data/orders"]'], ["select", "filter-column", 'select[name="_filter_column"]', col],
      ["type", "filter-value", 'input[name="_filter_value"]', val], ["click", "filter-apply", 'input[type=submit][value="Apply"]'],
      ...(r() < 0.5 ? [["click", "next-page", 'a[href*="_next="]']] : []), ["click", "row-link", "td.col-id a"],
      ["click", "home", 'nav a[href="/"]']];
  }
  if (goal === "sort") {
    // at 512 px Datasette uses its phone layout (column headers hidden), so sorting goes through the "Sort by" box + Apply
    const col = pick(r, ["name", "category", "price", "stock"]);
    goalUrl.url = `/data/products?_sort=${col}`; goalUrl.text = `sort products by ${col}`;
    return [["click", "link:products", 'a[href="/data/products"]'], ["select", "sort-by", "select#sort_by", col],
      ["click", "filter-apply", 'input[type=submit][value="Apply"]'],
      ["click", "row-link", "td.col-id a"], ["click", "home", 'nav a[href="/"]']];
  }
  if (goal === "facet") {
    const f = pick(r, ["status", "city"]);
    goalUrl.url = `/data/orders?_facet=${f}`; goalUrl.text = `group orders by ${f}`;
    return [["click", "link:orders", 'a[href="/data/orders"]'], ["click", `facet:${f}`, `a[href*="_facet=${f}#facet"]`],
      ["click", "facet-value", `.facet-results a[href*="${f}="]`], ...(r() < 0.5 ? [["click", "next-page", 'a[href*="_next="]']] : []),
      ["click", "home", 'nav a[href="/"]']];
  }
  const q = pick(r, ["select * from staff where team = 'Sales'", "select city, count(*) from orders group by city",
    "select name, price from products order by price desc", "select * from orders where quantity > 7"]);
  goalUrl.url = "/data?sql=" + encodeURIComponent(q); goalUrl.text = `run the query ${q}`;
  return [["click", "link:data", 'a[href="/data"]'], ["type", "sql-editor", ".CodeMirror", q], ["click", "run-sql", 'input[type=submit][value="Run SQL"]'],
    ["click", "home", 'nav a[href="/"]']];
}

async function injectFault(page, fault) {
  if (fault === "dead_clicks") await page.evaluate(() => {
    if (window.__dead) return; window.__dead = 1;
    document.addEventListener("click", (e) => { const t = e.target.closest && e.target.closest("a, button, input[type=submit]");
      if (t && !t.closest("nav")) { e.preventDefault(); e.stopImmediatePropagation(); } }, true);
  }).catch(() => {});
  if (fault === "blocking_modal") await page.evaluate(() => {
    if (document.getElementById("__modal")) return;
    document.body.insertAdjacentHTML("beforeend", '<div id="__modal" style="position:fixed;inset:0;background:#0007;display:flex;' +
      'align-items:center;justify-content:center;z-index:9999"><div style="background:#fff;padding:20px;border-radius:8px;font:16px sans-serif">' +
      '<p><b>Your session needs attention</b></p><p>Please confirm to continue.</p><button id="__close">Close</button></div></div>');
  }).catch(() => {});
}

async function setRoute(page, fault, st) {
  await page.route("**/*", async (route) => {
    const req = route.request();
    const u = new URL(req.url());
    if (req.resourceType() !== "document" || u.pathname === "/" || !st.active) return route.continue();
    if (fault === "request_hangs") return;                       // never answered
    if (fault === "server_error") return route.fulfill({ status: 500, contentType: "text/html", body: "<h1>500 Internal Server Error</h1>" });
    if (fault === "slow_then_error") { await new Promise((res) => setTimeout(res, 2500));
      return route.fulfill({ status: 500, contentType: "text/html", body: "<h1>500 Internal Server Error</h1>" }).catch(() => {}); }
    if (fault === "bounce_back" && st.lastUrl && st.lastUrl !== req.url())
      return route.fulfill({ status: 302, headers: { location: st.lastUrl } });
    return route.continue();
  });
}

async function isError(page) {
  return within(page.evaluate(() => /500 Internal Server Error/.test(document.body ? document.body.innerText : "")), false);
}

async function doAction(page, kind, css, val) {
  const t = { timeout: 1500 };
  try {
    page.__xy = null;
    if (XY && (kind === "click" || kind === "type")) {   // run 104 (as record_wt.js, run 101): element centre on screen, viewport px
      try { const loc = page.locator(css).first(); await loc.scrollIntoViewIfNeeded({ timeout: 500 });
        const b = await loc.boundingBox({ timeout: 500 });
        if (b) page.__xy = [Math.round(b.x + b.width / 2), Math.round(b.y + b.height / 2)]; } catch (e) { page.__xy = null; }
    }
    if (kind === "click") await page.click(css, { ...t, noWaitAfter: true });
    else if (kind === "select") await page.selectOption(css, val, t);
    else if (kind === "type" && css === ".CodeMirror") { await page.click(css, t); await page.keyboard.press("Control+A"); await page.keyboard.type(val); }
    else if (kind === "type") { if (HUMAN_TYPING) await page.click(css, t); await page.fill(css, val, t); }
    else if (kind === "scroll") await page.mouse.wheel(0, val);
    else if (kind === "key" && val === "Reload") await page.reload({ timeout: 5000 });
    else if (kind === "key" && val === "Back") await page.goBack({ timeout: 1500 }).catch(() => {});
    else if (kind === "key") await page.keyboard.press(val);
    else if (kind === "navigate") await page.goto(BASE + val, { timeout: 5000 });
    return true;
  } catch (e) { return false; }
}

async function episode(browser, idx, fault) {
  const seed = SEED * 100000 + idx;
  const r = rng(seed + 1);
  const dir = path.join(OUT, `ep_${String(idx).padStart(4, "0")}`);
  fs.mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: 512, height: 512 } });
  const page = await ctx.newPage();
  const st = { active: false, lastUrl: null };
  const ep = { goalUrl: "/", lastAlt: null, detour: [], intents: [], cur: "look at the start page" };
  const rI = rng(seed + 7);   // intent wording only
  if (fault && fault !== "dead_clicks" && fault !== "blocking_modal") await setRoute(page, fault, st);
  page.on("load", () => { if (st.active) injectFault(page, fault); });
  await page.goto(BASE + "/");
  await page.waitForTimeout(400);
  const log = [{ kind: "start" }], actions = [A.wait], navFrames = [], labels = [];
  let frame = 0;
  // Screenshots through the DevTools protocol: page.screenshot() waits for a pending page load, which never ends under
  // request_hangs (run 47: 20 sessions lost frames that way). A failed capture stops the session rather than leaving a gap.
  const cdp = await ctx.newCDPSession(page);
  const snap = async () => {
    const { data } = await cdp.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(dir, `f_${String(frame).padStart(3, "0")}.png`), Buffer.from(data, "base64")); frame++; };
  await snap();
  const trapAt = fault ? 6 + Math.floor(r() * 10) : -1;
  let steps = [], last = null, stuckStart = -1, stuckSteps = 0, giveUp = 6 + Math.floor(r() * 7), done = false;
  while (frame < STEPS) {
    if (frame === trapAt) { st.active = true; await injectFault(page, fault); }
    let kind, sel = null, css = null, val = null, expectNav = false;
    if (ep.restart) {                                                     // --goal-done: goal reached by address bar
      ep.restart = false; st.active = false; done = true; steps = [];
      kind = "navigate"; val = "/"; sel = null; ep.cur = "start a new task from the start page"; ep.held = undefined;
    } else if (stuckStart >= 0 && stuckSteps >= giveUp) {                 // give up: start over from home, fault off
      labels.push({ type: fault, start: stuckStart, end: frame + 1 });
      st.active = false; done = true; stuckStart = -1; steps = [];
      kind = "navigate"; val = "/"; sel = null; ep.cur = "start over from the start page"; ep.held = undefined;
    } else if (stuckStart >= 0 && STYLE === "persistent") {               // stuck, but trying other routes
      stuckSteps++;
      if (NOISE_HIGH && ep.held === undefined) ep.held = ep.cur;
      if (rI() < P_SWITCH) ep.held = ep.cur = reword(pick(rI, ["open the products page", "sort products by price", "group orders by city",
        "run the query select * from staff", "filter orders where status is Late"]), rI);
      if (NOISE_HIGH) ep.cur = rI() < 0.5 ? pick(rI, RETRY_WORDS)(ep.held) : ep.held;
      if (PARA_ON && rI() < P_PARA) ep.cur = paraphrase(ep.held, rI);
      const u = r();
      if (PATIENCE && r() < PATIENCE) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else if (u < 0.1 && last) [kind, sel, css, val, expectNav] = last;
      else if (u < 0.2) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? 200 : null; }
      else {
        const hasFilter = await within(page.isVisible('input[name="_filter_value"]'), false);
        const hasSql = await within(page.isVisible(".CodeMirror"), false);
        const others = ["/data/staff", "/data/products", "/data/orders"];
        const alts = [["navigate", "address-bar", null, ep.goalUrl, true], ["key", "reload", null, "Reload", true],
          ["click", "home", 'nav a[href="/"]', null, true], ["click", "crumb:data", 'nav a[href="/data"]', null, true],
          ["navigate", "address-bar", null, pick(r, others), true]];
        if (hasFilter) alts.push(["type", "filter-value", 'input[name="_filter_value"]', pick(r, ["Late", "late", "Oslo", "Pending"]), false]);
        if (hasSql) alts.push(["type", "sql-editor", ".CodeMirror", "select * from orders limit 5", false]);
        const choice = alts.filter((a) => !ep.lastAlt || a[1] !== ep.lastAlt[1] || a[3] !== ep.lastAlt[3]);
        [kind, sel, css, val, expectNav] = pick(r, choice);
        ep.lastAlt = [kind, sel, css, val];
      }
    } else if (stuckStart >= 0) {                                         // stuck behaviour
      stuckSteps++;
      const u = r();
      if (u < 0.35 && last) [kind, sel, css, val, expectNav] = last;
      else if (u < 0.5) kind = "wait";
      else if (u < 0.62) { kind = "scroll"; val = r() < 0.5 ? 200 : -200; }
      else if (u < 0.74) { kind = "key"; val = "Back"; sel = "back"; }
      else if (u < 0.84) { kind = "key"; val = "Escape"; }
      else if (u < 0.92 && fault === "blocking_modal") { kind = "click"; sel = "modal-close"; css = "#__close"; }
      else { kind = "click"; sel = "home"; css = 'nav a[href="/"]'; expectNav = true; }
    } else {
      if (!steps.length) {
        steps = plan(pick(r, ["filter", "sort", "facet", "sql"]), r).map((s) => s.slice());
        ep.goalUrl = goalUrl.url; ep.goalText = goalUrl.text;
        ep.intents = steps.map((st) => reword(intentFor(st[1], goalUrl.text), rI));
        if (new URL(page.url()).pathname !== "/") { steps.unshift(["click", "home", 'nav a[href="/"]']);   // tasks start at home
          ep.intents.unshift(reword(intentFor("home", ""), rI)); }
      }
      if (STYLE === "persistent" && !ep.detour.length && r() < 0.08) {    // normal detours a stuck agent also takes
        const v = r(), here = new URL(page.url()).pathname + new URL(page.url()).search;
        if (v < 0.35) ep.detour = [["key", "reload", null, "Reload", true]];
        else if (v < 0.7) ep.detour = [["navigate", "address-bar", null, here, true]];
        else ep.detour = [["navigate", "address-bar", null, pick(r, ["/data/staff", "/data/products", "/data"]), true],
          ["navigate", "address-bar", null, here, true]];
      }
      if (ep.detour.length) { [kind, sel, css, val, expectNav] = ep.detour.shift();
        ep.cur = kind === "key" ? "reload the page" : `go to ${val}`; }
      else if (r() < 0.1) { kind = r() < 0.5 ? "wait" : "scroll"; val = kind === "scroll" ? (r() < 0.5 ? 150 : -150) : null; }
      else { [kind, sel, css, val] = steps.shift(); expectNav = kind === "click"; last = [kind, sel, css, val, expectNav];
        ep.cur = ep.intents.shift() || intentFor(sel, ep.goalText); }
    }
    const urlBefore = page.url();
    st.lastUrl = urlBefore;
    const ok = await doAction(page, kind, css, val);
    await page.waitForTimeout(expectNav && fault === "slow_then_error" && st.active ? 3200 : 900);
    const urlAfter = page.url();
    if (urlAfter !== urlBefore) navFrames.push(frame);
    const sameOk = kind === "navigate" || (kind === "key" && val === "Reload");   // address bar / reload may keep the URL
    const progressed = ok && (!expectNav || ((sameOk || urlAfter !== urlBefore) && !(await isError(page))));
    if (GOAL_DONE && stuckStart >= 0 && kind === "navigate" && val === ep.goalUrl && ok && sameUrl(urlAfter, val) &&
        !(await isError(page)) && !(await within(page.isVisible("#__modal"), false))) {
      labels.push({ type: fault, start: stuckStart, end: frame + 1, ended: "goal_by_address_bar" });
      stuckStart = -1; ep.restart = true;
    }
    if (fault && st.active && !done && stuckStart < 0 && !progressed) { stuckStart = frame; stuckSteps = 0; }
    if (stuckStart < 0 && !progressed) steps = [];                       // clean hiccup: start a new task
    actions.push(A[kind === "select" ? "type" : kind]);
    log.push({ kind, sel, val: typeof val === "string" || typeof val === "number" ? val : null, ok, progressed, url: urlAfter,
      ...(INTENT ? { intent: ep.cur } : {}), ...(page.__xy ? { xy: page.__xy } : {}) });
    await snap();
  }
  if (stuckStart >= 0) labels.push({ type: fault, start: stuckStart, end: STEPS });
  fs.writeFileSync(path.join(dir, "meta.json"), JSON.stringify({ seed, trap: fault || "none", style: STYLE, intent_noise: PARA_ON ? "paraphrase" : NOISE_HIGH ? "high" : (INTENT ? "normal" : null), site: "datasette",
    width: 512, height: 512, human_typing: HUMAN_TYPING, goal_done: GOAL_DONE, patience: PATIENCE, labels, actions, nav_frames: navFrames, log }, null, 1));
  await ctx.close();
  return labels;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const server = spawn(DATASETTE, ["serve", DB, "--port", String(PORT), "--setting", "default_page_size", "12",
    "--setting", "default_facet_size", "5"], { stdio: "ignore" });
  await new Promise((res) => setTimeout(res, 2500));
  for (let w = 0; w < 40; w++) {   // run 104: a cold start can take longer than 2.5 s; wait (up to 20 s more) until it answers
    try { const r = await fetch(`http://127.0.0.1:${PORT}/`); if (r.ok) break; } catch (e) { /* not up yet */ }
    await new Promise((res) => setTimeout(res, 500));
  }
  const browser = await chromium.launch();
  const jobs = [];
  for (let i = 0; i < N_CLEAN; i++) jobs.push([i, null]);
  for (let i = 0; i < N_TRAP; i++) jobs.push([N_CLEAN + i, FAULTS[i % FAULTS.length]]);
  if (args.only) { const keep = new Set(args.only.split(",").map(Number)); jobs.splice(0, jobs.length, ...jobs.filter(([i]) => keep.has(i))); }  // --only 120,126: re-record these
  let n = 0, missing = 0;
  const t0 = Date.now();
  try {
    await Promise.all(Array.from({ length: WORKERS }, async () => {
      while (jobs.length) {
        const [idx, fault] = jobs.shift();
        const labels = await episode(browser, idx, fault);
        if (fault && !labels.length) missing++;
        if (++n % 20 === 0) console.log(`${n} episodes (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
      }
    }));
  } finally { await browser.close(); server.kill(); }
  console.log(`recorded ${n} episodes to ${OUT}; trap episodes with no stuck label: ${missing}`);
})();
