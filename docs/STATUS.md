# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~21:50 UTC (continuous run 70).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** with last run's recording bug fixed, recorded the notes app (TiddlyWiki) two more times and combined all
three clean recordings into one honest result.
- **Notes app:** 96% of stuck sessions caught (range 94-98%), 0.54 false alarms per 100 steps (range 0.40-0.69).
- **For comparison, the first real app (Datasette):** 93% caught, 0.22 false alarms. So the detector works on two very
  different real apps without changes.
- **What it still misses:** mostly "dead button" cases where the agent was stuck for only 2-3 steps before moving on.

**Next run:** check whether those very short stuck moments are the only misses on both apps; if so, report a separate
"really stuck" number next to the headline.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
