# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~01:45 UTC (continuous run 72).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** set up a third real app of a new kind, Django's built-in admin pages (forms for adding and editing
records, used by many real websites), and recorded 240 agent sessions on it.
- **Result, with no changes to the detector:** 97% of stuck sessions caught, and only 0.08 false alarms per 100 steps.
  Every session where the agent was stuck for 5 or more steps was caught.
- This is one recording; two more are needed before it counts as a firm result.

**Next run:** check one small oddity in the recording tool (a "Home" link click that sometimes does not register),
then record two more Django sessions sets and report a combined result with error ranges.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
