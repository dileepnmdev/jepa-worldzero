# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~15:30 UTC (continuous run 127).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried letting the detector learn, while in use, which buttons have stopped leading to familiar pages.
- **Why:** Wagtail's false-alarm problem comes from one button whose destination changes after the warm-up.
- **First version (rejected):** it also learned from sessions where the agent really was stuck, and then stopped
  catching "bounced back" problems on a practice site (98% -> 87%).
- **Second version (narrowly rejected):** it only learns from sessions that raised no other alarm. On Wagtail's
  problem recording, false alarms went from 2.5 to 0 per 100 normal steps, with nothing missed. Nothing changed for
  the worse on 14 of 15 recordings, but one practice recording lost 2 catches (1.7 points; the limit set beforehand
  was 1). It stays off.
- **Next:** find out why those 2 were lost before trying again.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
