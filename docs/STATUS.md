# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~09:45 UTC (continuous run 88).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked the odd "next page" clicks from last time.
- **Not a test bug:** the clicks really did nothing, but the browser scrolled down to the link first, so the screen
  changed a lot and the detector thought the click worked.
- **Tried a fix** ("ignore clicks that only scroll the page"): dead buttons caught went from 67.5% to 70%, short of
  the +3 points set beforehand, because the scroll jumps more than a whole screen. Not used; written down as a limit.
- **Next:** start a fourth real app with a different shape (a website editor, Wagtail) so results rest on more than
  three apps.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
