# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~15:50 UTC (continuous run 91).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** recorded a fair Wagtail test (normal and broken sessions mixed in time).
- **Confirmed the cause:** with a fair order, normal and broken sessions see the same changing lists. So it is the
  website changing over time, not something about the broken sessions.
- **Fair result:** 97% of stuck sessions caught, but 1.53 false alarms per 100 normal steps, all from the "click
  didn't lead anywhere expected" check.
- **Tried a fix** (learn new pages only when the next click confirms them): false alarms almost gone on Wagtail, but
  on the practice sites it missed many "page bounces back" problems (up to 13 points fewer caught). Not used.
- **Lesson:** a job left running after a run ends gets stopped, so every run now finishes its own recordings.
- **Next:** one more fair Wagtail set, then add Wagtail to the summary with this limit.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
