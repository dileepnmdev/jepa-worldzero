# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~01:20 UTC (continuous run 12).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** tried to keep the best rule's extra catches while cutting its extra false alarms.
It can't really be done: at the same number of false alarms as the plain "screen stopped
changing" check, the best gain is only about 4 points. So the better rule is a trade-off:
- **To catch more** stuck agents (about 86% instead of 73%), accept about twice the false alarms.
- **For fewer false alarms,** stay with the plain check.

**Overall picture (unchanged):** simple rules are the best detectors so far. Our AI world model
doesn't beat them, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** look at what actually causes the false alarms, to see whether any rule or model
could avoid them.
