# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~09:30 UTC (continuous run 76).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried a fix for last run's problem (false alarms when the app switches to dark mode after the warm-up).
- **The fix:** switch off the "usual destination" rule whenever the screen's overall brightness looks unlike anything
  seen in warm-up.
- **It solved the dark-mode problem** (false alarms from about 7 down to 0.06 per 100 steps) **but failed our pre-set
  safety test:** on the first real app it missed more "popup blocks the page" cases (for example 80% caught down to 65%).
  The popup darkens the whole screen, so the fix mistook it for a dark theme. Not adopted.
- **Next idea, written down before testing:** decide once, from the first few screens of a session, whether the app's look
  changed. A theme lasts the whole session; a popup comes later and goes away.

**Still true:** with warm-up and use in the same look, the detector catches 93-96% of stuck sessions on three real apps.
For now, re-run the warm-up when an app's look changes.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
