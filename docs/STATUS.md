# Status (plain English)

*Updated by every research run. Last update: 2026-12-24 ~11:05 UTC (continuous run 137).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at the rules' weakest case: on Wagtail about 1 in 6 "button does nothing" problems is missed.
- **Why:** in 7 of the 9 missed cases the agent clicked the broken button only once and then got itself out within
  1-5 steps by typing an address. The rules wait for two clicks that do nothing before raising an alarm, which is
  what keeps false alarms low. So most misses are short and fixed by the agent itself. No change made.
- **Still blocked:** V-JEPA 2's file comes from `us.aws.cdn.hf.co`, not yet on the "jepa-worldzero" allowed list.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Partly unblocked (2026-12-24):** huggingface.co is allowed, but the model files come from `us.aws.cdn.hf.co`, which still needs adding.
