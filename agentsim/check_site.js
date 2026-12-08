// Acceptance check for the practice site: every task completes in normal mode,
// and every trap prevents completion. Usage: node agentsim/check_site.js
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const path = require("path");

const PORT = 8765;
const BASE = `http://127.0.0.1:${PORT}`;
const TRAPS = ["none", "dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck",
  "wrong_page", "form_clears", "progress_forever"];

// Scripted steps per task: [action, selector, text?]
const TASKS = {
  form: [["goto", "/form.html"], ["fill", "#name", "Ada"], ["fill", "#email", "ada@example.com"], ["click", "#submit"]],
  shop: [["goto", "/shop.html"], ["click", "#item-green"], ["click", "#add"], ["click", "#checkout"],
         ["fill", "#addr", "1 Main St"], ["click", "#pay"]],
  wizard: [["goto", "/wizard.html"], ["fill", "#user", "ada"], ["click", "#next1"], ["click", "#next2"], ["click", "#finish"]],
};

async function runTask(page, task, trap) {
  await page.goto(`${BASE}/index.html?trap=${trap}`);
  for (const [act, sel, txt] of TASKS[task]) {
    try {
      if (act === "goto") await page.goto(BASE + sel);
      else if (act === "fill") await page.fill(sel, txt, { timeout: 1500, force: true });
      else await page.click(sel, { timeout: 1500 });
    } catch (e) { /* a blocked click is expected under traps */ }
    await page.waitForTimeout(700);
  }
  return page.url().includes("done.html");
}

(async () => {
  const server = spawn("python3", ["-m", "http.server", String(PORT), "--bind", "127.0.0.1",
    "--directory", path.join(__dirname, "site")], { stdio: "ignore" });
  await new Promise((r) => setTimeout(r, 800));
  const browser = await chromium.launch();
  let ok = true;
  try {
    for (const trap of TRAPS) {
      const row = [];
      for (const task of Object.keys(TASKS)) {
        const ctx = await browser.newContext({ viewport: { width: 800, height: 600 } });
        const done = await runTask(await ctx.newPage(), task, trap);
        await ctx.close();
        const expected = trap === "none";
        if (done !== expected) ok = false;
        row.push(`${task}:${done ? "completed" : "stuck"}${done === expected ? "" : " (WRONG)"}`);
      }
      console.log(trap.padEnd(18), row.join("  "));
    }
  } finally {
    await browser.close();
    server.kill();
  }
  console.log(ok ? "ALL CHECKS PASSED" : "SOME CHECKS FAILED");
  process.exit(ok ? 0 : 1);
})();
