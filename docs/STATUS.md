# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~13:00 UTC (continuous run 138).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** brought the main results summary (`docs/AGENT_STUCK_RESULTS.md`) up to date with the last 12 runs,
and corrected the Wagtail caveat below (its problem recording is fixed since run 128).
- **Still blocked:** V-JEPA 2's file comes from `us.aws.cdn.hf.co`, not yet on the "jepa-worldzero" allowed list.

**Four-app results (run 128 settings; same numbers as run 122):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03. Wagtail's earlier problem recording (about 2.5) is
at 0 since run 128; all five current Wagtail recordings 0.00-0.08. New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
