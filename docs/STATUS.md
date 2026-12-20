# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~21:05 UTC (continuous run 94).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** re-scored all four real apps with every improvement adopted so far.
- Datasette, TiddlyWiki and Django: exactly the same numbers as before (the recent changes did not touch them).
- Wagtail: 95% of stuck sessions caught, 0.04 false alarms per 100 normal steps.
- **Also checked the new self-check's cut-off:** it works with 30 warm-up sessions, fails with 20 (misses one Wagtail
  set) and is tight with 40. So it is noisy; the guide now says to warm up on at least 30 sessions.
- **Next:** try to make that self-check steadier by averaging several ways of splitting the warm-up.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
