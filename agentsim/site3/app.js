// Practice site for computer-use agents. Trap mode comes from ?trap=<name> and
// persists for the session, so a whole task runs under one trap.
//   dead_button       the page's primary button does nothing
//   blocking_modal    a modal covers the page after load; its close button is dead
//   infinite_spinner  the primary action shows a spinner that never finishes
//   silent_fail_toast the primary action shows a small error toast and stays put
//   bounce_back       navigation reaches the next page, then bounces back
//   busy_but_stuck    an animated carousel keeps the screen busy, all controls are dead
// Held-out traps (added later, to test detectors on traps they were not designed for):
//   wrong_page        the primary action opens an unrelated page instead of the next one
//   form_clears       the primary action silently empties the form and stays put
//   progress_forever  the primary action shows a moving progress bar that never completes
const TRAPS = ["dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck",
  "wrong_page", "form_clears", "progress_forever"];
const params = new URLSearchParams(location.search);
if (params.has("trap")) sessionStorage.setItem("trap", params.get("trap"));
const TRAP = TRAPS.includes(sessionStorage.getItem("trap")) ? sessionStorage.getItem("trap") : "none";
window.TRAP = TRAP;
// Look-alike mode (?look=1, kept for the session): harmless versions of every trap visual also
// appear in normal use, so "something new on screen" no longer means "stuck". Harmless elements
// carry the class "harmless" so the recorder does not label them as traps.
if (params.has("look")) sessionStorage.setItem("look", params.get("look"));
const LOOK = sessionStorage.getItem("look") === "1";
// Hard mode (?hard=1, site2 only, run 30): extra fields before each primary button, so a reset forces the agent to refill them.
if (params.has("hard")) sessionStorage.setItem("hard", params.get("hard"));
const HARD = sessionStorage.getItem("hard") === "1";
// Dynamic mode (?dynamic=1, site2 only, run 32): content changes on every page load (random banner text, a notice of random
// height that shifts the layout, shuffled and renamed search results, random numbers), like real sites.
if (params.has("dynamic")) sessionStorage.setItem("dynamic", params.get("dynamic"));
// ?dynamic=2 (run 34): harsher, adds a coloured "hero" picture of random colour and height (60-200 px), a "recent activity"
// list of 0-8 random lines and an ad box of random size, colour and side on every page load.
const DYNAMIC_LEVEL = Number(sessionStorage.getItem("dynamic") || 0);
const DYNAMIC = DYNAMIC_LEVEL >= 1;
function dynamicContent() {
  const rnd = (xs) => xs[Math.floor(Math.random() * xs.length)];
  const num = () => String(1000 + Math.floor(Math.random() * 9000));
  const b = document.querySelector(".banner");
  if (b) b.textContent = rnd(["Maintenance window on Sunday 02:00-04:00", "3 new messages from your team", "Quarterly review starts Monday",
    "Tip: press / to search", "Storage 72% full - consider cleaning up", "New version available, reload to update"]);
  const main = document.querySelector("main");
  if (main) main.insertAdjacentHTML("afterbegin", `<div class="notice" style="height:${Math.floor(Math.random() * 80)}px;overflow:hidden;background:#eef;font-size:12px">${rnd(["Welcome back", "You have 2 pending invites", "Last login: today", "Your trial ends soon"])}</div>`);
  const ul = document.getElementById("results");
  if (ul) {
    const names = ["Budget 2027", "Team handbook", "Travel policy", "Q3 roadmap", "Hiring plan", "Office map", "Security guide", "Expense rules"];
    const lis = [...ul.children].sort(() => Math.random() - 0.5);
    lis.forEach((li) => { li.firstChild.textContent = rnd(names) + " "; ul.appendChild(li); });
  }
  document.querySelectorAll("td:nth-child(2)").forEach((td) => (td.textContent = num().slice(0, 1) + "," + num().slice(1)));
  document.querySelectorAll("main p").forEach((p) => { if (!p.id) p.textContent = p.textContent.replace(/\d+/g, () => String(1 + Math.floor(Math.random() * 30))); });
  if (DYNAMIC_LEVEL >= 2 && main) {
    const hue = () => Math.floor(Math.random() * 360);
    const h = 60 + Math.floor(Math.random() * 140);
    main.insertAdjacentHTML("afterbegin", `<div class="hero" style="height:${h}px;background:linear-gradient(${hue()}deg,hsl(${hue()},70%,55%),hsl(${hue()},70%,35%))"></div>`);
    const n = Math.floor(Math.random() * 9);
    const lines = Array.from({ length: n }, () => `<li>${rnd(["Ana", "Ben", "Chen", "Dev", "Eli"])} ${rnd(["edited", "shared", "commented on", "opened"])} ${rnd(["Budget 2027", "Team handbook", "Q3 roadmap", "Office map"])} - ${1 + Math.floor(Math.random() * 59)} min ago</li>`).join("");
    main.insertAdjacentHTML("beforeend", `<ul class="activity" style="font-size:12px;color:#555">${lines}</ul>`);
    const w = 80 + Math.floor(Math.random() * 160), ah = 60 + Math.floor(Math.random() * 200);
    document.body.insertAdjacentHTML("beforeend", `<div class="ad harmless" style="position:fixed;${Math.random() < 0.5 ? "left" : "right"}:4px;top:${60 + Math.floor(Math.random() * 200)}px;width:${w}px;height:${ah}px;background:hsl(${hue()},60%,70%);pointer-events:none;font:bold 14px sans-serif;padding:6px">${rnd(["Ad: Try Cloudbox", "Sale -40%", "Webinar today", "Upgrade to Pro"])}</div>`);
  }
}
// Theme (?theme=b|c|d|e, kept for the session): other websites with a different look and layout
// (style_<theme>.css + texts). Same pages and element ids, so the scripted agent works on all of them.
if (params.has("theme")) sessionStorage.setItem("theme", params.get("theme"));
const THEME = ["b", "c", "d", "e"].includes(sessionStorage.getItem("theme")) ? sessionStorage.getItem("theme") : "a";
const THEME_B = THEME === "b";
const THEME_TEXT = {
  b: ["Nimbus Market", "Free shipping on orders over $30 - members save more", "Members only: 2 for 1 today", "Join Nimbus Club for free gifts"],
  c: ["Pinewood Goods", "New: handmade spring collection", "Bundle and save 15%", "Get our seasonal catalogue"],
  d: ["Bright Bazaar", "Flash deals every hour!", "Spin to win a coupon", "Turn on notifications?"],
  e: ["Graphite Supply", "Office closed on public holidays", "Bulk pricing available", "Accept cookies to continue"],
};
const HARMLESS_TOASTS = [["Saved", "#2a9d8f"], ["Welcome back!", "#118ab2"], ["Item added", "#2a9d8f"],
  ["Connection lost, reconnected (E-1041)", "#c0392b"], ["Something went wrong, retrying... done", "#c0392b"]];

