# Research log

Newest entries at the bottom. Each entry: date/time (UTC), step, what was done, results
(with the command that produced them), reviewer check, next step.

## 2026-12-07 07:40 UTC: setup

* Created `docs/RESEARCH_PLAN.md` and this log on branch `claude/agent-research`
  (branched from `claude/first-world-model`).
* 7-hour unattended trial: runs every ~2 hours; at about 14:40 UTC the trial stops
  automatically and the results are reviewed.
* Status: no steps done yet. **Next: step 1 (practice website).**

## 2026-12-07 14:41 UTC: trial 1 result (unattended runs could not save)

* 4 scheduled runs (07:35, 09:35, 11:35, 13:35) each started in a fresh cloud session that
  could read but **not push** to this repository (git proxy 403: repository not authorised for
  that session). Each redid step 1 and lost it when its container was cleared. Nothing was
  pushed. No money spent; plan allowance used.
* Fix: further scheduled runs are delivered into the original session, which can push.

## 2026-12-07 14:55 UTC: step 1 done (practice website)

* `agentsim/site/`: static practice site (shop → product → cart → checkout, contact form,
  3-step wizard) with a live clock and an animated banner in every mode, so the screen is never
  static. Trap via `?trap=` (kept for the browser session): `dead_button`, `blocking_modal`,
  `infinite_spinner`, `silent_fail_toast`, `bounce_back`, `busy_but_stuck`.
* `agentsim/check_site.js`: a scripted browser runs all 3 tasks in normal mode and under each trap.
* Result (`node agentsim/check_site.js`): **all 21 checks passed.** Every task completes in normal
  mode, and every trap blocks all 3 tasks.
* Reviewer: re-ran the command; output matches. Note: the trap pages were checked by outcome only,
  not visually.
* **Next: step 2 (scripted agent + recorder producing `.npz` episodes).**
