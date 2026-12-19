# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~15:15 UTC (continuous run 79).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed the zoom problem from last run, and the fix is now on.
- The detector's start-of-session look check now compares the page layout as well as brightness.
- **Learned at 100% zoom, used at 125%:** 0.06 false alarms per 100 steps (was 0.33), 93% of stuck sessions caught.
  Dark mode stays fixed (0.06).
- **Safety check passed:** all 14 earlier test sets give exactly the same results; the pass/fail rule was written down
  before the test.
- **Honest caveat:** every test so far started sessions on the app's home page. A session that starts somewhere
  unfamiliar would have one rule switched off. That is the next thing to test, along with a different window size.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
