# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~01:00 UTC (continuous run 132).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried to download the V-JEPA 2 video model (1.3 GB).
- **Blocked:** Hugging Face sends the actual file from a second server, `us.aws.cdn.hf.co`, which is not on the
  allowed list yet. Everything else is ready (the library is installed; the model's license is MIT).
- **Needed from the owner:** add `us.aws.cdn.hf.co` to the allowed domains of the "jepa-worldzero" environment.
- **Also this run:** TiddlyWiki seed 110's extra false alarms come from a normal habit (open the Recent tab, press
  Escape, open it again) that the test agent happened to do 2-4 times as often on that seed. Known limit, no change.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
