# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~23:15 UTC (continuous run 83).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at how real hangs differ from harmless pauses (last run's new false alarms), without changing
anything yet.
- **Harmless pauses** in our tests are pure idling: the false alarms came right after 3 waits/scrolls in a row in 45 of
  46 cases.
- **During hangs** our test agent mostly keeps trying (clicking again, reloading, pressing Escape); only 5-16% of its
  steps are waits.
- **The catch:** that difference comes from how our test agent was written. A real AI agent might just wait while a page
  hangs, so a fix that goes easy on waiting could make it miss real hangs.
- **Next:** try "give pure waiting a bit more time before alarming", and test it against a new, more patient test agent
  that mostly waits when stuck. The pass/fail rules are written down already.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
