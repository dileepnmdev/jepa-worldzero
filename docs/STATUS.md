# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~19:45 UTC (continuous run 69).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** found why the notes app (TiddlyWiki) recording had 7x the false alarms, and fixed it.
- **Cause:** a bug in our recording tool, not the app. All test sessions share one notes server, and every half-written
  note a session left behind stayed on it as a red "Draft" label. Later sessions saw more and more of these labels, so
  their screens slowly stopped matching what the detector learned at the start.
- **Fix and re-test:** half-written notes now stay inside each session. A fresh recording shows no drift at all and the
  detector's best numbers on this app so far: 97% of stuck sessions caught at 0.50 false alarms per 100 steps.
- The earlier notes-app numbers (runs 66-68) are replaced by this one.

**Next run:** record two more clean notes-app sessions sets and report an honest combined summary with error ranges.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
