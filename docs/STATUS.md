# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~22:00 UTC (continuous run 106).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked whether the published results hold on fresh recordings (one new recording per app).
- **Catch rates hold everywhere:** Datasette 95.8%, TiddlyWiki 96.6%, Django 95.8%, Wagtail 97.5% (all at or above
  the published numbers).
- **False alarms hold for TiddlyWiki and Django, not for Datasette** (0.56 per 100 normal steps vs 0.22 published) **or
  Wagtail** (2.58 vs 0.04, known since run 101). The results page now says so.
- **Click positions instead of button names** now also checked on TiddlyWiki (95.7% vs 96.6%): works on all four apps.
- **Next:** find where Datasette's extra false alarms come from.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
