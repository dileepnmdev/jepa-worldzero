# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~11:30 UTC (continuous run 41).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** measured how many normal agent sessions the detector has to watch on a new website
before it works well. This is how quickly a customer could start using it.
- **None:** it catches 25–67% of hard stuck cases (only the basic checks work).
- **5 sessions:** about 75–80%, but false alarms depend on luck.
- **10 sessions:** about 87–96%.
- **20 sessions:** 87–98%, and stable no matter which sessions it watched.

**Recommendation:** let it watch about 20 normal sessions on each new website first.

**Next run:** what happens if some of those first sessions were secretly stuck ones? In real use,
nobody checks them by hand.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
