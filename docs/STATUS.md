# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~23:25 UTC (continuous run 11).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md` (updated this run).

**This run:** tested the best detector on 3 new kinds of stuck situation it was never designed for:
a button that opens the wrong page, a form that silently clears itself, and a progress bar that runs
forever. It still works:
- **Catches:** it finds **78%** of them, against 64% for the plain "screen stopped changing" check
  (a real gain of somewhere between 7 and 20 points).
- **The price:** about twice as many false alarms.

**The overall picture:**
- **Best detector:** simple rules, namely the screen check plus a check that knows how much each
  button normally changes the page.
- **Our AI world model:** it doesn't beat them, because it doesn't work on websites it hasn't seen.
- **The deciding test:** a pretrained model that already understands screens. That is still blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** try to cut the best rule's false alarms without losing what it catches.
