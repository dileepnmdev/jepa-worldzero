# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~23:45 UTC (continuous run 47).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** first test on a real web app instead of our own practice websites. We ran Datasette (a popular open-source
app for browsing data tables) on this machine and broke it the way real apps break: requests that never answer, server
errors, slow-then-failing pages, buttons killed by a script error, a popup you can't close, pages that send you back.
- **Result:** the detector, unchanged, caught 99% of the times the agent got stuck, with very few false alarms (0.08 per
  100 normal steps).
- **Honest caveat:** the "agent" is still our scripted one, and when it gets stuck it behaves in predictable ways
  (retrying, going back). Real AI agents are less predictable, so this number is likely optimistic.

**Next run:** make the agent less predictable when stuck (try other routes to the same goal) and measure again.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
