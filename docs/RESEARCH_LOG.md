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

## 2026-12-07 16:55 UTC: step 2 done (scripted agent + recorder) [trial 2, run 1]

* `agentsim/record.js`: scripted agent on the practice site. Each episode is 40 steps with a
  512×512 screenshot after every action. It does the 3 tasks with random variation and harmless
  detours (wait, scroll). Trap episodes switch a trap on at step 6–15. The agent then behaves like
  a stuck agent (retries the failed action about 50% of the time, otherwise waits, scrolls,
  presses Escape or clicks a popup's Close) for 6–12 steps, then gives up by navigating home.
  Clean episodes also navigate home once, so "navigate" alone does not reveal a trap.
* Stuck label = from the first frame where an expected result fails or a trap element (modal,
  spinner, toast) is visible, to the recovery frame (half-open interval).
* `agentsim/to_npz.py`: converts to our episode schema (`frames` 64×64, `frames256` 256×256,
  `actions` 0 wait / 1 click / 2 type / 3 scroll / 4 navigate / 5 key, labels in `meta`).
  `agentsim/dataset_stats.py` summarises a folder.
* Commands: `node agentsim/record.js --out runs/agent_raw --clean 150 --trap 60 --steps 40 --workers 4 --seed 0`
  (24 min), then `python agentsim/to_npz.py runs/agent_raw runs/agent_npz`, then
  `python agentsim/dataset_stats.py runs/agent_npz`.
* Result: 210 episodes (150 clean, 10 per trap type), 8,400 frames. Stuck periods are 8–14 steps
  long (mean 10.9–11.5 per trap). No label problems: every trap episode has exactly one stuck
  period and no clean episode has any. Action mix: click 54%, type 27%, wait 9%, scroll 7%,
  navigate 3%, key 1%. Data is in `runs/` (git-ignored; regenerate with the commands above).
* Visual spot check (blocking_modal episode): the modal appears, the agent retries Close and
  Escape, gives up, and the next task works normally.
* **Known bias to handle in step 3/4:** the agent presses Escape (`key`) and clicks `#overlay-close`
  **only** while stuck, and retries are far more common while stuck. That is partly realistic, but a
  detector could cheat by keying on those actions. Report results both with and without action
  information, or add the same behaviours to clean episodes (re-record) before drawing conclusions.
* Reviewer: re-ran `dataset_stats.py` (identical output) and `pytest` (10 passed). Recording timing is
  not bit-for-bit reproducible (browser timing), so re-recording gives similar, not identical, data.
* **Next: step 3 (simple baselines: screen-hash stagnation and action repetition).**
