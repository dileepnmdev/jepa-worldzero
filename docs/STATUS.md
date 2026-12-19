# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~13:40 UTC (continuous run 78).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested a browser zoom change after the warm-up (learned at 100%, used at 125%) on Django admin.
- **Still catches the same share of stuck sessions (93%).**
- **False alarms rise a little:** 0.33 per 100 steps instead of 0.06. That is small, but more than the 2x we allow, so it
  counts as a limit.
- Why: last run's look check spots a dark theme by brightness; zoom changes the layout but barely the brightness, so it
  missed 8 of 208 sessions, and those caused all the extra alarms.

**Next run:** try a look check that also compares the page layout, with the pass/fail rule written down before testing.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
