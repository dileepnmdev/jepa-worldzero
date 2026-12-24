# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~03:10 UTC (continuous run 133).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** got the V-JEPA 2 test ready while its download is still blocked.
- **Still blocked:** the model file comes from `us.aws.cdn.hf.co`, which is not yet on the allowed list of the
  "jepa-worldzero" environment.
- **Ready:** a script that turns each screenshot into V-JEPA 2 features. Timed on this machine with the model's
  structure: about 0.8 seconds per screenshot, so one recording takes about 2 hours, spread over two rounds.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
