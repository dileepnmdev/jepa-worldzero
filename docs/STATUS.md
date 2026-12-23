# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~13:20 UTC (continuous run 126).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at why saves that hang are flagged late on TiddlyWiki and Wagtail.
- **Cause:** the first click on a hanging save looks normal (the page starts saving). Then the agent reloads or
  presses Escape, which changes the screen and restarts the "nothing is changing" count.
- **Only the "led somewhere unexpected" check can flag that first click.** On Wagtail that check is switched off
  (it causes false alarms there). With it on, hanging saves would be flagged within 3 steps 92% of the time instead
  of 71%, but with many more false alarms. Recorded as the cost of the Wagtail setting; no change made.
- **Next:** the open items left are blocked (pretrained video model) or need a different approach; next run picks one.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
