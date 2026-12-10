# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~15:40 UTC (continuous run 31).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** tried a small learned rule that remembers, from normal sessions, which screen each
button usually leads to. If a click doesn't lead to any of those screens, twice in a short time,
it says "stuck".
- **On its own** it caught **97–100%** of hard stuck cases on all 6 test sets, including the
  page-reset trap the other rules miss. False alarms were about as low as before.
- **It's a first, tiny version of the world-model idea:** knowing what should happen after an
  action.

**But I don't trust it yet.** Our practice pages look exactly the same on every visit, and real
websites don't. Next run makes pages change their content each time (different results,
numbers, banners, layout) to see whether the rule survives.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
