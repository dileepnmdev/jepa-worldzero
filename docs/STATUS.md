# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~07:35 UTC (continuous run 75).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested what happens when the app looks different from when the detector learned it (Django admin in dark
mode after a warm-up in light mode).
- **It breaks, in one specific way:** it still catches stuck sessions (97%), but false alarms jump from about 0.1 to
  about 7 per 100 steps. With the same look for warm-up and use, it is fine (0.08-0.14).
- **The cause is one rule:** "this button usually leads to that screen" remembers screens as pictures, so a dark version
  of the same page looks unfamiliar. The other rules are unaffected.
- **For now:** re-run the warm-up when an app's look changes (written into the user guide).

**Three-app results (runs 63-74):** 93-96% of stuck sessions caught, 97-98% when stuck 5+ steps, 0.12-0.54 false alarms
per 100 normal steps.

**Next run:** try a simple guard that switches that one rule off when the whole screen looks unlike the warm-up, with
the pass/fail rule written down before testing.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
