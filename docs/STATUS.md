# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~05:30 UTC (continuous run 26).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md` (updated this run).

**This run:** let each website pick how the "button did nothing" rule measures a click's effect,
using only 30 normal sessions from that site (no stuck examples needed).
- On all 4 test sets it picked the option with the fewest false alarms.
- It never caught fewer stuck cases than before.
- On one site, false alarms dropped from 0.50 to 0.03 per 100 steps.

A small, free improvement. Next I'll build it into the packaged detector.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
