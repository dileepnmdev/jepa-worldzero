# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~17:40 UTC (continuous run 92).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** finished the fourth real app (Wagtail website editor) with two fair test sets.
- **Result:** 96% of stuck sessions caught, but 2.15 false alarms per 100 normal steps (the other apps: 0.12-0.54).
  All of them come from one check ("click didn't lead anywhere expected"), because Wagtail's page lists keep changing.
- **Simple way out:** with that one check switched off, Wagtail gives 95% caught and almost no false alarms
  (0.03-0.06). Other apps need the check, so it can't just be removed everywhere.
- **Next:** see whether the detector can notice by itself that its "where clicks lead" memory has gone stale.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 96% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 2.15 on Wagtail (0.03-0.06 with the destination check off).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
