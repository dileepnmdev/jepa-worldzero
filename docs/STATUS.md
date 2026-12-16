# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~05:40 UTC (continuous run 38).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**Heads-up:** the 2-hourly runs paused from Dec 11 to Dec 16 because the cloud session kept
restarting. No work was lost, and the loop is running again.

**This run:** tested whether the small learned model I build here can predict the next screen
on normal sessions it hasn't seen, before using it to spot stuck agents.
- **Barely:** it picks the right next screen 26% of the time. Guessing "nothing changes" gets
  22%. Training longer or making it bigger didn't help.
- On stuck-agent detection it catches only 8% of hard cases (the simple pixel rule catches 62%).

**Conclusion:** a model trained from scratch on a few hundred sessions can't learn what screens
look like. It needs a pretrained image model, which is the one thing I can't get here. I've parked
this until that's unblocked, and the scripts are ready to re-run then.

**Next run:** reduce the false alarms that the best rule adds on simpler websites.

**Needs you (one of these, either unblocks the learned model):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
