# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~03:35 UTC (continuous run 49).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried a new "going in circles" check (the agent keeps moving but never reaches a screen it hasn't
seen before) on the real app with the less predictable agent.
- **It didn't work, and it's not adopted.** On a fresh recording it caught nothing extra and added false alarms (the
  pass/fail rule was written down beforehand). Normal use also revisits the same screens a lot, and a stuck agent
  that types web addresses still reaches new screens.
- **Useful side result:** the fresh recording confirms last run's numbers: about 94% of stuck moments caught at
  0.36 false alarms per 100 normal steps. **Dead buttons are the consistent weak spot** (70–75%).

**Next run:** target dead buttons directly: look at the agent's last few clicks instead of its last few actions, since
this agent mixes dead clicks with other things.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
