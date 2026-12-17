# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~01:45 UTC (continuous run 48).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** made the test agent on the real app (Datasette) less predictable. When stuck, it now tries other ways to
reach its goal (typing the web address, reloading, going through another menu, re-typing the filter) instead of
mostly retrying. Normal sessions take the same detours, so detours alone don't give it away.
- **Result:** the detector catches 92% of stuck moments (was 99% with the predictable agent), and false alarms rose
  from 0.08 to 0.22 per 100 normal steps. Still good, but the earlier number was flattered by the easy agent.
- **Where it struggles:** dead buttons (75%) and a popup that won't close (80%). In the misses the agent keeps
  "doing things" (reloading, typing addresses), so the screen keeps changing even though nothing gets done.

**Next run:** a new check for "going in circles": the agent keeps moving but never reaches a screen it hasn't seen
before. The pass/fail test is written down in advance and will use a fresh recording.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
