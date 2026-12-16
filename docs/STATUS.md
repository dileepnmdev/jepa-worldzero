# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~19:45 UTC (continuous run 45).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed the false-alarm problem found last run on the third practice website.
- **The problem:** the "screen hasn't changed" check looked at a tiny copy of the screen, so small changes like a cart
  counter going up looked like nothing happened.
- **The fix:** look at a sharper copy, and ignore spots that change all the time anyway (like a clock).
- **Tested fairly:** the pass/fail rule was written down last run, and the test used a fresh recording made before the
  fix was chosen. False alarms went from about 4.6 to 0.4 per 100 steps, and it still catches 98% of the hard cases.
  On the 4 older websites, hard-case catches stayed the same and false alarms went down. It is now the default.
- **One cost to watch:** on the hardest older recording it misses a few more easy traps (87% → 83%), and the
  command-line tool is slower (about 5 seconds instead of 1).

**Next run:** check the sharper check on the "busy" websites (random pictures and ads), where it might miss more.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
