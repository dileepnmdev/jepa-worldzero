# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~07:50 UTC (continuous run 39).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run (a win):** fixed most of the false alarms from the best rule ("remember where each
button leads"). The fix is small: only raise the alarm when the *same* button fails to lead where
it should twice in a short time, not any two buttons.
- **On its own, the rule now almost never false-alarms** (0 to 0.14 per 100 agent steps, was up to
  0.83) and catches nearly as many stuck cases.
- **Checked on 7 recordings it had never seen:** fewer false alarms on 6 of 7, and about the same
  share of stuck cases caught (96% vs 96%).
- It's now the setting used in the packaged detector.

**Next run:** test it on one brand-new recording to decide whether this rule should be on by
default.

**Needs you (one of these, it unblocks the learned model):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
