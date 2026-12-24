# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~07:25 UTC (continuous run 135).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** ran the deciding world-model test with the two image models we already have (trained on photos,
not screens), as a stand-in while V-JEPA 2 stays blocked.
- **Result: both fail by far.** On a website it was not trained on, the world model caught 15% (MobileNet) and 23%
  (ResNet) of stuck moments; the simple rules caught 96% of the same ones with far fewer false alarms. Even on its own
  website it caught under a third.
- **What it means:** for V-JEPA 2 to change the decision it would have to close a gap of about 70 points.
- **Still blocked:** V-JEPA 2's file comes from `us.aws.cdn.hf.co`, not yet on the "jepa-worldzero" allowed list.
- Housekeeping: deleted the TiddlyWiki 110 recording (its check is done); runs/ 3.2 GB.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
