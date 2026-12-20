# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~13:40 UTC (continuous run 90).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** found why the new Wagtail test looked odd (many alarms outside the stuck stretches).
- **Cause:** in Wagtail, lists of pages keep changing as test sessions add and edit pages. Our recorder ran all the
  "something breaks" sessions after all the normal ones, so they saw much more changed lists, and the detector's
  "click didn't lead anywhere expected" check fired there. That made the catch rate look better than it is.
- **Second set (seed 91):** same problem: 95% caught, but 0.83 false alarms per 100 normal steps.
- **Fix in progress:** the recorder can now mix normal and broken sessions in time, so both see the same changes.
  A fair set (seed 92) is being recorded.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
