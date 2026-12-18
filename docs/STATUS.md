# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~01:40 UTC (continuous run 60).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** re-checked the original "read the agent's notes" result on fresh, correctly labelled test data.
- **Result:** notes help only a little (dead buttons 75% to 80%, all problems 95% to 97%), with no extra false alarms.
  That is below the bar we set in advance, so we call the benefit unproven. The earlier "+25 points" claim is withdrawn
  in the docs.
- **Where the detector stands on the real app (honest labels):** catches 90-95% of all problems, 60-75% of dead buttons,
  80-95% of blocking popups, at 0.14-0.39 false alarms per 100 steps.

**Next run:** look at why blocking popups are sometimes missed (diagnosis first, then one fix decided in advance).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
