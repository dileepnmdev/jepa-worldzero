# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~05:10 UTC (continuous run 134).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** built the deciding test for the V-JEPA 2 model, so it can run as soon as the download works.
- **The test:** a small world model on top of the screenshot features predicts what the next screen should look like;
  a big surprise raises an alarm. It is compared with the current rules on a website it was not trained on.
  The bar for "beats the rules" was written down before any V-JEPA 2 numbers exist.
- **Checked it runs** using plain shrunk-down screenshots in place of V-JEPA 2 (a check, not a result).
- **Still blocked:** the model file comes from `us.aws.cdn.hf.co`, which is not yet on the allowed list of the
  "jepa-worldzero" environment.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
