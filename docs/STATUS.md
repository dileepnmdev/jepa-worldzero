# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~07:40 UTC (continuous run 87).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at why about 1 in 3 dead-button cases on Datasette are missed.
- **Main reason:** in the missed cases the test agent is stuck only briefly (about 5 steps) and clicks a dead button
  once; the detector needs two "did nothing" clicks. The other clicks go to top-bar links, which still work.
- **No easy fix:** making the "did nothing" check looser would wrongly flag about 120 normal clicks to win back 3.
- **Odd detail:** some "next page" clicks seemed to work although they should be dead. That may be a bug in our test
  recorder; the next run checks it.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
