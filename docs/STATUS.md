# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~16:55 UTC (continuous run 140).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** the open research is now all waiting on the V-JEPA 2 download, so the loop switches to a light
"waiting" mode. Every 2 hours it checks once whether the download works and runs the tests. When the download works
it goes straight to the V-JEPA 2 test (already built, with its pass mark written down).
- **Needed from the owner:** add `us.aws.cdn.hf.co` to the allowed domains of the "jepa-worldzero" environment
  (environment menu in the session's title bar, then Edit). Or add new questions to `docs/BACKLOG.md`.
- Old backlog items 2-7 closed as done, superseded or known limits.

**Four-app results (run 128 settings; same numbers as run 122):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03. Wagtail's earlier problem recording (about 2.5) is
at 0 since run 128; all five current Wagtail recordings 0.00-0.08. New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
