# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~16:20 UTC (continuous run 67).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested the two fixes for false alarms on the second app (TiddlyWiki), on a fresh recording, with the
pass/fail rule set in advance. **Both failed** and stay switched off. They changed nothing on the first app or the
practice websites either.
- **A bigger finding:** on the fresh recording the detector raised many more false alarms (about 6 per 100 steps,
  against 0.8 before), while still catching 96% of problems. Cause: the app's content keeps changing as test sessions
  add notes, and one rule ("this button usually leads to a screen like this") goes stale.
- Real apps change over time too, so this is a real weakness, not just a test quirk.

**Next run:** measure that drift properly (switch the stale rule off, or learn from sessions spread over time), then
pick one fix to test on fresh data.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
