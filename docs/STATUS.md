# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~09:20 UTC (continuous run 124).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked for a way to spot Wagtail's drifting button early, so the detector can stop false-alarming on it.
- **Finding:** during the warm-up, that button behaves like normal buttons on other apps. It only starts landing on
  unfamiliar pages after the warm-up, because the site's content changes as the agent edits pages (47-61% of its
  clicks afterwards vs 10-27% during warm-up).
- **So** no check during warm-up can reliably catch it. Recorded as a known limit with clear advice: for apps whose
  pages change as they are used (editors, CMSs), switch off the "led somewhere unexpected" check.
- **Next:** item 7 (other slow alarm types) or a new held-out recording on TiddlyWiki.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
