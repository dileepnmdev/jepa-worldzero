# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~19:30 UTC (continuous run 33).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** added the "remember where each button leads" rule to the packaged stuck detector
(you switch it on with one setting). I checked it against the research version on 7 practice
recordings and it gives the same answers.
- **Catches more:** 90–100% of the hard stuck cases on every recording, against 67–83% without it.
- **Cost:** more false alarms on sites whose pages never change (up to about 1 extra per 100
  agent steps). That's why it is off by default, and reducing this cost is on the to-do list.

**Next run:** test it on websites whose content changes more than in the last test.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
