# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~07:40 UTC (continuous run 63).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** wrote up how the detector does on the real web app, using the three corrected test sets together.
- **Catches 93% of stuck sessions** (likely between 91% and 96%), with about **one false alarm every 450 steps** (0.22 per 100).
- Four of the six kinds of problems: 100%. Blocking popups: 93%. Dead buttons: 67%, the weak spot. A third of the missed
  dead-button cases show no failed click at all on screen, just the agent wandering for about 5 steps.
- The summary documents now use these honest numbers; the older, inflated real-app numbers are marked as replaced.

**Next run:** try the small learned model again, but trained and tested on the same app (it only failed when moved to a
new website). First a feasibility check.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
