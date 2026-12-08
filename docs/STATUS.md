# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~19:15 UTC (continuous run 9).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. Short version: our small AI model
does not beat the simplest check ("the screen stopped changing") on a website it has never seen.

**This run, a small step forward without AI:** a check that learns, for each button, how much the page
normally changes when you click it, and flags clicks that change much less. Combined with the simple
screen check, it catches **80%** of the tricky stuck cases on the unseen website, against 67% for the
screen check alone. The cost is more false alarms: about one in every 2.3 normal sessions instead of
one in 3.3. The next run checks whether this holds up on 3 times more test data.

**Still blocked and still the most important step:** testing a pretrained model that already
understands screens. That needs you to do one of these:
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Problems for the owner:** none besides the blocked download.
