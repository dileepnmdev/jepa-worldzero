# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~09:50 UTC (continuous run 40).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`, which has a new section on the current best detector.

**This run:** a final check before switching the "remember where each button leads" rule on for
good. I recorded a brand-new test set (different website style, different agent behaviour, never
used before) and set the pass mark in advance.
- **With the rule:** 87% of hard stuck cases caught. **Without it:** 67%.
- **False alarms:** about the same (0.42 vs 0.39 per 100 agent steps).
- It passed, so the packaged detector now uses this rule by default.

**Next run:** find out how few normal sessions the detector needs before it works on a new
website, i.e. how fast a customer could start using it.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
