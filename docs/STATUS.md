# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~21:40 UTC (continuous run 10).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** re-tested last run's best idea on 3 times more data from the unseen website. It holds:
- **The idea:** a check that knows how much each button normally changes the page, added to the
  simple "screen stopped changing" check.
- **Catches:** it finds **86%** of the tricky stuck cases, against 73% for the simple check alone.
  With this much data we can say the gain is real: somewhere between 6 and 19 points.
- **The price:** about twice as many false alarms, roughly one in every 1.6 normal sessions
  instead of one in 2.9.

**Important:** this progress uses simple rules, not our AI world model. The world model still does
not beat these rules.

**Still blocked and still the deciding step:** testing a pretrained model that already
understands screens. That needs you to do one of these:
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** new kinds of traps the rules were not designed for, to see whether they still work.