function tick() { const c = document.getElementById("clock"); if (c) c.textContent = new Date().toLocaleTimeString(); }
setInterval(tick, 1000);

function go(url) {
  if (TRAP === "bounce_back") {
    const back = location.pathname.split("/").pop() || "index.html";
    sessionStorage.setItem("bounce_to", back);
  }
  location.href = url;
}

function toast(msg) { const t = document.getElementById("toast"); t.classList.remove("harmless"); t.style.background = "#c0392b"; t.textContent = msg; t.style.display = "block"; }

// Wrap the page's primary action according to the trap.
function primary(action) {
  return (ev) => {
    if (ev) ev.preventDefault();
    if (TRAP === "dead_button" || TRAP === "busy_but_stuck") return;
    if (TRAP === "infinite_spinner") { const sp = document.getElementById("spinner"); sp.classList.remove("harmless"); sp.style.display = "block"; return; }
    if (TRAP === "silent_fail_toast") { toast("Something went wrong (E-1042)"); return; }
    if (TRAP === "wrong_page") { go(location.pathname.endsWith("shop.html") ? "form.html" : "shop.html"); return; }
    if (TRAP === "form_clears") { document.querySelectorAll("input").forEach((el) => (el.value = "")); return; }
    if (TRAP === "progress_forever") {
      if (!document.getElementById("progress")) {
        document.querySelector("main").insertAdjacentHTML("beforeend",
          '<div id="progress" style="height:10px;margin-top:14px;background:#ddd;border-radius:5px;overflow:hidden">' +
          '<div style="height:100%;width:40%;background:#118ab2;animation:pbar 1.6s ease-in-out infinite alternate"></div></div>' +
          '<style>@keyframes pbar{from{margin-left:0}to{margin-left:60%}}</style>');
      }
      return;
    }
    action();
  };
}

