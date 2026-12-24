# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~09:20 UTC (continuous run 136).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked whether the world model at least catches the stuck moments the rules miss.
- **Answer: no.** Adding it to the rules caught nothing extra (still 96%) and raised false alarms about 13-fold
  (0.03 -> 0.36-0.42 per 100 normal steps). The rules' weakest case (buttons that do nothing, 83% caught) is also
  where the world model is weakest (4%).
- **Still blocked:** V-JEPA 2's file comes from `us.aws.cdn.hf.co`, not yet on the "jepa-worldzero" allowed list.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
