# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~07:50 UTC (continuous run 123).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked last run's Wagtail improvement on a brand-new Wagtail recording. It found a bigger problem.
- Last run's change made no difference on the new recording (no gain, no harm).
- **Problem:** on this recording the detector raised about 2.5 false alarms per 100 normal steps, about 80 times the
  published Wagtail level. A built-in self-check is meant to switch off the rule behind them on Wagtail, but it
  just missed (9.6% against a 10% bar). The same happened on one earlier Wagtail recording, so it affects 2 of 5.
- **Correction:** I had blamed that earlier case on a change to the recording tool. This new recording didn't use
  that change, so that explanation was wrong or incomplete; the docs now say so.
- **Next:** measure what separates a drifting button from a normal one, before trying any fix.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