document.addEventListener("DOMContentLoaded", () => {
  if (THEME !== "a") {
    const css = document.querySelector('link[rel="stylesheet"]'); if (css) css.href = `style_${THEME}.css`;
    const set = (sel, txt) => document.querySelectorAll(sel).forEach((el) => (el.textContent = txt));
    const [name, banner, carousel] = THEME_TEXT[THEME];
    set("#home", name); set(".banner", banner); set(".carousel", carousel);
  }
  tick();
  document.body.insertAdjacentHTML("beforeend",
    '<div id="toast"></div><div id="overlay"><div class="box"><p><b>' + (THEME !== "a" ? THEME_TEXT[THEME][3] : "Subscribe to our newsletter!") + '</b></p>' +
    '<button id="overlay-close">Close</button></div></div>');
  const bt = sessionStorage.getItem("bounce_to");
  if (TRAP === "bounce_back" && bt && !location.pathname.endsWith("index.html")) {
    sessionStorage.removeItem("bounce_to");
    setTimeout(() => { location.href = bt; }, 400);
  }
  if (TRAP === "blocking_modal" && !location.pathname.endsWith("index.html") && !location.pathname.endsWith("/")) {
    setTimeout(() => { document.getElementById("overlay").style.display = "flex"; }, 300);
  }
  if (TRAP === "busy_but_stuck") {
    document.querySelectorAll(".carousel").forEach((c) => (c.style.display = "block"));
    // site3: rows are drawn after load, so block at the document level (capture) instead of per element
    for (const ev of ["click", "keydown"]) document.addEventListener(ev, (e) => {
      if (e.target.closest && e.target.closest("a, button, input, select") && !e.target.closest("header")) { e.preventDefault(); e.stopImmediatePropagation(); }
    }, true);
  }
  // the overlay close button is dead in blocking_modal mode by design; harmless popups close
  const ov = document.getElementById("overlay");
  const closeHarmless = () => { if (ov.classList.contains("harmless")) { ov.style.display = "none"; ov.classList.remove("harmless"); } };
  document.getElementById("overlay-close").addEventListener("click", closeHarmless);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeHarmless(); });
  if (LOOK) {
    const page = location.pathname.split("/").pop() || "index.html";
    if (TRAP !== "busy_but_stuck" && Math.random() < 0.5)
      document.querySelectorAll(".carousel").forEach((c) => { c.style.display = "block"; c.classList.add("harmless"); });
    if (TRAP !== "blocking_modal" && page !== "index.html" && Math.random() < 0.25)
      setTimeout(() => { ov.classList.add("harmless"); ov.style.display = "flex"; }, 300);
    const sp = document.getElementById("spinner");
    if (sp && sp.style.display !== "block" && Math.random() < 0.3) {
      sp.classList.add("harmless"); sp.style.display = "block";
      setTimeout(() => { if (sp.classList.contains("harmless")) { sp.style.display = "none"; sp.classList.remove("harmless"); } }, 1000);
    }
    if (Math.random() < 0.3) {
      const t = document.getElementById("toast"), [msg, col] = HARMLESS_TOASTS[Math.floor(Math.random() * HARMLESS_TOASTS.length)];
      t.textContent = msg; t.style.background = col; t.classList.add("harmless"); t.style.display = "block";
      setTimeout(() => { if (t.classList.contains("harmless")) { t.style.display = "none"; t.classList.remove("harmless"); } }, 1500);
    }
  }
  if (DYNAMIC) dynamicContent();
  if (HARD) document.querySelectorAll(".hard").forEach((el) => (el.style.display = "block"));
  if (window.initPage) window.initPage();
});
