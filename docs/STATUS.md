# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~19:40 UTC (continuous run 81).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested agent sessions that start on a random page instead of the home page (Django admin).
- **No effect:** 91-92% of stuck sessions caught and 0.08-0.19 false alarms per 100 steps, the same as when the detector
  also learned from random-start sessions (91%, 0.11).
- **Honest caveat:** our test agent goes to the home page as its first action, so the risky case, an agent that stays
  on an unfamiliar first page for a while, was not really tested. That is next, with the pass/fail rule already written.

**Look changes tested so far:** dark mode, zoom, window size, start page. All handled.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
