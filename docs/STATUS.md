# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~05:50 UTC (continuous run 86).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested a "patient" test agent (one that mostly waits when stuck) on the other two real apps.
- **Datasette:** 93% of stuck sessions caught, about the same as with the normal agent (90-97%).
- **Notes app (TiddlyWiki):** 100% caught (normal agent: 95-97%).
- **Together with Django last time (92% vs 95%):** a patient agent does not fool the detector on any of the three apps.
- **Next:** look closely at the weakest number, dead buttons on Datasette (only about 2 in 3 caught), to see why.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
