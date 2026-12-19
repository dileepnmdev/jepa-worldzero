# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~03:50 UTC (continuous run 73).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed a flaw in the third test app (Django admin) and recorded it twice more.
- **The flaw:** when several test sessions saved at the same moment, the app's small database sometimes refused, so a
  few "normal" sessions really ran into an error page. One setting fixed it: zero errors in nearly 1,000 saves since.
- **Result on two clean recordings, detector unchanged:** 95% of stuck sessions caught (range 92-97%), 0.14 false
  alarms per 100 steps (range 0.06-0.22). When the agent is stuck for 5+ steps: 99% caught.
- Across all three real apps the picture is the same: long stuck periods are almost always caught; what slips through
  is mostly a dead button the agent gives up on after 1-2 tries.

**Next run:** one more Django recording, then one simple table comparing all three real apps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
