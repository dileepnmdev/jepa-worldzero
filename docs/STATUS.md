# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~15:20 UTC (continuous run 139).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** repeated the world-model test on a second pair of apps (trained on Datasette, tested on Django).
- **Same result:** the world model caught 28% of stuck moments with 1.9 false alarms per 100 normal steps; the
  rules caught 96% with 0.06. It only notices problems that show a visible error message.
- **Still blocked:** V-JEPA 2's file comes from `us.aws.cdn.hf.co`, not yet on the "jepa-worldzero" allowed list.

**Four-app results (run 128 settings; same numbers as run 122):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03. Wagtail's earlier problem recording (about 2.5) is
at 0 since run 128; all five current Wagtail recordings 0.00-0.08. New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
