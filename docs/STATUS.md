# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~11:25 UTC (continuous run 5).*

**Where things stand:** on a website it has never seen, the best stuck detector so far is still
the simplest one: "the screen stopped changing". It catches about two-thirds of the tricky cases.
Our small model, trained from scratch on one website, does not work on a new website.

**This run:**
- **Tried a stronger, pretrained model, but it is blocked.** This cloud computer's network setting
  does not allow downloading pretrained models (huggingface.co is blocked).
- **Tried a no-training rule, but it didn't help.** The rule was "did the page react to the click?".
  It was no better than the simple check unless we accept many more false alarms. One version did
  catch the "busy but stuck" pages that the simple check misses, so that idea stays on the list.

**Needs you (one of these unblocks the most important next step):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat and approve the prompt. It's free, and it lets
   the runs test a pretrained model that already understands screens.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Meanwhile the loop keeps working on:** building more practice websites to train on, and making
the "did the page react?" idea more precise.
