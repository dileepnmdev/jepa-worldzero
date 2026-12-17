# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~07:30 UTC (continuous run 51).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md` (now up to date). **How to use the detector:**
`docs/STUCK_DETECTOR.md`.

**This run:**
- **Brought the results summary up to date** (it stopped 10 runs ago): how much normal use the detector needs, the
  command-line tool, the third practice site, the real app, and the ideas that didn't work. Every number was checked
  against the saved results (three small ones were corrected).
- **Checked whether a weak spot was our test's fault.** Our test robot could type into a box hidden under a popup,
  which a person can't. Fixing that changed little: the detector catches popups 85–100% of the time instead of
  80–100%. So the weak spot is mostly real: an agent that keeps reloading under a popup looks "busy" to the detector.

**Next run:** think through, on paper, what the detector could do if the agent also reported what it is trying to do
at each step (the dead-button and popup misses both come down to not knowing the agent's goal).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
