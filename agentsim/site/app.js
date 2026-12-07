// Practice site for computer-use agents. Trap mode comes from ?trap=<name> and
// persists for the session, so a whole task runs under one trap.
//   dead_button       the page's primary button does nothing
//   blocking_modal    a modal covers the page after load; its close button is dead
//   infinite_spinner  the primary action shows a spinner that never finishes
//   silent_fail_toast the primary action shows a small error toast and stays put
//   bounce_back       navigation reaches the next page, then bounces back
//   busy_but_stuck    an animated carousel keeps the screen busy, all controls are dead
const TRAPS = ["dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck"];
const params = new URLSearchParams(location.search);
if (params.has("trap")) sessionStorage.setItem("trap", params.get("trap"));
const TRAP = TRAPS.includes(sessionStorage.getItem("trap")) ? sessionStorage.getItem("trap") : "none";
window.TRAP = TRAP;

function tick() { const c = document.getElementById("clock"); if (c) c.textContent = new Date().toLocaleTimeString(); }
setInterval(tick, 1000);

function go(url) {
  if (TRAP === "bounce_back") {
    const back = location.pathname.split("/").pop() || "index.html";
    sessionStorage.setItem("bounce_to", back);
  }
  location.href = url;
}

function toast(msg) { const t = document.getElementById("toast"); t.textContent = msg; t.style.display = "block"; }

// Wrap the page's primary action according to the trap.
function primary(action) {
  return (ev) => {
    if (ev) ev.preventDefault();
    if (TRAP === "dead_button" || TRAP === "busy_but_stuck") return;
    if (TRAP === "infinite_spinner") { document.getElementById("spinner").style.display = "block"; return; }
    if (TRAP === "silent_fail_toast") { toast("Something went wrong (E-1042)"); return; }
    action();
  };
}

document.addEventListener("DOMContentLoaded", () => {
  tick();
  document.body.insertAdjacentHTML("beforeend",
    '<div id="toast"></div><div id="overlay"><div class="box"><p><b>Subscribe to our newsletter!</b></p>' +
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
    document.querySelectorAll("a, button, input, select").forEach((el) => {
      if (el.closest("header")) return;
      el.addEventListener("click", (e) => { e.preventDefault(); e.stopImmediatePropagation(); }, true);
      el.addEventListener("keydown", (e) => { e.preventDefault(); e.stopImmediatePropagation(); }, true);
    });
  }
  // the overlay close button is dead in blocking_modal mode by design
  if (window.initPage) window.initPage();
});
