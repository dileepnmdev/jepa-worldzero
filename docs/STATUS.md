# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~21:40 UTC (continuous run 82).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested the worst case for the look check: an agent that starts on an unfamiliar page and pauses there
(waits or scrolls 3 times) before doing anything.
- **The look check is fine:** stuck sessions caught stay at 92-93%, the same as when the detector learned from such
  sessions.
- **New problem found:** the pause itself causes false alarms (1.3-2.1 per 100 steps instead of about 0.1). To the
  detector, an agent waiting on purpose looks like an agent waiting for a page that never loads.
- **Next:** measure how hangs and harmless pauses differ (how long, what the agent does) before trying any fix.

**Look changes tested so far:** dark mode, zoom, window size, start page. All handled.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
