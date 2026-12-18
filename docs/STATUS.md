# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~10:30 UTC (continuous run 64).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** trained our small learned model (the JEPA-style world model) on one real app and tested it on the same app.
- **Good news:** inside one app it really learns how the app behaves: its guesses of the next screen are twice as good
  as "nothing changes" (on a new website it had been worse than that).
- **But as a stuck detector it is much weaker than the simple rules:** it catches 44-88% of problems with 3-6 times as
  many false alarms (the rules: 90-97%). So it is not added to the product.
- A pretrained image model (see "Needs you") remains the most likely way to make the learned approach competitive.

**Next run:** start a second, very different real app (TiddlyWiki, free and offline: a single-page app where nothing
reloads), to check that the detector's results are not specific to one app.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
