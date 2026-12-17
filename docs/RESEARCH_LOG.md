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

## 2026-12-07 18:40 UTC: step 3 done (simple baselines) [trial 2, run 2]

* `agentsim/common.py`: fixed data split used by every later step (clean 0–89 train, 90–119
  calibrate, 120–149 clean test for false alarms; trap 150–209 test), event matching (tolerance 1 step)
  and the results table. `agentsim/baselines.py`: screen-hash stagnation, action repetition, both
  combined, a bias check, and a full parameter grid.
* Command: `PYTHONPATH=.:agentsim python agentsim/baselines.py runs/agent_npz runs/agent_raw reports/agent-baselines`
  (tables in `reports/agent-baselines/baselines.md`, numbers in `baselines.json`). 10 test episodes per trap,
  so each recall number moves in steps of 10 points.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| Screen-hash (h=2, N=3) | 100% | 100% | 90% | 50% | 90% | 20% | 75% | 53% | 77% | 0.58 |
| Action repetition (k=3, W=4) | 70% | 80% | 80% | 70% | 70% | 70% | 73% | 70% | 98% | 0.00 |
| Both combined | 100% | 100% | 90% | 90% | 100% | 90% | 95% | 93% | 81% | 0.58 |
| Best grid setting (repeat k=2, W=3), picked on test | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 82% | 0.67 |

* **What this means:** the screen-only baseline behaves as expected (fails on busy_but_stuck 20% and
  silent_fail_toast 50%). But the action-repetition baseline is very strong, because our scripted stuck agent
  retries the same click about half the time (immediate repeated clicks: 0.0 per 100 steps in clean test episodes vs 5.5 in trap episodes). Removing Escape/Close
  clicks barely changes it (72% vs 73%), so the bias is the **retries**, not those two actions.
* **Consequence for the plan:** on this dataset the step-5 bar ("beat both baselines on hard cases by ≥15
  points") cannot be met against the combined baseline (93% on hard cases). Two fair comparisons remain:
  (a) world model vs the screen-only baseline (53% on hard cases), both seeing only the screen;
  (b) re-record with a harder agent that rarely repeats itself while stuck (varies targets, scrolls,
  types), which is what real LLM agents often do. Recommend doing (b) before claiming anything.
* Reviewer: re-ran the script twice (identical output, md5 match); `pytest` 10 passed. The "best grid setting" row is
  tuned on the test set and is an optimistic upper bound only. UNVERIFIED: whether real computer-use
  agents repeat actions as often as our scripted one; no real-agent data yet.
* **Next: step 4 (world model on agent sessions), reported against the screen-only baseline and, separately,
  with action input; then consider re-recording with a less repetitive stuck agent.**

## 2026-12-07 20:45 UTC: step 4 done (world model on agent sessions) [trial 2, run 3]

* `agentsim/world_model.py`: trains the existing tiny JEPA world model (unchanged code) on the 90 clean
  training sessions, calibrates thresholds on the 30 clean calibration sessions, then scores the test split
  from step 3. Agent actions already fit the model's action vocabulary (0 wait … 5 key), so `N_ACTION_TOKENS`
  did not need to change. "Wait" plays the role of "no input".
* One setting changed from the game version: web pages always change a little (live clock, banner), so the
  game's scene-cut rule (more than 5% of the screen changing) excluded 94% of clean steps and crashed calibration.
  Changed to "more than half the screen changed = page change", chosen from clean calibration data only
  (4% of clean steps).
* Command: `PYTHONPATH=.:agentsim python agentsim/world_model.py runs/agent_npz runs/agent_raw reports/agent-world-model 3000 1500`
  (20 min on CPU). Prediction error on clean test: 0.038 vs 0.102 for "assume the screen doesn't change".
  The calibration level (0.995) was fixed before looking at test results; 0.99 and 0.999 are also in the report.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only | 30% | 100% | 50% | 100% | 20% | 100% | 67% | 73% | 94% | 0.08 |
| World model + actions | 50% | 100% | 60% | 100% | 80% | 100% | 82% | 93% | 93% | 0.08 |
| Baseline: screen-hash | 100% | 100% | 90% | 50% | 90% | 20% | 75% | 53% | 77% | 0.58 |
| Baseline: action repetition | 70% | 80% | 80% | 70% | 70% | 70% | 73% | 70% | 98% | 0.00 |
| Baseline: both combined | 100% | 100% | 90% | 90% | 100% | 90% | 95% | 93% | 81% | 0.58 |

* **What this means:**
  * Screen-only vs screen-only (the fair test): the world model beats the screen-hash baseline on the hard cases by
    **20 points (73% vs 53%) with about 7× fewer false alarms (0.08 vs 0.58 per 100 steps)**. It catches every
    silent error toast and every busy-but-stuck screen, which the screen-hash mostly misses.
  * It is worse on the "easy" cases where the screen simply stops: dead button 30% vs 100%, spinner 50% vs 90%,
    bounce-back 20% vs 90%. Its "screen stopped changing" signal almost never fires (2%), because the live clock
    keeps the screen moving. Nearly all its catches come from the "surprise" signal.
  * With actions it ties the combined baseline on hard cases (93% vs 93%) and is lower overall (82% vs 95%), so
    it does **not** yet meet the step-5 bar (beat both baselines by ≥15 points on hard cases). As step 3 noted, the
    combined baseline is inflated by our scripted agent's habit of repeating the same click.
* **Doubts:** the toast, popup and carousel never appear in clean sessions, so "surprise" may just be noticing
  "something new is on screen". A simple "never-seen-before screen region" check might do as well. UNVERIFIED.
  10 test sessions per trap, so each number moves in steps of 10 points.
* Reviewer: re-ran the full script from scratch (training included) into a separate folder: every results table
  and the prediction error are identical. `pytest`: 10 passed.
* **Next: step 5 (improve or stop). Suggested first improvement: re-record with a stuck agent that rarely repeats
  the same click, so the action-repetition baseline is not inflated; second: a "never-seen-before screen region"
  baseline to test whether "surprise" is more than novelty detection.**

## 2026-12-08 04:05 UTC: backlog item 1 done (less repetitive stuck agent) [continuous run 1]

* `agentsim/record.js --style varied` (the original style is still the default, so step 2 data can be reproduced):
  a stuck agent now retries the failed action only ~10% of the time; otherwise it clicks other visible
  buttons/links (~35%), types into a field, scrolls, waits, presses Escape or clicks Close. Clean sessions now
  also press Escape, click Close and sometimes repeat a click (~6% of steps).
* Commands: `node agentsim/record.js --out runs/agent_raw_v2 --clean 150 --trap 60 --steps 40 --workers 4 --seed 1 --style varied`
  (25 min), `python agentsim/to_npz.py runs/agent_raw_v2 runs/agent_npz_v2`, `python agentsim/dataset_stats.py runs/agent_npz_v2`,
  then `PYTHONPATH=.:agentsim python agentsim/baselines.py runs/agent_npz_v2 runs/agent_raw_v2 reports/agent-baselines-v2` and
  `PYTHONPATH=.:agentsim python agentsim/world_model.py runs/agent_npz_v2 runs/agent_raw_v2 reports/agent-world-model-v2 3000 1500` (21 min).
* Data: 210 sessions (150 clean, 10 per trap), stuck periods 8–14 steps, no label problems. Immediate repeated clicks:
  1.1 per 100 steps in clean test vs 2.1 in trap sessions (was 0.0 vs 5.5), and Escape / Close now appear in both.
* Same split, same code and settings as step 4; thresholds from clean calibration only (quantile 0.995 fixed in advance).

| Detector (v2 data) | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only | 30% | 100% | 30% | 80% | 30% | 90% | 60% | 67% | 98% | 0.00 |
| World model + actions | 50% | 100% | 30% | 80% | 50% | 90% | 67% | 73% | 96% | 0.33 |
| Baseline: screen-hash | 80% | 100% | 70% | 30% | 80% | 30% | 65% | 47% | 72% | 0.75 |
| Baseline: action repetition | 30% | 40% | 30% | 10% | 30% | 30% | 28% | 23% | 86% | 0.08 |
| Baseline: both combined | 80% | 100% | 80% | 30% | 80% | 40% | 68% | 50% | 74% | 0.75 |

* **What this means:**
  * With a more realistic stuck agent, the action-repetition baseline collapses (73% → 28% overall), and the combined
    baseline drops from 93% to 50% on the hard cases.
  * The world model barely changes, and now **meets the plan's bar on the hard cases**: 73% vs 50% for the best baseline
    (+23 points) with fewer false alarms (0.33 vs 0.75 per 100 steps). Screen only vs screen only: 67% vs 47% (+20) with
    zero false alarms on the 30 clean test sessions.
  * Overall (all six traps) it is roughly level with the baselines (67% vs 68%): it is still weak when the page simply
    stops responding (dead button 50%, spinner 30%, bounce-back 50%), and its "screen stopped changing" signal never fires
    (live clock). Almost all its catches come from the "surprise" signal.
* **Doubts (UNVERIFIED):** (1) the toast, popup and carousel never appear in clean sessions, so "surprise" may be plain
  novelty detection; backlog item 2 tests this and is now the most important check. (2) 10 trap sessions per type, so
  each recall moves in steps of 10 points. (3) Still a scripted agent on one practice website.
* Reviewer: re-ran the baselines (identical file) and the full world-model script from scratch, training included
  (every results table identical). `pytest`: 10 passed.
* **Next: backlog item 1 ("never-seen-before screen" baseline).**

## 2026-12-08 05:20 UTC: backlog item "never-seen-before screen" baseline done [continuous run 2]

* `agentsim/novelty.py`: memorise every 8×8-pixel patch of the clean training screenshots (per grid position); a step's
  novelty = mean of its 2 most unfamiliar patches (distance to the nearest remembered patch). Threshold from clean
  calibration sessions at quantile 0.995, the same rule as the world model. No training, runs in 30 s.
* Command: `PYTHONPATH=.:agentsim python agentsim/novelty.py runs/agent_npz_v2 runs/agent_raw_v2 reports/agent-novelty-v2`
  (v1 data: same script with `runs/agent_npz runs/agent_raw`).

| Detector (v2 data) | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| **Novelty only** | 80% | 100% | 100% | 90% | 70% | 100% | **90%** | **87%** | 91% | 0.50 |
| World model + actions (run 1) | 50% | 100% | 30% | 80% | 50% | 90% | 67% | 73% | 96% | 0.33 |
| World model, screen only (run 1) | 30% | 100% | 30% | 80% | 30% | 90% | 60% | 67% | 98% | 0.00 |
| Screen-hash + repetition | 80% | 100% | 80% | 30% | 80% | 40% | 68% | 50% | 74% | 0.75 |

  At the strictest setting (q=0.999) novelty still gets 80% on hard cases with 0 false alarms (world model screen only:
  73% / 0.00 on the step-4 data, 67% / 0.00 on v2). On the v1 data novelty gets 100% on every trap (0.58 false alarms).
* **What this means (important):** the doubt from step 4 is confirmed. On our practice site, a simple "have I seen this
  screen before?" check **beats the world model** on the hard cases (87% vs 73%) at a similar false-alarm rate. So the
  world model's earlier win over the simple checks does **not** show that it understands anything about cause and effect.
  The practice site is too easy: every trap shows something that never appears in normal use.
* Why even dead buttons look "new" is not certain: the trap draws nothing. A likely cause is that after clicking a button
  that does nothing, the page stays in a state normal sessions never show (e.g. a highlighted button on a filled form,
  because in normal use the page moves on). UNVERIFIED.
* **Why this does not kill the idea:** a real agent visits websites it has never seen, so in the real world nearly every
  screen is "new" and a novelty check would raise constant false alarms. The fair test is one where novelty cannot work:
  (a) normal sessions also contain harmless popups, spinners that finish, success toasts and moving carousels, and
  (b) the model is tested on a website it never saw in training. Only then can the world model show whether it predicts
  *what an action should do*, which is the real product claim. These are now the top backlog items.
* Reviewer: re-ran the script (identical output); `pytest` 10 passed.
* **Next: backlog item 1 (harmless look-alikes in normal sessions).**

## 2026-12-08 08:10 UTC: backlog item "harmless look-alikes in normal sessions" done [continuous run 3]

* Site: new look-alike mode (`?look=1`, kept for the session). In normal use, harmless versions of every trap visual
  now appear at random: a moving carousel (50% of pages), a popup whose Close button works (25%), a loading spinner
  that stops after 1 s (30%), and a small message for 1.5 s (30%; some red, e.g. "Connection lost, reconnected
  (E-1041)"). They carry a `harmless` class so the recorder does not label them as traps. The recorder (`--look 1`) makes
  a normal agent close a harmless popup before continuing. `node agentsim/check_site.js` still passes (look mode is off by default).
  Visual check: a clean session shows popups, carousels, messages and a spinner.
* Commands: `node agentsim/record.js --out runs/agent_raw_v3 --clean 150 --trap 60 --steps 40 --workers 4 --seed 2 --style varied --look 1`,
  `to_npz.py runs/agent_raw_v3 runs/agent_npz_v3`, then `baselines.py`, `novelty.py` and `world_model.py ... 3000 1500` on
  `runs/agent_npz_v3 runs/agent_raw_v3` (reports in `reports/agent-*-v3/`). 210 sessions, stuck periods 8–14 steps, no label problems.

| Detector (v3 data, look-alikes) | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| Novelty only | 90% | 100% | 100% | 100% | 80% | 90% | 93% | 90% | 86% | 0.75 |
| Novelty only, strict (q=0.999) | 10% | 100% | 20% | 20% | 50% | 50% | 42% | 40% | 97% | 0.00 |
| World model + actions | 20% | 20% | 10% | 0% | 10% | 40% | 17% | 17% | 77% | 0.25 |
| World model, screen only | 20% | 20% | 10% | 0% | 10% | 20% | 13% | 10% | 80% | 0.25 |
| Screen-hash + repetition | 40% | 100% | 50% | 60% | 50% | 50% | 58% | 53% | 85% | 0.83 |
| Screen-hash | 30% | 100% | 50% | 20% | 40% | 30% | 45% | 30% | 82% | 0.75 |

* **What this means (bad news for the current model):**
  * The tiny world model **collapses** (73% → 17% on hard cases) once harmless popups, spinners and messages are normal.
    Its next-screen prediction also gets much worse (error 0.077 vs 0.104 for "nothing changes"; it was 0.043 vs 0.099).
    Its catches came from "something unusual appeared", and that no longer separates traps from normal use.
  * The simple checks also get worse (screen-hash + repetition 50% → 53%, but screen-hash alone 47% → 30%).
  * The novelty check is still at 90%, but it drops to 40% at its strictest setting, so it now sits close to its
    false-alarm limit. It mostly fires right after the agent clicks the page's main button (submit / add / next).
* **Checked and ruled out:** the clock. Trap sessions are recorded last, so their clock shows times never seen in training.
  Hiding the clock row changes nothing (v3: 90% → 90% hard; v2: 87% → 90%).
* **UNVERIFIED (likely):** novelty still works because the screen *right after a main-button click* never looks like that
  in normal use: normally the page moves on, but under a trap it stays with a pressed/focused button, a red error, or a
  spinner that never ends. That is a real clue, but one a novelty check can only learn **for one website**: on a site it
  has never seen, everything is new. The held-out website test decides this.
* Reviewer: re-ran baselines, novelty and the full world-model script from scratch: all results identical. `pytest` 10 passed.
* **Next: backlog item 1 (held-out website).**

## 2026-12-08 09:50 UTC: backlog item "held-out website" done [continuous run 4]

* Website B ("Nimbus Market", `?theme=b`, `agentsim/site/style_b.css`): same pages and buttons as site A, but a different
  look: dark colours, orange header with the clock on the left, left-aligned layout, banner at the bottom, pill
  buttons, one-column product list, messages top-left, square spinner, different texts. Visual check done.
  Limitation: the page *structure* and tasks are the same as site A, so this is an easier held-out test than a real new website.
* Recorder: `--theme b`. Command: `node agentsim/record.js --out runs/agent_raw_b --clean 60 --trap 60 --steps 40 --workers 4 --seed 3 --style varied --look 1 --theme b`,
  then `to_npz.py runs/agent_raw_b runs/agent_npz_b`. 120 sessions (60 clean, 10 per trap), no label problems.
* `agentsim/cross_site.py`: novelty and world model learn from site A (v3 data, clean sessions 0–89); test on site B
  (clean 30–59 for false alarms, traps 60–119). Thresholds set two ways, both without trap labels: **zero-shot** (from site A's
  clean calibration sessions) or **warm-up** (from 30 normal sessions on site B). Command:
  `PYTHONPATH=.:agentsim python agentsim/cross_site.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site` (21 min).

| Detector, tested on unseen site B | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| **Screen-hash (no training)** | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | **67%** | 77% | 0.75 |
| Screen-hash + repetition | 60% | 100% | 60% | 60% | 50% | 90% | 70% | 67% | 75% | 0.75 |
| Novelty, zero-shot | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 2.50 |
| Novelty, warm-up on B | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | n/a | 0.00 |
| World model, screen only, zero-shot | 90% | 100% | 80% | 90% | 90% | 100% | 92% | 93% | 42% | 6.33 |
| World model, screen only, warm-up on B | 0% | 100% | 20% | 10% | 20% | 0% | 25% | 10% | 100% | 0.08 |
| World model + actions, zero-shot | 90% | 100% | 80% | 90% | 90% | 100% | 92% | 93% | 42% | 6.33 |
| World model + actions, warm-up on B | 10% | 100% | 20% | 0% | 20% | 0% | 25% | 7% | 100% | 0.08 |

* **How to read the zero-shot rows:** their high recall is meaningless. On site B almost every screen looks new to them, so the
  alarm is on nearly all the time: 2.5 (novelty) and 6.3 (world model) false alarms per 100 steps, i.e. one to three false
  alarms in every normal 40-step session. Novelty's 100% precision only means one long alarm covers each whole session.
* **What this means (decisive for the current model):**
  * The tiny world model does **not** carry over to a new website. On site B its next-screen prediction is worse than "nothing
    changes" (error 0.54 vs 0.41; on site A it was 0.077 vs 0.104). Zero-shot it alarms constantly; after a warm-up on site B
    it catches only 7–10% of the hard cases.
  * Novelty fails the same way, as expected: a memory of one website says nothing about another.
  * The only detector that works on the unseen site is the one that learns nothing: **screen-hash, 67% on hard cases**
    (it does better on site B than on site A, 30%, probably because B's banner and carousel change less per step. UNVERIFIED).
* **Conclusion so far:** a world model trained from scratch on one small website is not a product. To have any chance it must
  understand screens in general, i.e. a pretrained encoder trained on many different screens (V-JEPA 2 or a pretrained image
  model), and/or training data from many different websites. This is now the top of the backlog.
* Reviewer: re-ran `cross_site.py` from scratch (training included): every number identical. `pytest` 10 passed;
  `check_site.js` all checks passed (site A unchanged by the theme code).
* **Next: backlog item 1 (pretrained encoder on CPU).**

## 2026-12-08 11:20 UTC: pretrained encoder BLOCKED; no-training "did the page react to the click?" rule tried [continuous run 5]

* **Backlog item 1 (pretrained encoder on CPU) is blocked by this cloud environment's network settings.** The proxy refuses
  huggingface.co and download.pytorch.org ("no rule or network setting allows this host"); PyPI works but does not host model
  weights. Checked with `curl -I` on the model config / weight URLs. Under the hard rules an unattended run cannot change network
  settings, so this needs the owner: either allow `huggingface.co` for this environment (one approval in Claude), or run the
  V-JEPA 2 Colab notebook (`notebooks/colab_train_vjepa2.ipynb`). Nothing was downloaded or changed.
* Moved on to the next item that can be done here: `agentsim/effect_rule.py`, a no-training rule. For each step, effect = fraction
  of 8×8-pixel screen patches that changed; a click is "ineffective" if its effect is at or below a threshold (10th percentile of
  clean clicks, from site A, or from a 30-session warm-up on site B); alarm when ≥ 2 of the last 5 actions were ineffective clicks.
  Settings fixed before looking at test results. Variant `new` ignores patches that were already moving at the previous step
  (clock, banner, carousel).
* First attempt bug, fixed before the numbers below: with a threshold of exactly 0 (variant `new`), "effect < threshold" can never
  be true, so the rule never fired; changed to "≤".
* Commands: `PYTHONPATH=.:agentsim python agentsim/effect_rule.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-effect-rule all`
  (and `... reports/agent-effect-rule-new new`). Site A = v3 look-alike data; site B = unseen website.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| Site A: screen-hash | 30% | 100% | 50% | 20% | 40% | 30% | 45% | 30% | 82% | 0.75 |
| Site A: click-effect | 30% | 60% | 60% | 60% | 10% | 0% | 37% | 23% | 76% | 0.50 |
| Site A: click-effect, ignore moving areas | 30% | 80% | 70% | 30% | 30% | 90% | 55% | 50% | 46% | 2.33 |
| Site B: screen-hash | 60% | 100% | 60% | 60% | 50% | 90% | 70% | 67% | 77% | 0.75 |
| Site B: click-effect, zero-shot | 80% | 90% | 90% | 70% | 40% | 100% | 78% | 70% | 56% | 2.42 |
| Site B: click-effect, warm-up on B | 70% | 90% | 30% | 40% | 40% | 60% | 55% | 47% | 66% | 0.75 |
| Site B: click-effect, ignore moving areas | 60% | 90% | 20% | 30% | 40% | 80% | 53% | 50% | 39% | 3.67 |
| Site B: click-effect (zero-shot) + screen-hash | 100% | 100% | 100% | 90% | 70% | 100% | 93% | 87% | 56% | 2.92 |

* **What this means:** no improvement. At a false-alarm rate comparable to screen-hash (0.75 per 100 steps), the click-effect rule
  is worse on both sites (site B warm-up: 47% vs 67% on hard cases). Higher numbers only come with 3–5× more false alarms
  (about one false alarm per normal session), which would not be acceptable in a product. The "ignore moving areas" variant does
  catch busy-but-stuck screens (90% on site A, which screen-hash misses) but raises far too many false alarms; a smarter version
  of that idea is the most promising lead here. UNVERIFIED whether it can be made precise.
* The best detector on an unseen website is still plain **screen-hash** (67% of hard cases, 0.75 false alarms per 100 steps).
* Reviewer: re-ran both variants into a separate folder: result files identical. `pytest` 10 passed.
* **Next: backlog item "many websites for training" (pretrained encoder stays blocked until the owner allows the download host).**

## 2026-12-08 14:10 UTC: backlog item "many websites for training", first slice [continuous run 6]

* Three more practice websites, each with a different *layout*, not only colours (`agentsim/site/style_c.css`, `style_d.css`,
  `style_e.css`; `?theme=c|d|e`; recorder `--theme c|d|e`):
  * C "Pinewood Goods": sidebar on the left, banner down the right edge, full-width square buttons, two-column products,
    popup at the bottom, progress-bar spinner.
  * D "Bright Bazaar": banner on top, header at the bottom, centred rounded cards, labels left of fields, round product
    tiles, step dots.
  * E "Graphite Supply": dense grey business look, narrow right-aligned column, tiny text, buttons floated right, list products.
  Same pages and element ids as A and B, so the scripted agent works on all. Visual check done; tasks complete on all three.
* Commands: `node agentsim/record.js --out runs/agent_raw_<t> --clean 60 --trap 0 --steps 40 --workers 4 --seed <20+ord(t)> --style varied --look 1 --theme <t>`
  for t in c, d, e (seeds 119, 120, 121), then `to_npz.py`. 60 clean sessions each.
* `cross_site.py` now takes `--extra NPZ:RAW` (repeatable) to add other websites' clean sessions to training. Training =
  site A (90) + C, D, E (180) = 270 sessions; test = unseen site B (as in run 4). Command:
  `PYTHONPATH=.:agentsim python agentsim/cross_site.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site-multi 3000 1500 --extra runs/agent_npz_c:runs/agent_raw_c --extra runs/agent_npz_d:runs/agent_raw_d --extra runs/agent_npz_e:runs/agent_raw_e` (24 min).

| Tested on unseen site B (hard 3 / all / false alarms per 100 steps) | trained on 1 site (run 4) | trained on 4 sites |
|---|---|---|
| Screen-hash (no training) | 67% / 70% / 0.75 | same |
| World model + actions, warm-up on B | 7% / 25% / 0.08 | 23% / 33% / 0.25 |
| World model, screen only, warm-up on B | 10% / 25% / 0.08 | 13% / 23% / 0.25 |
| World model, zero-shot | 93% / 92% / 6.33 (alarm always on) | same |
| Novelty, warm-up on B | 0% | 0% |
| Next-screen prediction error on B (vs "nothing changes") | 0.54 vs 0.41 | 0.39 vs 0.31 |

* **What this means:** four websites instead of one helps only a little. On the unseen website the world model still
  predicts worse than "nothing changes", and after a warm-up it catches 23% of the hard cases vs 67% for screen-hash.
  Zero-shot it still alarms constantly. Four hand-made sites with identical page structure are not enough variety for a
  from-scratch model; together with run 4, this strongly suggests the encoder itself must be pretrained on many real screens.
* Oddity, UNVERIFIED: on site A the prediction error became tiny (0.0018 vs 0.0024 for "nothing changes"; before 0.077 vs
  0.104). The latent space probably shrank in scale when trained on more sites; the ratio, not the raw number, is what matters.
* A row label in the first run was wrong ("memory of site A" although the memory includes all four training sites); fixed in
  the script before the reviewer re-run, numbers unaffected.
* Reviewer: re-ran the full multi-site script from scratch (training included): every number identical (only the fixed row
  label differs). `pytest` 10 passed; `check_site.js` all checks passed. Report files now come from the re-run.
* **Next: backlog item 2 (screen-hash that ignores clocks and animations); item 1 stays blocked until the owner allows
  huggingface.co.**

## 2026-12-08 15:00 UTC: backlog item "screen-hash that ignores always-moving areas" [continuous run 7]

* `agentsim/masked_hash.py` (no training): 8×8 grid of screen patches; a patch "changed" if its mean colour change > 8/255. Ignore
  patches that move on their own, found either from a **warm-up** on normal sessions of the same site (patch changed in ≥ 30% of
  steps) or **online** (patch changed in ≥ 2 of the previous 3 steps). Alarm when ≥ 3 steps in a row have at most 1 changed
  remaining patch. Settings fixed before looking at test results; a parameter grid is reported for orientation only.
* One targeted fix after the first result: with every warm-up step counted, page changes caused by the agent's own clicks made
  60 of 64 patches look "always moving" on site A, so almost every step looked "unchanged". Variant `wait` builds the warm-up
  mask only from steps where the agent waited (24 patches on A, 14 on B).
* Commands: `PYTHONPATH=.:agentsim python agentsim/masked_hash.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-masked-hash all`
  and `... reports/agent-masked-hash-wait wait`. Site A = v3 look-alike data, site B = unseen website (warm-up = B sessions 0–29).

| Detector (hard 3 / all / false alarms per 100 steps) | Site A | Site B (unseen) |
|---|---|---|
| Plain screen-hash | 30% / 45% / 0.75 | 67% / 70% / 0.75 |
| Ignore moving areas, warm-up (all steps) | 100% / 100% / 7.83 | 97% / 98% / 8.50 |
| Ignore moving areas, warm-up (wait steps) | 60% / 70% / 1.83 | 30% / 40% / 0.17 |
| Ignore moving areas, online | 67% / 73% / 3.92 | 80% / 77% / 5.25 |
| Wait-step mask from site A, used on B (zero-shot) | n/a | 23% / 33% / 0.08 |

* **What this means:** no reliable improvement. Every variant either raises many more false alarms (2–11× plain screen-hash) or,
  on the unseen site, catches fewer stuck cases. The grid shows the results swing widely with small setting changes (site B,
  wait mask: 10% to 90% of hard cases), so any single good-looking setting would be luck, not a method. The only settings at or
  below plain screen-hash's false-alarm rate that also catch more on site A get 40–43% vs 30% (grid, chosen on test: optimistic).
* Plain screen-hash (N=3) stays the best robust no-training detector across both sites.
* Reviewer: re-ran both variants into a separate folder: tables identical. (The first `all` report had been written before the
  mode was added to its title line; regenerated, now byte-identical.) `pytest` 10 passed.
* **Next: backlog item 2 (write the plain-English results summary). Item 1 (pretrained encoder) is
  still blocked: it needs the owner to allow huggingface.co or run the Colab notebook.**

## 2026-12-08 17:05 UTC: plan step 6 / backlog item "results summary" done [continuous run 8]

* Wrote `docs/AGENT_STUCK_RESULTS.md`: plain-English summary of steps 1–4 and continuous runs 1–7. It has a stage-by-stage table
  (best simple trick vs world model), what works, what doesn't, limits, and the recommended decision: don't build on the current
  small model; the deciding test is a pretrained encoder (blocked here, needs the owner); stop this product direction if that
  also fails on an unseen website.
* No new experiments; no new numbers. Reviewer: every figure in the summary was checked against the saved report files
  (`reports/agent-baselines*`, `agent-world-model*`, `agent-novelty-v2/v3`, `agent-cross-site*`) by reading them with a short
  script; all match. `pytest` 10 passed.
* **Next: backlog item 3 ("did the page react?" rule, precise version) or 4 (bigger test set). Item 1 still blocked on the owner.**

## 2026-12-08 19:10 UTC: backlog item "did the page react?", per-button version [continuous run 9]

* Re-checked: huggingface.co is still blocked (proxy 403), so the pretrained-encoder item stays blocked.
* `agentsim/effect_rule2.py` (no training): from 30 normal sessions on the same site (warm-up), learn each button's typical reaction
  (median share of screen patches that change after clicking it). A click counts as ineffective if it changes less than half of that
  button's usual amount; alarm when ≥ 2 of the last 5 actions were ineffective clicks. Effect counted as "all" changed patches, or
  "new" changes only (ignores patches that were already moving). Settings fixed before looking at test results.
* Command: `PYTHONPATH=.:agentsim python agentsim/effect_rule2.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-effect-rule2` (1 min).

| Detector (hard 3 / all / false alarms per 100 steps) | Site A | Site B (unseen; warm-up on B) |
|---|---|---|
| Plain screen-hash | 30% / 45% / 0.75 | 67% / 70% / 0.75 |
| Per-button click effect ("all") | 40% / 57% / 0.67 | 57% / 63% / 0.50 |
| Per-button ("all") + screen-hash | 63% / 73% / 1.33 | **80% / 85% / 1.08** |
| Per-button click effect ("new") | 63% / 73% / 3.17 | 80% / 78% / 1.92 |
| Per-button ("new") + screen-hash | 80% / 87% / 3.83 | 90% / 93% / 2.42 |

* **What this means:** the first no-training idea that adds something on both sites. Alone, the per-button check is about as good as
  screen-hash (slightly better on A, slightly worse on B, with fewer false alarms). **Together with screen-hash it catches clearly
  more** (B: 80% vs 67% of hard cases; A: 63% vs 30%), but with ~1.4–1.8× the false alarms (B: about one false alarm per 2.3 normal
  sessions instead of one per 3.3). Whether that trade is worth it depends on how costly a false alarm is. The "new" variant
  catches more but raises 2.5–5× the false alarms.
* Caveats (UNVERIFIED): it needs a warm-up of normal sessions on each site and knows buttons by their id; on real websites,
  identifying "the same button" across sessions is harder. Small test sets (10 per trap). The grid (chosen on test, optimistic)
  finds no single-detector setting at ≤ 0.75 false alarms above 50% (A) / 63% (B) of hard cases.
* Reviewer: re-ran the script into a separate folder: identical report. `pytest` 10 passed.
* **Next: backlog item 3 (bigger test set: 30 trap sessions per type) to check whether the per-button + screen-hash gain holds with
  less noisy numbers.**

## 2026-12-08 21:35 UTC: backlog item "bigger test set" on unseen site B [continuous run 10]

* New site-B recording with 3× the test data: `node agentsim/record.js --out runs/agent_raw_b2 --clean 90 --trap 180 --steps 40 --workers 4 --seed 4 --style varied --look 1 --theme b`,
  then `to_npz.py runs/agent_raw_b2 runs/agent_npz_b2` (270 sessions: 90 clean, 30 per trap type; no label problems).
* `agentsim/big_test_b.py`: scores screen-hash and the per-button click-effect rule (run 9) with the settings fixed in run 9; per-button
  warm-up = the 30 normal sessions 0–29 of the *earlier* site-B recording, so no test data sets anything. Adds 95% intervals from 2,000
  bootstrap resamples of whole sessions (paired for the difference). Command:
  `PYTHONPATH=.:agentsim python agentsim/big_test_b.py runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 reports/agent-big-test-b`.

| Detector (site B, 30 per trap) | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| Screen-hash | 83% | 100% | 63% | 67% | 60% | 93% | 78% | 73% | 81% | 0.86 |
| Per-button click effect | 60% | 90% | 60% | 63% | 30% | 80% | 64% | 58% | 83% | 0.97 |
| **Per-button + screen-hash** | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | **86%** | 76% | 1.61 |

* 95% intervals: hard-case recall screen-hash 64–82%, per-button + screen-hash 78–93%; **gain +6 to +19 points**. False alarms
  0.58–1.14 vs 1.25–2.00 per 100 steps; **extra false alarms +0.50 to +1.06 per 100 steps**.
* **What this means:** run 9's result holds on fresh, larger data. Adding the per-button check to screen-hash reliably catches more
  stuck cases on the unseen website (+13 points), but nearly doubles false alarms (about one every 1.6 normal sessions instead of one every 2.9).
  It is a real trade-off, not a free win. Neither detector uses a world model.
* Disk: `runs/` had reached 2.7 GB (plan limit ~3 GB). Deleted the raw screenshot PNGs in `runs/agent_raw*/` (no script reads them after
  conversion; the converted `.npz` files and every `meta.json` are kept). `runs/` is now 480 MB. Re-ran the script afterwards: identical report.
* Reviewer: re-ran the script into a separate folder (identical, before and after the cleanup). `pytest` 10 passed.
* **Next: backlog item 5 (new trap types), the remaining test of whether these rules generalise. Item 1 (pretrained encoder) is still
  blocked on the owner.**

## 2026-12-08 23:15 UTC: backlog item "new trap types" (held-out traps) [continuous run 11]

* Three traps added after every detector setting was fixed (`agentsim/site/app.js`): `wrong_page` (main button opens an unrelated
  page), `form_clears` (main button silently empties the form), `progress_forever` (moving progress bar that never completes). Recorder
  option `--traps a,b,c`. `node agentsim/check_site.js` (now 30 checks): all passed; every new trap blocks all 3 tasks.
* Command: `node agentsim/record.js --out runs/agent_raw_b3 --clean 0 --trap 90 --steps 40 --workers 4 --seed 5 --style varied --look 1 --theme b --traps wrong_page,form_clears,progress_forever`
  (90 sessions on unseen site B, 30 per new trap, no label problems), then
  `PYTHONPATH=.:agentsim python agentsim/new_traps_b.py runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-new-traps-b`.
  Nothing re-tuned; false alarms from the same 90 normal site-B sessions as run 10.

| Detector (site B, held-out traps, 30 each) | wrong_page | form_clears | progress_forever | All 3 | Precision | False alarms /100 steps |
|---|---|---|---|---|---|---|
| Screen-hash | 73% | 70% | 50% | 64% | 75% | 0.86 |
| Per-button click effect | 33% | 47% | 50% | 43% | 73% | 0.97 |
| **Per-button + screen-hash** | 80% | 80% | 73% | **78%** | 69% | 1.61 |

* 95% intervals (2,000 session resamples): recall 54–74% vs 69–86%; **gain +7 to +20 points**; false alarms as in run 10.
* **What this means:** the per-button + screen-hash combination generalises to trap types it was never designed or tuned for, with
  about the same gain as on the original traps (+14 vs +13 points), and the same price (about twice the false alarms).
  Both detectors are simple rules; no world model involved.
* Reviewer: re-ran the scorer into a separate folder: identical report. `pytest` 10 passed. Raw PNGs of the new recording deleted
  after conversion (as in run 10); `runs/` 516 MB.
* Same run: updated `docs/AGENT_STUCK_RESULTS.md` with runs 9–11 (new section "a better simple rule", numbers copied from
  `reports/agent-big-test-b` and `reports/agent-new-traps-b`, checked against those files).
* **Next: backlog item 3 (fewer false alarms for per-button + screen-hash). Item 1 still blocked on the owner.**

## 2026-12-09 01:15 UTC: backlog item "fewer false alarms for per-button + screen-hash" [continuous run 12]

* `agentsim/fewer_alarms.py`: 68 candidate combinations of screen-hash and the per-button rule ("OR" with longer screen-hash runs and
  stricter per-button settings; "AND": a short screen-hash run must coincide with an ineffective click, or a long run alone). Selection
  rule fixed in advance and applied on **site A only**: highest hard-case recall with false alarms ≤ plain screen-hash on A (0.75 per
  100 steps). The chosen setting was then run once on unseen site B. Command:
  `PYTHONPATH=.:agentsim python agentsim/fewer_alarms.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-fewer-alarms` (2 min).
* Chosen on A: OR with screen-hash run ≥ 4 and per-button (ratio 0.5, ≥ 2 ineffective clicks in last 6). On A: 50% vs 30% of hard
  cases at 0.67 vs 0.75 false alarms (an improvement on A, as expected since it was selected there).

| Site B (unseen) | Hard 3 (30/trap) | Held-out traps | False alarms /100 steps |
|---|---|---|---|
| Screen-hash | 73% | 64% | 0.86 |
| Run-9 combination | 86% | 78% | 1.61 |
| Chosen on site A | 77% | 68% | 1.17 |

* **What this means:** the setting chosen on site A does not keep its promise on site B: more false alarms than plain screen-hash
  (1.17 vs 0.86) and only +4 points (+4 on held-out traps). It sits between the two existing options on the same trade-off line.
  For orientation only (uses B's test data): **no candidate on B beats screen-hash by more than 4 points of hard-case recall
  at the same false-alarm rate** (best: 77% vs 73% at 0.86). So the per-button rule's gain is mostly a trade (catch more, accept more
  false alarms), not a free improvement. The summary is updated to say so.
* Reviewer: re-ran the script into a separate folder: identical report. `pytest` 10 passed.
* **Next: look at what actually causes the false alarms (backlog), since that decides whether a cleverer rule can avoid them.**

## 2026-12-09 02:50 UTC: backlog item "what causes the false alarms?" [continuous run 13]

* `agentsim/false_alarms.py`: same settings and data as `big_test_b.py` (warm-up on site B sessions 0–29, 90 normal sessions of
  b2 = 3,600 steps). Lists every false alarm with the agent's actions, the page (from the logged URL), a rough cause label, and a
  contact sheet of 64x64 frames. Command:
  `PYTHONPATH=.:agentsim python agentsim/false_alarms.py runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 reports/agent-false-alarms`

| Detector | False alarms | Cause labels | Pages |
|---|---|---|---|
| Screen-hash | 31 | popup close 15, other 13, repeat click 3 | wizard 9, form 6, product 5, index 5, done 4, cart 2 |
| Per-button only (extras added by the combination) | 33 | other 13, typing 8, popup close 7, repeat click 5 | index 12, shop 6, form 5, done 3, checkout 3, wizard 2, cart 1, product 1 |

* Reading the full lists (in `false_alarms.md`): the screen-hash "popup close" alarms are Escape / `#overlay-close` presses when no
  popup is open (the robot's clean-session detours), and its "other" alarms are stretches of wait / scroll / select / typing that
  leave the 512x512 view unchanged (e.g. scrolling a short page, choosing from a dropdown). So screen-hash false alarms are mostly
  "the agent did something that should not change the screen". The per-button "other" alarms are almost all `#pay` → `#back` →
  next-task clicks or `#back` → `#task-shop` → `#item-*`: real navigations whose change is smaller than that button's typical change
  in the warm-up (UNVERIFIED reason: likely because pages look similar, e.g. index after done; not measured per page).
* The cause labels are a heuristic from the action log, not hand-checked one by one; counts are exact, labels approximate.
* Caveat: the Escape/Close-with-nothing-open behaviour is part of the scripted robot; a real agent may do it less or more.
* Reviewer: re-ran the script into a separate folder: `false_alarms.md` and `.json` identical (cmp). `pytest` 10 passed.
* **Next: backlog item 3, rules that ignore actions which should not change the screen (settings on site A only).**

## 2026-12-09 04:50 UTC: backlog item "rules that know which actions should not change the screen" [continuous run 14]

* `agentsim/action_aware.py`: 57 candidates = screen-hash (plain, or "action-aware": steps whose action is in a quiet set are
  skipped ("neutral") or end the run ("break"); quiet sets Q1 Escape/Close, Q2 + wait/scroll/select, Q3 + typing; run length
  n 2/3/4) combined with no / global / per-page per-button rule (ratio 0.5, k 2, W 5). Selection rule fixed in advance, site A
  only: highest hard-case recall with false alarms <= plain screen-hash on A (0.75). Uses only the action kind/target, not the
  recorder's `ok`/`progressed` fields. Command:
  `PYTHONPATH=.:agentsim python agentsim/action_aware.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-action-aware` (75 s).
* Chosen on A: action-aware Q2 neutral n=2 + global per-button (A: 53% vs 30% of hard cases at 0.67 vs 0.75 false alarms).

| Site B (unseen) | Hard 3 (30/trap) | Held-out traps | False alarms /100 steps |
|---|---|---|---|
| Screen-hash | 73% | 64% | 0.86 |
| Run-9 combination | 86% | 78% | 1.61 |
| Chosen on site A (action-aware) | 70% | 56% | 1.22 |

* 95% bootstrap, chosen minus screen-hash on B: hard-case recall -14 to +8 points; false alarms +0.03 to +0.72 per 100 steps.
  So on the unseen site it catches no more and raises more false alarms: a failure.
* For orientation only (B's test data): ignoring quiet actions does remove false alarms, but removes catches at the same pace,
  e.g. Q1 neutral n=3: 63% at 0.61; Q2 neutral n=2: 50% at 0.36 (plain: 73% at 0.86). Per-page button statistics change
  almost nothing (86% at 1.56 vs 1.61). Likely reason (UNVERIFIED): the stuck robot uses the same "quiet" actions (Escape, Close,
  wait, scroll) while stuck, so ignoring them hides real stuck time as much as harmless time.
* Conclusion: three runs in a row (12, 13, 14) say the false alarms of these simple rules cannot be removed without losing catches.
  Not pursuing further variants of this (loop rule: no repeated failures).
* Reviewer: re-ran into a separate folder: `.md` and `.json` identical (cmp). `pytest` 10 passed.
* **Next: robustness of the rules to window size and zoom (backlog).**

## 2026-12-09 06:50 UTC: backlog item "robustness of the rules (window size, zoom)" [continuous run 15]

* Recorder: new flags `--width/--height` (window size) and `--zoom` (CSS zoom on every page, like browser zoom); `meta.json` records
  them. `to_npz.py`: screenshots that are not 512x512 are area-resized (PIL BOX) to 64x64 / 256x256 (the 512x512 path is unchanged).
  Checked one zoomed frame by eye: the page is visibly enlarged.
* Recordings (site B, same robot settings as b2, 120 normal + 120 trap sessions = 20 per trap each):
  `node agentsim/record.js --out runs/agent_raw_bw --clean 120 --trap 120 --steps 40 --workers 4 --seed 5 --style varied --look 1 --theme b --width 800 --height 600`
  and `... --out runs/agent_raw_bz ... --seed 6 ... --zoom 1.25`, each followed by `to_npz.py`. No trap session without a stuck label.
  (The first zoom attempt failed because my shell command ran it outside the repo folder; re-run, not a code problem.)
* `agentsim/robustness.py` (fixed settings, nothing tuned; per-button warm-up = first 30 normal sessions of the same condition, or the
  old 512x512 warm-up). Command:
  `PYTHONPATH=.:agentsim python agentsim/robustness.py runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_bw runs/agent_raw_bw runs/agent_npz_bz runs/agent_raw_bz reports/agent-robustness`

| Condition | Screen-hash: hard 3 / false alarms | Per-button + screen-hash (own warm-up): hard 3 / false alarms |
|---|---|---|
| 512x512 (b2, reference) | 73% / 0.86 | 86% / 1.61 |
| 800x600 window | 80% / 1.69 | 92% / 2.75 |
| 125% zoom | 38% / 0.39 | 77% / 1.25 |

* With the old 512x512 warm-up: 800x600 98% at 4.42 false alarms; zoom 73% at 1.53. So a per-button warm-up from another window size
  costs extra false alarms; warming up again on the new size is better.
* **What this means:** the fixed thresholds are not robust. A larger window doubles screen-hash's false alarms; 125% zoom halves its
  catches (busy_but_stuck 25% vs 93%, dead_button 30% vs 83%). Per-button + screen-hash degrades less (77% at zoom). Bootstrap 95%
  intervals in the report: zoom screen-hash hard recall 26–51% vs 64–82% at 512x512, so the drop is not noise. Caveats: new seeds,
  20 sessions per trap; reason for the zoom drop not checked (UNVERIFIED guess: the enlarged clock / moving parts flip more hash
  bits while stuck, so runs of "unchanged" screens are broken).
* For a product, this means each simple rule needs re-tuning or a warm-up per screen setup, which a model that understands the
  screen should not need; a useful target for the pretrained-encoder test once unblocked.
* Reviewer: re-ran into a separate folder: `.md` and `.json` identical (cmp). `pytest` 10 passed. Raw PNGs of bw/bz deleted after
  conversion (meta.json kept); `runs/` 685 MB.
* **Next: why zoom breaks screen-hash (backlog).**

## 2026-12-09 08:50 UTC: backlog item "why does 125% zoom halve screen-hash's catches?" [continuous run 16]

* `agentsim/zoom_why.py` (diagnosis only): for every step inside a labelled stuck stretch of the site-B trap sessions, whether
  screen-hash counts it "unchanged" (<= 2 of 256 bits), by trap and by the agent's action, and a map of which hash cells flip.
  Command: `PYTHONPATH=.:agentsim python agentsim/zoom_why.py reports/agent-zoom-why b2 bw bz`.

| Stuck steps counted "unchanged" | All | Scroll steps | Wait steps | Click steps | busy_but_stuck |
|---|---|---|---|---|---|
| 512x512 (b2) | 55% | 68% | 80% | 50% | 58% |
| 800x600 (bw) | 63% | 91% | 93% | 55% | 96% |
| 125% zoom (bz) | 37% | 33% | 63% | 35% | 21% |

* Flip maps (`zoom_why.png`): at 512x512 and 800x600 the lower part of the hash grid almost never changes (page content ends
  above it), while at 125% zoom the content fills the whole window and flips are spread over rows 0–11, plus the bottom rows
  (0.15 while stuck vs 0.06 in normal steps; what sits there was not checked: UNVERIFIED).
* **Reading:** site B's pages fit inside a 512x512 or 800x600 window, so the stuck robot's scrolling (about 18–20% of its stuck
  steps) usually changes nothing and looks frozen. At 125% zoom the pages are taller than the window, so the same scrolling moves
  the screen and breaks screen-hash's "unchanged" runs. The bigger 800x600 window is the opposite case: even more empty space,
  even more no-op scrolls and waits, so stuck looks more frozen (and normal waiting does too, hence the doubled false alarms).
* **Consequence:** the earlier 512x512 tests flattered screen-hash, because short pages made a busy stuck agent look still. Real
  websites are usually taller than the window. Future recordings should include pages taller than the window (added to the
  backlog). This also argues for detectors that judge *what* changed, not *whether* pixels changed.
* Reviewer: re-ran into a separate folder: `.md` and `.json` identical (cmp). Looked at the flip-map picture. `pytest` 10 passed.
* **Next: less scripted agent, recorded with taller pages (backlog).**

## 2026-12-09 10:50 UTC: backlog item "less scripted agent" [continuous run 17]

* Recorder: `--style reader`. The agent has a goal (contact form, buy an item, account setup), reads the visible page (link and
  button texts, empty fields, whether a popup is open) and picks the next action by keyword rules: click the link matching its goal,
  fill empty fields (value guessed from the field name), then click the button whose text says next/send/add to/checkout/place
  order/create/back to; close an open popup; 8% pauses (wait/scroll). If its last click changed nothing visible (same URL and same
  visible controls), it retries (40%), waits (15%), scrolls (15%), clicks another button (15%) or presses Escape. The same rules run
  on broken and working pages: no separate stuck script. Give-up and trap switching as before. `check_site.js` passes.
* Recordings (site B, 120 normal + 120 trap sessions each, ~29 min each, run in parallel):
  `node agentsim/record.js --out runs/agent_raw_br --clean 120 --trap 120 --steps 40 --workers 4 --seed 7 --style reader --look 1 --theme b`
  and `... --out runs/agent_raw_brz ... --seed 8 ... --zoom 1.25`, then `to_npz.py`. **6 and 7 trap sessions have no stuck label**
  (not checked why; backlog). Raw PNGs deleted after conversion; `runs/` 871 MB.
* `agentsim/reader_test.py`, fixed settings, nothing tuned (per-button warm-up = first 30 normal sessions of the same recording):
  `PYTHONPATH=.:agentsim python agentsim/reader_test.py reports/agent-reader "scripted 512x512=runs/agent_npz_b2:runs/agent_raw_b2:runs/agent_npz_b:runs/agent_raw_b" "scripted zoom 125%=runs/agent_npz_bz:runs/agent_raw_bz" "reader 512x512=runs/agent_npz_br:runs/agent_raw_br" "reader zoom 125%=runs/agent_npz_brz:runs/agent_raw_brz"`

| Hard 3 / false alarms per 100 steps | Screen-hash | Per-button + screen-hash | Action repetition |
|---|---|---|---|
| Scripted robot, 512x512 | 73% / 0.86 | 86% / 1.61 | 11% / 0.00 |
| Scripted robot, 125% zoom | 38% / 0.39 | 77% / 1.25 | 17% / 0.17 |
| Reader agent, 512x512 | 63% / 0.19 | 82% / 0.56 | 80% / 0.00 |
| Reader agent, 125% zoom | 34% / 0.11 | 78% / 1.06 | 82% / 0.03 |

* **What this means:** which simple rule looks best depends on the agent's habits. With the scripted robot (whose stuck behaviour
  was deliberately varied), action repetition was useless; with the reader, which retries the same button after a dead click,
  it is the best rule (80–82% of hard cases, almost no false alarms). Per-button + screen-hash is the only rule that is good in all
  four conditions (77–86%). bounce_back is the weak spot for the reader (14% screen-hash, 38–50% per-button), because the page
  visibly reloads. Caveat: the reader's 40% retry rate is my choice, not measured from real LLM agents (UNVERIFIED how real agents
  retry); 20 sessions per trap.
* Reviewer: re-ran into a separate folder: `.md` and `.json` identical (cmp). `pytest` 10 passed.
* **Next: vary the reader's retry habit to see which rule is stable (backlog).**

## 2026-12-09 12:50 UTC: backlog item "how much do results depend on the agent's habits?" [continuous run 18]

* Recorder: `--retry` (reader only; share of retries after a click that changed nothing; the rest is split evenly over wait,
  scroll, another button, Escape; default 0.4 as in run 17). Recordings at 125% zoom, site B, 120 + 120 sessions each:
  `node agentsim/record.js --out runs/agent_raw_brz10 --clean 120 --trap 120 --steps 40 --workers 4 --seed 110 --style reader --retry 0.10 --look 1 --theme b --zoom 1.25`
  and the same with `brz25`, `--seed 125`, `--retry 0.25`; then `to_npz.py`; PNGs deleted. (Recorded before the labelling fix
  below, like `brz`, so the three are comparable.) Score:
  `PYTHONPATH=.:agentsim python agentsim/reader_test.py reports/agent-reader-retry "reader retry 10%=runs/agent_npz_brz10:runs/agent_raw_brz10" "reader retry 25%=runs/agent_npz_brz25:runs/agent_raw_brz25" "reader retry 40%=runs/agent_npz_brz:runs/agent_raw_brz"`

| Reader at 125% zoom: hard 3 / false alarms per 100 steps | Screen-hash | Per-button + screen-hash | Action repetition |
|---|---|---|---|
| Retries 10% | 41% / 0.00 | 70% / 0.94 | 55% / 0.00 |
| Retries 25% | 44% / 0.03 | 69% / 0.42 | 61% / 0.03 |
| Retries 40% (run 17) | 34% / 0.11 | 78% / 1.06 | 82% / 0.03 |

* **What this means:** action repetition depends strongly on how often the agent retries (82% → 55%); per-button + screen-hash is
  the most stable (69–78%) but always has the most false alarms. No single rule is best everywhere; a combination of
  repetition (almost no false alarms) with per-button + screen-hash is the obvious next test (backlog). 20 sessions per trap; the
  95% intervals in the report overlap for neighbouring retry rates.
* Missing stuck labels (run 17 backlog item): all 13 unlabelled reader trap sessions in br/brz are bounce_back in the wizard. The
  wizard reloads to step 1 after "Create account", the visible controls change, and my progress check counted that as progress,
  although the agent loops forever. So these stuck stretches were missing from the test (they count as trap sessions without
  labels). Fix behind a flag, `--label-reload 1` (a click that only reloads the same page is not progress), so earlier commands
  still reproduce. Test: `--traps bounce_back --clean 0 --trap 12 --seed 21 --label-reload 1`: 12 of 12 labelled.
  The bounce_back numbers above (8–38%) are therefore on incomplete labels (UNVERIFIED in which direction they move).
* Reviewer: re-ran the scorer into a separate folder: identical (cmp). `pytest` 10 passed. `runs/` 1.1 GB.
* **Next: re-record the reader with the labelling fix (backlog), then the three-rule combination.**

## 2026-12-09 14:50 UTC: backlog items "re-record reader with fixed labels" + "combine all three rules" [continuous run 19]

* Recording with the labelling fix: `node agentsim/record.js --out runs/agent_raw_brzf --clean 120 --trap 120 --steps 40 --workers 6 --seed 30 --style reader --retry 0.25 --label-reload 1 --look 1 --theme b --zoom 1.25`,
  then `to_npz.py`; PNGs deleted. 0 trap sessions without a stuck label (was 3–7 per reader recording).
* `PYTHONPATH=.:agentsim python agentsim/reader_test.py reports/agent-reader-fixed "reader zoom r25 fixed labels=runs/agent_npz_brzf:runs/agent_raw_brzf"`:
  hard 3 screen-hash 42% / 0.06, per-button + screen-hash 57% / 0.50, action repetition 60% / 0.00. **bounce_back with correct
  labels: 0%, 10%, 30%** (it was 8–38% on the incomplete labels), so bounce_back is the trap the simple rules handle worst.
* `agentsim/combo3.py`: OR of all three rules, fixed settings (screen-hash h 2 N 3; per-button 0.5/2/5; repetition k 3 W 4, and a
  stricter k 4 W 5). Trap sessions without labels are left out (they add no labels anyway). Command (7 recordings):
  `PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-combo3 "scripted 512x512=runs/agent_npz_b2:runs/agent_raw_b2:runs/agent_npz_b:runs/agent_raw_b" "scripted zoom=runs/agent_npz_bz:runs/agent_raw_bz" "reader 512x512 r40=runs/agent_npz_br:runs/agent_raw_br" "reader zoom r40=runs/agent_npz_brz:runs/agent_raw_brz" "reader zoom r25=runs/agent_npz_brz25:runs/agent_raw_brz25" "reader zoom r10=runs/agent_npz_brz10:runs/agent_raw_brz10" "reader zoom r25 fixed labels=runs/agent_npz_brzf:runs/agent_raw_brzf"`

| Hard 3 / false alarms per 100 steps | Per-button + screen-hash | All three (k 3, W 4) | 95% CI of the gain (points) |
|---|---|---|---|
| Scripted 512x512 | 86% / 1.61 | 86% / 1.61 | 0 to 0 |
| Scripted zoom | 77% / 1.25 | 80% / 1.28 | 0 to 9 |
| Reader 512x512, retry 40% | 82% / 0.56 | 88% / 0.56 | 0 to 13 |
| Reader zoom, retry 40% | 78% / 1.06 | 91% / 1.08 | 2 to 18 |
| Reader zoom, retry 25% | 69% / 0.42 | 80% / 0.44 | 2 to 18 |
| Reader zoom, retry 10% | 70% / 0.94 | 75% / 0.94 | 0 to 12 |
| Reader zoom, retry 25%, fixed labels | 57% / 0.50 | 70% / 0.50 | 5 to 22 |

* **What this means:** adding the repetition rule never hurts and helps for every reader agent, at almost no extra false alarms
  (≤ 0.03 per 100 steps). This is the first change in these runs that is close to free. The stricter repetition (k 4, W 5) gains
  less. Caveat: settings were not tuned, but repetition k 3 W 4 was the default chosen on the scripted robot long ago, not
  checked against other agents; 20 sessions per trap.
* Same run: `docs/AGENT_STUCK_RESULTS.md` got a section on runs 13–19 (numbers copied from the reports listed there).
* Reviewer: re-ran `combo3.py` into a separate folder: identical (cmp). `pytest` 10 passed.
* **Next: a rule for bounce_back (screen returns to an earlier state); then make reader recordings with fixed labels standard.**

## 2026-12-09 16:50 UTC: backlog item "bounce back detection" [continuous run 20]

* `agentsim/bounce_rule.py`: a click "returns" if the screen after it is within h hash bits of a screen 2..J steps earlier
  (optionally only if the screen also changed from the step before); alarm when >= k returns in the last W steps. 48 candidates.
  Selection rule fixed in advance, **scripted site A only**: highest bounce_back recall with false alarms <= 0.25 per 100 steps on A.
  Chosen: h 2, J 4, k 2, W 10, no change required (on A: bounce_back 30%, 0.25 false alarms). Then OR'd with the three-rule
  detector (combo3) and run once on site B. Command:
  `PYTHONPATH=.:agentsim python agentsim/bounce_rule.py runs/agent_npz_v3 runs/agent_raw_v3 reports/agent-bounce-rule "scripted 512x512=runs/agent_npz_b2:runs/agent_raw_b2:runs/agent_npz_b:runs/agent_raw_b" "scripted zoom=runs/agent_npz_bz:runs/agent_raw_bz" "reader zoom r25 fixed labels=runs/agent_npz_brzf:runs/agent_raw_brzf"` (90 s)

| Site B | bounce_back: three / + bounce | Hard 3: three / + bounce | False alarms: three / + bounce | 95% CI gain hard (points) |
|---|---|---|---|---|
| Scripted 512x512 | 70% / 77% | 86% / 89% | 1.61 / 2.86 | 0 to 8 |
| Scripted zoom | 80% / 80% | 80% / 82% | 1.28 / 1.36 | 0 to 6 |
| Reader zoom, fixed labels | 40% / 70% | 70% / 82% | 0.50 / 0.92 | 4 to 21 |

* **What this means:** on the reader agent with correct labels, the new rule lifts bounce_back from 40% to 70% and hard cases
  from 70% to 82% (CI 4–21 points), but almost doubles false alarms (0.50 → 0.92). On the scripted 512x512 set it adds 1.25 false
  alarms per 100 steps for +3 points. It is not specific to bounce_back: alone it also catches dead buttons and busy_but_stuck
  (it is really a "going round in circles" detector). So again a trade-off, not a free gain; whether to include it depends on how
  many false alarms a product can afford. Small samples (20–30 sessions per trap; 10 bounce_back sessions on A for selection).
* Reviewer: re-ran into a separate folder: identical (cmp). `pytest` 10 passed.
* **Next: a standard test set of reader recordings with correct labels (512x512 and zoom, two retry rates).**

## 2026-12-09 18:50 UTC: backlog item "standard reader test set with correct labels" [continuous run 21]

* Recordings (site B, reader agent, `--label-reload 1`, 120 + 120 sessions each, run in parallel, ~30 min):
  `node agentsim/record.js --out runs/agent_raw_brf --clean 120 --trap 120 --steps 40 --workers 4 --seed 31 --style reader --retry 0.4 --label-reload 1 --look 1 --theme b`
  and `--out runs/agent_raw_brz40f --seed 32 ... --zoom 1.25` (same otherwise), then `to_npz.py`; PNGs deleted. 0 trap sessions
  without labels in both. Together with `brzf` (run 19) this is the standard reader test set. (My background command wrote one log
  to the wrong path and reported exit 1; both recordings had finished correctly, checked by the converter's counts.)
* Scores (fixed settings; bounce rule as chosen on scripted site A in run 20):
  `PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-standard-combo3 "reader 512x512 r40=runs/agent_npz_brf:runs/agent_raw_brf" "reader zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "reader zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf"`
  and `PYTHONPATH=.:agentsim python agentsim/bounce_rule.py runs/agent_npz_v3 runs/agent_raw_v3 reports/agent-standard-bounce` with the same three sets.

| Hard 3 / false alarms per 100 steps | Per-button + screen-hash | All three | All three + bounce rule |
|---|---|---|---|
| Reader 512x512, retry 40% (brf) | 78% / 0.78 | 83% / 0.81 | 95% / 2.83 |
| Reader zoom, retry 40% (brz40f) | 62% / 0.50 | 77% / 0.50 | 90% / 0.94 |
| Reader zoom, retry 25% (brzf) | 57% / 0.50 | 70% / 0.50 | 82% / 0.92 |

* 95% CI of the gains: all three vs per-button + screen-hash: 0 to 11, 6 to 25, 5 to 22 points, with false-alarm differences
  0.00 to 0.08. Adding the bounce rule: +5 to +23 points, but +0.25 to +2.39 false alarms per 100 steps (at 512x512 it triples them).
* **What this means:** on fresh recordings with correct labels, the run-19 result holds. Adding the repetition rule is a free gain.
  The bounce rule is a real trade-off, and at 512x512 an expensive one. bounce_back recall with all three is 40–55%; with the
  bounce rule it is 70–90%.
* Reviewer: re-ran both scripts into a separate folder: identical JSON (cmp). `pytest` 10 passed. `runs/` 1.3 GB.
* **Next: same tests with the reader on other sites (C, E).**

## 2026-12-09 20:50 UTC: backlog item "same tests on other sites (C, E)" [continuous run 22]

* Recordings (reader agent, retry 0.4, `--label-reload 1`, 125% zoom, 120 + 120 sessions each, in parallel, ~30 min), via a
  small shell function: `node agentsim/record.js --out runs/agent_raw_crzf --clean 120 --trap 120 --steps 40 --workers 4 --seed 33 --style reader --retry 0.4 --label-reload 1 --look 1 --theme c --zoom 1.25`
  and the same with `erzf`, `--seed 34`, `--theme e`; then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* Scores: `PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-sites-ce-combo3 "reader site C zoom r40=runs/agent_npz_crzf:runs/agent_raw_crzf" "reader site E zoom r40=runs/agent_npz_erzf:runs/agent_raw_erzf"`
  and `PYTHONPATH=.:agentsim python agentsim/bounce_rule.py runs/agent_npz_v3 runs/agent_raw_v3 reports/agent-sites-ce-bounce` with the same two sets.

| Hard 3 / false alarms per 100 steps | Per-button + screen-hash | All three | All three + bounce rule | bounce_back: three / + bounce |
|---|---|---|---|---|
| Site C (reader, zoom) | 70% / 0.06 | 77% / 0.06 | 83% / 1.67 | 40% / 50% |
| Site E (reader, zoom) | 75% / 1.08 | 78% / 1.08 | 85% / 1.28 | 35% / 55% |
| Site B, same settings (brz40f, run 21) | 62% / 0.50 | 77% / 0.50 | 90% / 0.94 | 55% / 85% |

* 95% CI of the three-rule gain: C 2 to 14, E 0 to 8 points, false-alarm difference 0.00 on both.
* **What this means:** the three-rule combination reaches the same level on the two other sites (77–78% of hard cases) and adding
  repetition is again free, though the gain is smaller (+3 to +7). The bounce rule helps bounce_back much less on C and E
  (+10 to +20 points vs +30 on B) and on site C it multiplies false alarms by ~28 (0.06 → 1.67). So the bounce rule's
  value is site-dependent and it should not be part of a default detector. False alarms of the two-rule detector vary a lot by
  site (0.06 to 1.08); reason not checked (backlog). C and E share pages and buttons with B, only the look differs.
* Reviewer: re-ran both scripts into a separate folder: identical JSON (cmp). `pytest` 10 passed. `runs/` 1.5 GB.
* **Next: package the three-rule detector as one small module with tests.**

## 2026-12-09 22:50 UTC: backlog item "package the best simple detector" [continuous run 23]

* `agentsim/stuck_detector.py`: `StuckDetector` with `warm_up(sessions)`, `reset()`, `update(screenshot, action) -> {alarm,
  reasons, effect}`; the three rules with the fixed settings (screen-hash 2 bits / 3 steps; per-button ratio 0.5, 2 of last 5;
  repetition 3 of last 4 or A,B,A,B). Screenshots of any size are area-resized to 64x64. No dependency beyond numpy (PIL only
  for resizing).
* `tests/test_stuck_detector.py`: 6 unit tests on synthetic screens (changing screen: no alarm; frozen screen: alarm at the 3rd
  unchanged step; repeated click; repeated typing not flagged; per-button rule needs a warm-up and flags weak clicks; resizing).
* `agentsim/check_stuck_detector.py`: feeds every test session step by step and compares with the offline three-rule detector.
  Command: `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-stuck-detector "reader zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "reader 512x512 r40=runs/agent_npz_brf:runs/agent_raw_brf"`

| | Hard 3 | All | False alarms /100 steps | Median delay |
|---|---|---|---|---|
| brzf offline / online | 70% / 70% | 80% / 80% | 0.50 / 0.50 | 1 / 2 |
| brf offline / online | 83% / 83% | 92% / 92% | 0.81 / 0.81 | 1 / 2 |

* Checks: warm-up button statistics identical to `effect_rule2.button_stats`; 0 online alarm steps that the offline version does
  not flag; 109 / 151 offline steps are flagged only retroactively (the start of a screen-hash run or of an oscillation), which an
  online detector cannot do, hence the one-step-later median delay. Speed: ~0.5 ms per step (CPU, 64x64 input; timing not in the
  JSON since it varies).
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 16 passed (10 old + 6 new).
* **Next: why false alarms differ between sites (C 0.06 vs E 1.08).**

## 2026-12-10 00:50 UTC: backlog item "why do false alarms differ between sites?" [continuous run 24]

* `agentsim/sites_fa.py`: for each reader recording (warm-up = first 30 normal sessions, test = other 90), false alarms per rule on
  its own (screen-hash; per-button and not screen-hash; repetition and neither of the others) with cause labels and pages
  (`false_alarms.py`); how lively the site is; per-button typical effects; share of normal clicks that the per-button rule sees as
  weak. Command:
  `PYTHONPATH=.:agentsim python agentsim/sites_fa.py reports/agent-sites-fa "site B=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "site C=runs/agent_npz_crzf:runs/agent_raw_crzf" "site E=runs/agent_npz_erzf:runs/agent_raw_erzf"`

| Reader, 125% zoom, 90 normal sessions | B | C | E |
|---|---|---|---|
| Screen-hash false alarms | 1 | 2 | 5 |
| Per-button-only false alarms | 17 | 0 | 34 |
| Repetition-only false alarms | 0 | 0 | 0 |
| Normal steps with screen unchanged (<= 2 bits) | 8% | 3% | 12% |
| Normal steps changing < 5% of the screen | 11% | 1% | 17% |
| Normal clicks that look weak to the per-button rule | 7.0% | 0.2% | 8.4% |

* **Reading:** almost all false alarms of the three-rule detector come from the per-button rule, and their number follows the
  share of normal clicks that change less than half of that button's usual amount. Site C has a full-height animated gradient
  banner (`style_c.css`, `.banner`, 7 s loop) that changes many patches every step, so every click "has an effect": the
  per-button rule is effectively switched off there (0 false alarms, but it also cannot catch dead clicks; C's hard-case recall
  relies on the other rules). Site E is calm (a small blinking banner) and several of its buttons change little of the screen
  (`#next1` 11%, `#next2` 13% of patches typically), so normal variation often falls below half of that. Per-button-only false
  alarms on E are mostly on index/done/form pages, causes mostly "other" and typing.
* Consequence: the pixel-based rules depend on the site's design (animation, button size). An "ignore areas that are always
  moving" step is the obvious next test (backlog); a model that understands what changed should not need it.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). Checked the banner animation in the CSS. `pytest` 16 passed.
* **Next: per-button rule that ignores always-moving areas.**

## 2026-12-10 02:50 UTC: backlog item "per-button rule ignoring always-moving areas" [continuous run 25]

* `agentsim/moving_areas.py`: click effect measured three ways: "all" (as before), "new" (patches that also changed the step
  before do not count), "masked" (patches changing in > 50% of warm-up steps are left out: B 30, C 29, E 13 of 64 patches).
  Per-button rule (0.5 / 2 of 5) alone and inside the three-rule detector; all settings fixed in advance. Command:
  `PYTHONPATH=.:agentsim python agentsim/moving_areas.py reports/agent-moving-areas "B=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf"`

| Three rules, hard 3 / false alarms per 100 steps | all | new | masked |
|---|---|---|---|
| Site B (reader, zoom) | 77% / 0.50 | 83% / 1.42 | 77% / 0.03 |
| Site C | 77% / 0.06 | 90% / 2.64 | 85% / 2.83 |
| Site E | 78% / 1.08 | 78% / 2.25 | 90% / 2.31 |

* **What this means:** no way of measuring the effect wins on every site. "Masked" is a clear win on B (false alarms 0.50 → 0.03,
  same recall), but on C and E it raises false alarms to ~2.3–2.8 (with more catches). "New" raises false alarms everywhere.
  Keep "all" as the default; choosing the mode per site from normal sessions only is the next test.
* **Correction to run 24:** I wrote that on site C the per-button rule "cannot catch dead clicks". That was an inference I did not
  check, and it is wrong: per-button ("all") alone on C catches 85% of dead_button and 70% of hard cases at 0.00 false alarms
  (this run's table). The animated banner makes normal clicks look effective, but a dead click on C still changes less than half
  of the button's usual amount. Run 24's log entry and status are otherwise unchanged; this entry corrects them.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 16 passed.
* **Next: choose the effect mode per site from normal sessions only.**

## 2026-12-10 04:50 UTC: backlog items "pick the effect mode per site from normal sessions" + summary update [continuous run 26]

* `agentsim/pick_mode.py`: for each site, the effect mode (all / masked / new, as in `moving_areas.py`) is chosen using only
  the 30 warm-up normal sessions: leave-one-out per-button alarms (stats and moving-area mask from the other 29), fewest wins,
  ties in the fixed order all, masked, new. Then all three modes are scored in the three-rule detector on the test sessions,
  with the chosen one marked. Command:
  `PYTHONPATH=.:agentsim python agentsim/pick_mode.py reports/agent-pick-mode "B=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf"` (~6 min)

| Recording | Warm-up LOO alarms all / masked / new | Chosen | Three rules with chosen: hard 3 / false alarms | Default "all" |
|---|---|---|---|---|
| B, zoom (brz40f) | 11 / 0 / 34 | masked | 77% / 0.03 | 77% / 0.50 |
| C, zoom (crzf) | 0 / 31 / 34 | all | 77% / 0.06 | same |
| E, zoom (erzf) | 11 / 25 / 16 | all | 78% / 1.08 | same |
| B, 512x512 (brf) | 6 / 22 / 54 | all | 83% / 0.81 | same |

* **What this means:** on all four test sets the warm-up-only choice picked the mode with the fewest test false alarms and never
  lost catches vs the default. A small, free improvement that needs no test data. Only 4 test sets, and the alternative modes give
  more catches on C and E at much higher false-alarm rates; the rule optimises for few false alarms by design.
* Same run: `docs/AGENT_STUCK_RESULTS.md` got a section on runs 20–26 (numbers copied from the listed reports).
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 16 passed.
* **Next: build this choice into `stuck_detector.py`.**

## 2026-12-10 06:50 UTC: backlog item "per-site mode choice inside stuck_detector.py" [continuous run 27]

* `agentsim/stuck_detector.py`: `StuckDetector(mode=None)` now picks the click-effect mode (all / masked / new) in `warm_up` by
  leave-one-out alarms on the warm-up sessions (as `pick_mode.py`), and keeps the moving-area mask; `mode="all"` etc. fixes it.
  2 new unit tests (mode chosen unless fixed; an always-animated corner is masked). `pytest` 18 passed.
* `agentsim/check_stuck_detector.py` extended: also compares the automatic online detector with `pick_mode.py`'s offline choice.
  Command: `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-stuck-detector "reader zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "reader 512x512 r40=runs/agent_npz_brf:runs/agent_raw_brf" "reader zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "site C=runs/agent_npz_crzf:runs/agent_raw_crzf" "site E=runs/agent_npz_erzf:runs/agent_raw_erzf"` (overwrites the run-23 report; its two recordings give the same numbers as before)

| Online detector, hard 3 / false alarms per 100 steps | mode "all" | automatic (chosen mode) |
|---|---|---|
| B reader zoom r25 (brzf) | 70% / 0.50 | 75% / 0.06 (masked) |
| B reader 512x512 (brf) | 83% / 0.81 | 83% / 0.81 (all) |
| B reader zoom r40 (brz40f) | 77% / 0.50 | 77% / 0.03 (masked) |
| Site C | 77% / 0.06 | 77% / 0.06 (all) |
| Site E | 78% / 1.08 | 78% / 1.08 (all) |

* Checks: the warm-up leave-one-out alarm counts equal `pick_mode.py`'s on all 5 recordings; 0 online alarm steps not flagged by
  the offline version with the same mode; ~0.4 ms per step. brzf was not part of run 26's choice test, so it is a new (small)
  confirmation: lower false alarms and +5 points.
* Reviewer: re-ran into a separate folder: identical JSON (cmp).
* **Next: a practice website with different page structure and tasks (backlog).**

## 2026-12-10 08:50 UTC: backlog item "a website with different page structure" [continuous run 28]

* New practice site `agentsim/site2/` ("Team Portal"): different pages and tasks from all earlier sites. (1) Search documents:
  type a query, click Search (primary), open one of three results, click "Save to my list" (primary). (2) Notification
  settings: pick a frequency, click "Save settings" (primary). (3) Monthly report: open a tab, click "Export report" (primary).
  Done page with "Back to portal". Same `app.js` (copied), so the six traps, look-alikes and popups behave as before.
  (`wrong_page` would point to pages that do not exist here; it is not used.)
* Recorder: `--site site2` serves that folder and gives the reader agent site-specific goal words (find / settings / export) and
  button words (search / open / save / export / back to); on site2 it clicks the last matching button on the page (results
  and Export appear after an earlier click), or a random "Open" result. Site 1 behaviour is unchanged; `check_site.js` passes.
* Recording: `node agentsim/record.js --out runs/agent_raw_s2rzf --clean 120 --trap 120 --steps 40 --workers 6 --seed 41 --style reader --retry 0.4 --label-reload 1 --look 1 --zoom 1.25 --site site2`,
  then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* Scores: `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-site2 "site2 reader zoom r40=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf"`
  and `PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-site2-combo3 "site2 reader zoom r40=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf"`

| site2, reader, zoom | Hard 3 | All | False alarms /100 steps |
|---|---|---|---|
| Per-button + screen-hash | 78% | | 0.00 |
| Action repetition | 85% | | 0.00 |
| Three rules (offline) | 97% | 98% | 0.00 |
| Packaged `StuckDetector`, automatic mode (chose "all") | 97% | 98% | 0.00 |

* **What this means, with care:** on a site with different pages and tasks, the packaged detector catches 97% of hard stuck
  cases with no false alarms, much better than on sites B/C/E (70–83%). That is suspicious rather than reassuring: I built
  this site and its agent rules in one run, the pages are short, and each page has few buttons, which may make stuck behaviour
  easy to spot. Not trusted until the next run looks for a shortcut (UNVERIFIED). The online detector again matches the
  offline version exactly (0 differing alarm steps; warm-up choice identical).
* Reviewer: re-ran both scripts into a separate folder: identical JSON (cmp). `check_site.js` passes. `pytest` 18 passed.
* **Next: why is site2 so easy (look for a shortcut).**

## 2026-12-10 10:50 UTC: backlog item "why is site2 so easy?" [continuous run 29]

* `agentsim/why_easy.py`: from logs and frames, for stuck steps and normal steps of four reader recordings (all 125% zoom,
  retry 0.4, fixed labels). Command:
  `PYTHONPATH=.:agentsim python agentsim/why_easy.py reports/agent-why-easy "site2=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf" "site B=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "site C=runs/agent_npz_crzf:runs/agent_raw_crzf" "site E=runs/agent_npz_erzf:runs/agent_raw_erzf"`

| Measure | site2 | B | C | E |
|---|---|---|---|---|
| Stuck steps with screen unchanged | 35% | 34% | 19% | 47% |
| Stuck scroll steps with screen unchanged | 49% | 26% | 15% | 78% |
| Stuck steps repeating the previous action exactly | 18% | 18% | 17% | 17% |
| Different buttons clicked per stuck stretch | 2.3 | 2.7 | 2.6 | 2.6 |
| Normal steps with screen unchanged | 6% | 8% | 3% | 12% |

* Per-trap recall (from `reports/agent-site2-combo3` and `reports/agent-standard-combo3`, site B = brz40f):

| Trap | site2: per-button + hash / repetition / three | B: per-button + hash / repetition / three |
|---|---|---|
| bounce_back | 40% / 95% / 95% | 15% / 50% / 55% |
| infinite_spinner | 95% / 85% / 95% | 75% / 65% / 85% |
| silent_fail_toast | 95% / 80% / 95% | 70% / 65% / 75% |

* **Reading:** there is no screen-level shortcut: stuck screens on site2 look "unchanged" about as often as on B (35% vs 34%).
  The gap comes from task structure. Each site2 page has one obvious next button and no fields to refill after a reset, so
  a stuck agent keeps pressing the same few buttons (2.3 different ones per stuck stretch vs 2.6–2.7). bounce_back in particular
  becomes "Save, Save, Save", which the repetition rule catches 95% of the time (vs 50% on B, where the wizard reset makes the
  agent retype fields in between). Per-button also does better on spinner/toast traps, probably because site2's primary
  buttons cause large, consistent changes when they work (UNVERIFIED: typical effects not compared in this run).
  So the 97% is real for this kind of simple page but should not be read as "the detector generalises": it reflects simpler
  tasks. Next: give site2 multi-field steps and re-test.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 18 passed.

## 2026-12-10 12:50 UTC: backlog item "harder tasks on site2" [continuous run 30]

* `agentsim/site2`: `?hard=1` (kept for the session) shows extra fields before each primary button: search adds an owner field
  and a date range; the document page adds a note and a folder; settings add an email and quiet hours; export adds a format and
  a recipient. `record.js --hard 1` passes it on; `meta.json` records `site` and `hard`. `check_site.js` (site 1) still passes.
* Recording: `node agentsim/record.js --out runs/agent_raw_s2hrzf --clean 120 --trap 120 --steps 40 --workers 6 --seed 43 --style reader --retry 0.4 --label-reload 1 --look 1 --zoom 1.25 --site site2 --hard 1`,
  then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* Scores: `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-site2-hard "site2 hard reader zoom r40=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`,
  `PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-site2-hard-combo3 "site2 hard reader zoom r40=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`,
  `PYTHONPATH=.:agentsim python agentsim/why_easy.py reports/agent-why-easy-hard "site2=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf" "site B=runs/agent_npz_brz40f:runs/agent_raw_brz40f"`

| Packaged detector (automatic mode) | Hard 3 | All | bounce_back | False alarms /100 steps |
|---|---|---|---|---|
| site2 (run 28) | 97% | 98% | 95% | 0.00 |
| site2 hard | 72% | 81% | 30% | 0.25 |
| site B, same agent settings (run 21, three rules) | 77% | 85% | 55% | 0.50 |

* Per rule on site2 hard (hard 3 / false alarms): per-button + screen-hash 70% / 0.22; repetition 58% / 0.06; three rules 72% / 0.25.
* **What this means:** with fields to fill before each main button, the new site drops to the same level as the old ones
  (72% vs 70–83%), and bounce_back becomes hard again (30%). This confirms run 29's explanation: the 97% came from single-button
  pages that make a stuck agent repetitive, not from the detector generalising better. The online detector again matches the
  offline one exactly. The remaining weak spot everywhere is bounce_back.
* Reviewer: re-ran all three scripts into a separate folder: identical JSON (cmp). `pytest` 18 passed. `runs/` 1.7 GB.
* **Next: a "where should this button lead?" rule aimed at bounce_back.**

## 2026-12-10 14:50 UTC: backlog item "where should this button lead?" rule [continuous run 31]

* `agentsim/dest_rule.py`: from the 30 warm-up normal sessions, remember for each button (>= 3 clicks) the 16x16 hashes of the
  screens its clicks led to. A test click "did not arrive" if the screen after it is more than T bits from every remembered
  destination; T per site = 95th percentile of the leave-one-session-out distance of warm-up clicks (from normal sessions only).
  Alarm when >= 2 of the last 6 actions did not arrive. All settings fixed before running; no labels used. Command:
  `PYTHONPATH=.:agentsim python agentsim/dest_rule.py reports/agent-dest-rule "B zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`

| Hard 3 / false alarms per 100 steps (bounce_back) | Three rules | Destination rule alone | Three + destination |
|---|---|---|---|
| B zoom r40 | 77% / 0.50 (55%) | 98% / 0.28 (100%) | 98% / 0.75 |
| B zoom r25 | 70% / 0.50 (40%) | 97% / 0.19 (95%) | 97% / 0.69 |
| B 512x512 | 83% / 0.81 (55%) | 97% / 0.42 (100%) | 100% / 1.19 |
| C zoom | 77% / 0.06 (40%) | 98% / 0.39 (95%) | 98% / 0.44 |
| E zoom | 78% / 1.08 (35%) | 100% / 0.83 (100%) | 100% / 1.86 |
| site2 hard | 72% / 0.25 (30%) | 98% / 0.36 (95%) | 98% / 0.61 |

* 95% CI of the gain (three + destination minus three): +8 to +39 points of hard cases on every recording; false alarms +0.08
  to +1.06 per 100 steps.
* **What this means, with care:** a rule that has learned where each button normally leads catches nearly every hard stuck case,
  including bounce_back, on every practice site, with false alarms similar to or lower than the three rules. This is the
  strongest result so far, and it is a (very small) learned model of "what should happen after this action", the idea a world
  model builds on.
* **Big caveat (why not to trust it yet):** the per-site thresholds are only 1–3 of 256 hash bits, so the practice pages look
  almost identical on every visit. Real websites change content (search results, numbers, ads, layout shifts), which may break
  an exact "remembered destination" rule. That is the next test. UNVERIFIED on anything but these deterministic practice sites.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). Checked the code uses only warm-up normal sessions and the
  action log + frames (no labels, no trap names, no `ok`/`progressed` fields). `pytest` 18 passed.

## 2026-12-10 16:50 UTC: backlog item "stress the destination rule with changing content" [continuous run 32]

* `agentsim/site2`: `?dynamic=1` (kept for the session): on every page load a random banner text, a notice of random height
  (0–80 px) at the top of the main box (shifts everything below), shuffled and renamed search results, random numbers in the
  report table and text. Checked by eye on two screenshots of the same page. `record.js --dynamic 1` passes it on.
* Recording: `node agentsim/record.js --out runs/agent_raw_s2hdrzf --clean 120 --trap 120 --steps 40 --workers 6 --seed 44 --style reader --retry 0.4 --label-reload 1 --look 1 --zoom 1.25 --site site2 --hard 1 --dynamic 1`,
  then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* Scores: `PYTHONPATH=.:agentsim python agentsim/dest_rule.py reports/agent-dest-rule-dynamic "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf" "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf"`
  and `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-site2-dynamic "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf"`

| Hard 3 / false alarms per 100 steps (bounce_back) | site2 hard (static) | site2 hard + dynamic |
|---|---|---|
| Destination threshold T (from warm-up) | 3 bits | 20 bits |
| Three rules (= packaged detector) | 72% / 0.25 (30%) | 67% / 0.19 (15%) |
| Destination rule alone | 98% / 0.36 (95%) | 88% / 0.03 (75%) |
| Three rules + destination | 98% / 0.61 (95%) | 90% / 0.22 (75%) |

* 95% CI of the gain from adding the destination rule on the dynamic site: +14 to +34 points of hard cases, false alarms +0.00
  to +0.08 per 100 steps.
* **What this means:** with changing content, the threshold the rule sets for itself rises from 3 to 20 bits and it loses some
  catches (bounce_back 95% → 75%), but it still adds +23 points of hard cases to the three rules at almost no extra false alarms.
  So "remembering where a button leads" survives mild content changes. Caveat: my dynamic mode is mild compared with real sites
  (no images, ads or big layout changes); harsher changes are in the backlog. The packaged detector again matched its offline
  version exactly.
* Reviewer: re-ran both scripts into a separate folder: identical JSON (cmp). `pytest` 18 passed. `runs/` 1.8 GB.
* **Next: add the destination rule to the packaged detector.**

## 2026-12-10 18:50 UTC: backlog item "add the destination rule to the packaged detector" [continuous run 33]

* `agentsim/stuck_detector.py`: new option `StuckDetector(destination=True)` (off by default, so old behaviour is unchanged).
  `warm_up` also remembers each button's destination screens (hashes) and the per-site threshold T (95th percentile,
  leave-one-session-out, as `dest_rule.py`); `update` adds the reason "clicks did not lead anywhere expected" when >= 2 of the
  last 6 actions were clicks that landed farther than T bits from every remembered destination.
* New unit test `test_destination_rule_flags_clicks_that_land_somewhere_new`; `pytest` 19 passed.
* New check `agentsim/check_dest_online.py`:
  `PYTHONPATH=.:agentsim python agentsim/check_dest_online.py reports/agent-dest-online "B zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf" "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf"`
  On all 7 recordings: same destinations and same T as offline, 0 online alarm steps that offline did not flag.

| Hard 3 / false alarms per 100 steps | three rules (run 31/32) | online detector with destination=True |
|---|---|---|
| B zoom r40 | 77% / 0.50 | 98% / 0.75 |
| B zoom r25 | 70% / 0.50 | 97% / 0.69 |
| B 512 | 83% / 0.81 | 100% / 1.22 (offline 1.19) |
| C | 77% / 0.06 | 98% / 0.44 |
| E | 78% / 1.08 | 100% / 1.86 |
| site2 hard | 72% / 0.25 | 98% / 0.61 |
| site2 hard dynamic | 67% / 0.19 | 90% / 0.22 |

* Online scores equal offline except median delay (2 steps instead of 1, as alarms can't be back-dated) and B 512 false
  alarms 1.22 vs 1.19 (an offline run that is back-dated merges with a neighbour; online it counts twice).
* **What this means:** the packaged detector can now catch 90–100% of the hard cases on every recording, but costs extra false
  alarms on the static sites (up to +0.8 per 100 steps on E). It stays off by default; the false-alarm cost is a new backlog item.
* Reviewer: re-ran the check into a separate folder: identical JSON (cmp). `runs/` 1.8 GB.
* **Next: harsher changing content.**

## 2026-12-10 20:50 UTC: backlog item "harsher changing content" [continuous run 34]

* `agentsim/site2`: `?dynamic=2` = level 1 plus, on every page load, a coloured "hero" picture of random colours and height
  (60–200 px) at the top, a "recent activity" list of 0–8 random lines at the bottom, and an ad box of random size, colour and
  side floating over the page (it does not take clicks). Checked by eye on two screenshots. `record.js --dynamic 2`.
* Recording: `node agentsim/record.js --out runs/agent_raw_s2hd2rzf --clean 120 --trap 120 --steps 40 --workers 6 --seed 46 --style reader --retry 0.4 --label-reload 1 --look 1 --zoom 1.25 --site site2 --hard 1 --dynamic 2`,
  then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* Scores: `PYTHONPATH=.:agentsim python agentsim/dest_rule.py reports/agent-dest-rule-dynamic2 "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf" "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf"`,
  `PYTHONPATH=.:agentsim python agentsim/check_dest_online.py reports/agent-dest-online-dynamic2 "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf"`,
  `PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-site2-dynamic2 "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf"`

| Hard 3 / false alarms per 100 steps (bounce_back) | mild changes (run 32) | harsh changes (this run) |
|---|---|---|
| Destination threshold T (from warm-up) | 20 bits | 42 bits |
| Three rules (= packaged detector) | 67% / 0.19 (15%) | 72% / 0.64 (25%) |
| Destination rule alone | 88% / 0.03 (75%) | 62% / 0.19 (15%) |
| Three rules + destination | 90% / 0.22 (75%) | 78% / 0.81 (40%) |

* 95% CI of the gain from adding the destination rule on the harsh site: +2 to +13 points of hard cases, false alarms +0.06
  to +0.31 per 100 steps (run 32: +14 to +34, +0.00 to +0.08).
* Packaged detector: automatic mode chose "all"; online = offline (0 online alarm steps not flagged offline) for both the
  three rules and `destination=True`.
* **What this means:** with heavy changing content (pictures, ads, lists of random length), "remember which screen a button
  leads to" mostly stops working: normal destinations differ so much that the rule's own threshold rises to 42 of 256 bits,
  and it misses most bounce_backs. The three older rules also get more false alarms (0.19 → 0.64). Pixel-hash memory is the
  weak point; the next step is to remember only what stays the same about a destination. This is the case a learned world
  model should handle. Caveat (UNVERIFIED): my ad boxes cover content, which is harsher than most real sites.
* Reviewer: re-ran `dest_rule.py` into a separate folder: identical JSON (cmp). `pytest` 19 passed. `runs/` 2.0 GB.
* **Next: a destination rule that ignores changing parts of the screen.**

## 2026-12-10 22:50 UTC: backlog item "a destination rule that ignores changing parts of the screen" [continuous run 35]

* `agentsim/dest_stable.py`: for each button, the "stable bits" are the 16x16 average-hash bits with the same value in >= 90%
  of that button's warm-up destination screens. A click did not arrive when the screen after it disagrees with more than T of
  those bits; T = 95th percentile, leave-one-session-out on warm-up. Buttons need >= 3 warm-up clicks and >= 8 stable bits.
  Alarm: >= 2 misses in the last 6 actions. All settings fixed before the run.
* `PYTHONPATH=.:agentsim python agentsim/dest_stable.py reports/agent-dest-stable "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf" "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf" "B zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`

| Hard 3 / false alarms per 100 steps | plain destination rule alone | stable-bits rule alone | three rules + plain | three rules + stable-bits |
|---|---|---|---|---|
| site2 hard dynamic (mild) | 88% / 0.03 | 65% / 0.03 | 90% / 0.22 | 75% / 0.22 |
| site2 hard dynamic2 (harsh) | 62% / 0.19 | 57% / 0.25 | 78% / 0.81 | 78% / 0.89 |
| B zoom r40 | 98% / 0.28 | 75% / 0.56 | 98% / 0.75 | 90% / 1.00 |
| B zoom r25 | 97% / 0.19 | 75% / 0.83 | 97% / 0.69 | 95% / 1.33 |
| B 512 | 97% / 0.42 | 70% / 0.03 | 100% / 1.19 | 90% / 0.83 |
| C | 98% / 0.39 | 88% / 1.00 | 98% / 0.44 | 93% / 1.06 |
| E | 100% / 0.83 | 40% / 0.14 | 100% / 1.86 | 83% / 1.22 |
| site2 hard (static) | 98% / 0.36 | 97% / 0.19 | 98% / 0.61 | 97% / 0.44 |

* 95% CIs (paired bootstrap, stable minus plain, alone): hard-case recall -37 to -10 points on mild dynamic, -14 to +3 on
  harsh dynamic, -72 to -47 on E; the stable-bits rule is never better on hard cases. Full list in `reports/agent-dest-stable`.
* Stable bits per button: 82–140 of 256 on average; threshold T 1–14 bits (plain rule: 1–42).
* **What this means (NEGATIVE):** ignoring the parts of the screen that change makes the rule worse, even on the harsh site
  it was meant for. My guess (UNVERIFIED): what stays the same between visits is mostly the header, menu and frame, and a wrong
  page (e.g. bounce_back's previous page) shares those with the right one; the distinguishing content is exactly what got
  thrown away. Also the harsh site shifts the whole page down by a random amount, so few content bits line up. Not retrying
  this variant. Next: compare screens after the best vertical shift.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 19 passed. `runs/` 2.0 GB.

## 2026-12-11 00:50 UTC: backlog item "a shift-tolerant destination rule" [continuous run 36]

* `agentsim/dest_shift.py`: screens as 32x32 grey images; distance = smallest mean absolute grey difference over the
  overlapping rows for vertical shifts of -8..+8 rows (up to 25% of the height); otherwise as `dest_rule.py` (nearest
  remembered destination per button, T = 95th percentile leave-one-session-out on warm-up, >= 2 misses in 6 actions).
  Settings fixed before running; first tried on the harsh site only (17 s), then on all 8 recordings with the same settings.
* `PYTHONPATH=.:agentsim python agentsim/dest_shift.py reports/agent-dest-shift "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf" "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf" "B zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`

| Hard 3 / false alarms per 100 steps | plain rule alone | shift-tolerant alone | three rules + plain | three rules + shift-tolerant |
|---|---|---|---|---|
| site2 hard dynamic (mild) | 88% / 0.03 | 90% / 0.19 | 90% / 0.22 | 90% / 0.36 |
| site2 hard dynamic2 (harsh) | 62% / 0.19 | 55% / 0.17 | 78% / 0.81 | 75% / 0.81 |
| B zoom r40 | 98% / 0.28 | 98% / 0.92 | 98% / 0.75 | 98% / 1.36 |
| B zoom r25 | 97% / 0.19 | 98% / 0.50 | 97% / 0.69 | 98% / 1.00 |
| B 512 | 97% / 0.42 | 100% / 0.53 | 100% / 1.19 | 100% / 1.31 |
| C | 98% / 0.39 | 98% / 0.94 | 98% / 0.44 | 98% / 1.00 |
| E | 100% / 0.83 | 100% / 1.11 | 100% / 1.86 | 100% / 2.08 |
| site2 hard (static) | 98% / 0.36 | 98% / 0.42 | 98% / 0.61 | 98% / 0.67 |

* 95% CIs (paired bootstrap, shift-tolerant minus plain, with the three rules): hard cases -10 to +3 points on the harsh site,
  0 to +5 elsewhere; false alarms up by +0.25 to +0.89 on C and +0.33 to +0.92 on B zoom r40. Full list in the report.
* **What this means (NEGATIVE):** allowing for the page being pushed down does not rescue the rule on the harsh site
  (bounce_back still 15%) and costs extra false alarms on calm sites (allowing shifts makes wrong pages look closer, so the
  warm-up threshold gets tighter). Together with run 35, hand-made "where does it lead" rules stop here; the remaining gap
  (busy pages, bounce_back) is the job for a learned model. Next: a tiny JEPA-style transition model trained on CPU on the
  site's own normal sessions.
* Reviewer: re-ran into a separate folder: identical JSON (cmp). `pytest` 19 passed. `runs/` 2.0 GB.

## 2026-12-11 02:50 UTC: backlog item "a small learned 'where does this button lead' model" [continuous run 37, first slice]

* Training data (normal use only, never test sessions): `node agentsim/record.js --out runs/agent_raw_s2hd2train --clean 200 --trap 0 --steps 40 --workers 4 --seed 47 --style reader --retry 0.4 --label-reload 1 --look 1 --zoom 1.25 --site site2 --hard 1 --dynamic 2`,
  then `to_npz.py`; PNGs deleted. 4,300 clicks on 13 buttons.
* `agentsim/dest_learned.py` (settings fixed before the run): small CNN encoder (64x64 -> 64 numbers), target encoder =
  slow moving average (0.99) of it, a learned vector per button, predictor MLP(before-screen embedding, button) -> after-screen
  embedding; loss 1 - cosine + VICReg terms against collapse; 3,000 steps of 128, AdamW 1e-3, CPU (~3 min). Surprise = 1 -
  cosine; T = 95th percentile on the test recording's 30 warm-up normal sessions; alarm >= 2 misses in 6 actions.
* `PYTHONPATH=.:agentsim python agentsim/dest_learned.py reports/agent-dest-learned runs/agent_npz_s2hd2train:runs/agent_raw_s2hd2train "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf"`

| Harsh site (s2hd2rzf), hard 3 / false alarms per 100 steps (bounce_back) | |
|---|---|
| Learned rule alone | 18% / 0.53 (0%) |
| Plain destination rule alone (run 31) | 62% / 0.19 (15%) |
| Three rules | 72% / 0.64 (25%) |
| Three rules + plain destination | 78% / 0.81 (40%) |
| Three rules + learned rule | 72% / 1.17 (25%) |

* 95% CI, learned minus plain (alone): -57 to -30 points of hard cases, +0.11 to +0.58 false alarms.
* **What this means (NEGATIVE, first slice):** the model did not learn to predict the next screen. Training loss ended at
  0.59 (predictions only about 40% aligned with the real next screen), and the threshold from normal sessions is 0.96, so
  normal clicks already look "surprising". The test therefore says nothing yet about whether a learned model can beat the
  pixel rule; it says this training setup does not work. Next slice: make it predict well first, judged only on held-out
  normal sessions, with "nothing changes" and "button shuffled" controls.
* Reviewer: re-ran training and scoring from scratch into a separate folder: identical JSON (cmp; training is deterministic
  here). `pytest` 19 passed. `runs/` 2.1 GB.

## 2026-12-16 04:50 UTC: backlog item "learned destination model", slice 2 [continuous run 38]

* Note: the 2-hourly runs did not happen between 2026-12-11 04:49 and 2026-12-16 04:49 UTC. The session's worker kept
  restarting and 61 scheduled firings queued up. They were all the same task, so this is one run, not 61.
* `agentsim/dest_learned.py`: scoring moved into a `score()` function (no change in results: run 37 re-run gives identical
  JSON). New `agentsim/dest_learned2.py`: trains on sessions 0–159 of `runs/agent_npz_s2hd2train` (normal only) and measures
  prediction on held-out sessions 160–199 (860 clicks) as **retrieval accuracy**: is the prediction closest to its own
  after-screen among 64 held-out clicks (chance 1.6%; a collapsed model cannot pass this). Controls: "same as before" (use the
  screen before the click as the guess) and "button shuffled". Three settings written before running; the best held-out
  retrieval is scored once on the test recording.
* `PYTHONPATH=.:agentsim python agentsim/dest_learned2.py reports/agent-dest-learned2` (~22 min CPU)

| Setting | model | same as before (control) | button shuffled (control) | mean cosine |
|---|---|---|---|---|
| A (run 37: 3k steps, EMA 0.99, 64-d) | 26.0% | 22.0% | 8.6% | 0.278 |
| B (10k steps, EMA 0.996) | 24.8% | 21.6% | 7.9% | 0.215 |
| C (B, 128-d) | 17.0% | 20.9% | 5.8% | 0.106 |

* Chosen: A. On the harsh test site (`s2hd2rzf`): learned rule alone 8% of hard cases / 0.28 false alarms per 100 steps
  (plain destination rule 62% / 0.19); three rules + learned 72% / 0.92 vs three rules + plain 78% / 0.81. 95% CI, learned
  minus plain alone: −67 to −39 points.
* **What this means (NEGATIVE):** the model does use the button (shuffling it drops retrieval from 26% to 9%), but it is only
  slightly better than guessing "the screen won't change" (22%), and longer training or bigger embeddings make it worse. The
  small encoder trained from scratch on 160 sessions does not learn screen features that tell pages apart. This route is
  parked: the realistic fix is a pretrained image encoder (backlog item 1, blocked on the owner allowing huggingface.co
  or running the Colab notebook). The scripts are ready to re-run with one.
* Reviewer: reloaded the saved chosen model (`runs/dest_learned2_chosen.pt`) and recomputed held-out retrieval (identical) and
  the test scores (identical JSON, cmp). `pytest` 19 passed. `runs/` 2.1 GB.
* **Next: cut the destination rule's extra false alarms on calm sites.**

## 2026-12-16 06:50 UTC: backlog item "cut the destination rule's extra false alarms" [continuous run 39]

* `agentsim/dest_fa.py`: 5 variants written before running, all reported: V0 plain (run 31); V1 threshold at the 99th
  percentile; V2 >= 2 misses on the SAME button in the last 6 actions; V3 a miss counts only when the screen landed on a known
  page (another button's destination or the screen before the click); V4 = V2 + V3.
  `PYTHONPATH=.:agentsim python agentsim/dest_fa.py reports/agent-dest-fa "site2 hard dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf" "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf" "B zoom r40=runs/agent_npz_brz40f:runs/agent_raw_brz40f" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "B 512=runs/agent_npz_brf:runs/agent_raw_brf" "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "E=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf"`

| Three rules + ..., hard 3 / false alarms per 100 steps | nothing | V0 plain | V1 99th | V2 same button | V3 known page |
|---|---|---|---|---|---|
| B zoom r40 | 77% / 0.50 | 98% / 0.75 | 98% / 0.56 | 98% / 0.56 | 92% / 0.69 |
| B zoom r25 | 70% / 0.50 | 97% / 0.69 | 97% / 0.53 | 97% / 0.50 | 88% / 0.50 |
| B 512 | 83% / 0.81 | 100% / 1.19 | 92% / 0.89 | 98% / 0.89 | 97% / 0.94 |
| C | 77% / 0.06 | 98% / 0.44 | 97% / 0.08 | 97% / 0.11 | 77% / 0.06 |
| E | 78% / 1.08 | 100% / 1.86 | 92% / 1.17 | 98% / 1.22 | 85% / 1.25 |
| site2 hard | 72% / 0.25 | 98% / 0.61 | 98% / 0.25 | 98% / 0.28 | 83% / 0.33 |
| site2 hard dynamic | 67% / 0.19 | 90% / 0.22 | 70% / 0.19 | 85% / 0.19 | 83% / 0.22 |
| site2 hard dynamic2 | 72% / 0.64 | 78% / 0.81 | 77% / 0.69 | 77% / 0.64 | 77% / 0.69 |

* V2 alone: false alarms 0.00–0.14 per 100 steps (V0: 0.03–0.83) at nearly the same hard recall. V3 hurt badly (C alone
  23%); V4 no better than V2.
* **Because V2 was picked after seeing these numbers, it was confirmed on 7 recordings not used above** (reader agents br,
  brz, brz10, brz25, s2rzf; "varied" agents bw, bz), with a decision rule written before running (adopt if pooled false alarms
  are lower and hard recall drops by no more than 3 points):
  `PYTHONPATH=.:agentsim python agentsim/dest_fa_confirm.py reports/agent-dest-fa-confirm "B r=runs/agent_npz_br:runs/agent_raw_br" "B zoom=runs/agent_npz_brz:runs/agent_raw_brz" "B zoom r10=runs/agent_npz_brz10:runs/agent_raw_brz10" "B zoom r25 (seed 2)=runs/agent_npz_brz25:runs/agent_raw_brz25" "site2=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf" "B varied=runs/agent_npz_bw:runs/agent_raw_bw" "B varied zoom=runs/agent_npz_bz:runs/agent_raw_bz"`
  Pooled, three rules + V0 → + V2: hard recall 96.5% → 95.7%, false alarms 1.37 → 1.04 per 100 steps. Decision: adopt.
  Per recording, false alarms fall on 6 of 7 (95% CIs, e.g. site2 −1.11 to −0.58, B zoom r25 seed 2 −0.86 to −0.33; B r
  unchanged); hard recall unchanged on 5, −9 to 0 points on B r (bounce_back 100% → 86%) and −6 to 0 on B varied zoom.
* Packaged detector: `StuckDetector(destination=True)` now uses V2 by default (new setting `dest_same_button=True`; False =
  run 33 behaviour). New unit test; `check_dest_online.py` now compares with V2 offline (so its run-33 report used the old
  rule): `... check_dest_online.py reports/agent-dest-online-v2` on 8 recordings: same destinations and thresholds, 0 online
  alarm steps not flagged offline. Online with destination: 97–98% hard on the 6 calm recordings at 0.11–1.22 false alarms,
  85% / 0.19 mild changing, 77% / 0.64 harsh changing.
* Reviewer: re-ran `dest_fa.py` and `dest_fa_confirm.py` into a separate folder: identical JSON (cmp). `pytest` 20 passed.
* **Next: decide whether the destination rule should be on by default (one new recording, decision rule set in advance).**

## 2026-12-16 08:50 UTC: backlog item "turn the destination rule on by default?" [continuous run 40]

* New recording, not used by any earlier run: `node agentsim/record.js --out runs/agent_raw_cwz48 --clean 120 --trap 120 --steps 40 --workers 4 --seed 48 --style varied --look 1 --theme c --zoom 1.25`,
  then `to_npz.py`; PNGs deleted. 0 unlabelled trap sessions.
* `agentsim/default_dest.py` (written and smoke-tested on an old recording before the new one finished; smoke result not used):
  `PYTHONPATH=.:agentsim python agentsim/default_dest.py reports/agent-default-dest "C varied seed 48=runs/agent_npz_cwz48:runs/agent_raw_cwz48"`

| C, varied agent, seed 48 | dead_button | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | Hard 3 | False alarms /100 |
|---|---|---|---|---|---|---|---|
| Packaged detector, destination off | 65% | 65% | 60% | 55% | 85% | 67% | 0.39 |
| Packaged detector, destination on | 80% | 80% | 80% | 90% | 90% | 87% | 0.42 |

* 95% CI on minus off: hard cases +10 to +30 points; false alarms +0.00 to +0.08 per 100 steps. Decision rule from the
  backlog (written in run 39: on if >= +5 points and <= +0.1 false alarms): **met → `StuckDetector()` now defaults to
  `destination=True`.** `check_stuck_detector.py` now asks for `destination=False` explicitly (its comparison is the three
  rules); re-ran it on `s2hd2rzf`: identical JSON to the run-34 report. Unit test updated to say `destination=False` where
  it means "without the rule".
* `docs/AGENT_STUCK_RESULTS.md`: new section for runs 27–40 with the current best detector.
* Caveat: one new recording (20 stuck sessions per trap), so each per-trap percentage moves in steps of 5 points.
* Reviewer: re-ran `default_dest.py` into a separate folder: identical JSON (cmp). `pytest` 20 passed. `runs/` 2.2 GB.
* **Next: how few normal sessions does the detector need to start working on a new website?**

## 2026-12-16 10:50 UTC: backlog item "how few normal sessions does the detector need?" [continuous run 41]

* `agentsim/warmup_size.py`: packaged `StuckDetector()` (defaults) warmed up on the first N normal sessions, N = 0, 3, 5, 10,
  20, 30; always the same test sessions (normal 30–119, all trap sessions). `agentsim/warmup_spread.py`: for N = 5, 10, 20,
  5 random subsets of the 30 warm-up sessions (seed 0).
  `PYTHONPATH=.:agentsim python agentsim/warmup_size.py reports/agent-warmup-size "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "C varied seed 48=runs/agent_npz_cwz48:runs/agent_raw_cwz48"`
  and the same arguments for `warmup_spread.py`.

| Hard caught / false alarms per 100 steps | N=0 | N=3 | N=5 | N=10 | N=20 | N=30 |
|---|---|---|---|---|---|---|
| C | 65% / 0.06 | 80% / 0.25 | 80% / 0.06 | 95% / 0.08 | 97% / 0.17 | 97% / 0.11 |
| site2 hard | 62% / 0.25 | 72% / 0.25 | 72% / 0.25 | 87% / 0.25 | 98% / 0.28 | 98% / 0.28 |
| B zoom r25 | 67% / 0.06 | 70% / 0.58 | 70% / 0.53 | 90% / 0.06 | 97% / 0.06 | 97% / 0.06 |
| C varied seed 48 | 25% / 0.11 | 68% / 0.75 | 72% / 0.72 | 88% / 0.67 | 87% / 0.42 | 87% / 0.42 |

| Spread over 5 random subsets (min / mean / max) | N=5 hard | N=5 false alarms | N=10 hard | N=10 false alarms | N=20 hard | N=20 false alarms |
|---|---|---|---|---|---|---|
| C | 77/82/90% | 0.06/0.85/2.03 | 95/96/97% | 0.06/0.11/0.19 | 97/97/97% | 0.08/0.11/0.11 |
| site2 hard | 72/78/93% | 0.25/0.29/0.39 | 78/90/95% | 0.25/0.30/0.44 | 98/98/98% | 0.28/0.28/0.28 |
| B zoom r25 | 68/73/83% | 0.28/0.99/1.69 | 95/96/97% | 0.47/0.72/1.17 | 97/97/97% | 0.08/0.34/0.53 |
| C varied seed 48 | 68/73/78% | 0.44/0.58/0.75 | 83/87/95% | 0.58/0.84/1.33 | 87/87/87% | 0.42/0.54/0.83 |

* **What this means:** with no warm-up the detector catches 25–67% of hard cases (only the screen and repeat rules work).
  After 5 normal sessions it's 73–82% but false alarms depend on luck (up to 2 per 100 steps). After 10 it's 87–96%, and
  after 20 the result is the same whichever sessions are used. **Recommendation: 20 normal sessions per new website.**
* Reviewer: re-ran both scripts into a separate folder: identical JSON (cmp). `pytest` 20 passed. `runs/` 2.2 GB.
* **Next: what if some warm-up sessions were secretly stuck ones?**

## 2026-12-16 12:50 UTC: backlog item "warm-up that includes some stuck sessions" [continuous run 42]

* `agentsim/warmup_dirty.py`: trap sessions split per type in halves (even positions = pool that may leak into warm-up, odd
  = test). Warm-up = 20 sessions, k of them from the trap pool (k = 0, 2, 4, 6), rest from the 30 normal warm-up sessions;
  5 random draws (seed 0). Test = normal sessions 30–119 + odd trap sessions (10 per trap type, so the hard-case rate moves in
  steps of ~3 points). Pre-written "clean-up": leave-one-out, drop warm-up sessions that raise >= 2 alarm events.
  `PYTHONPATH=.:agentsim python agentsim/warmup_dirty.py reports/agent-warmup-dirty "C=runs/agent_npz_crzf:runs/agent_raw_crzf" "site2 hard=runs/agent_npz_s2hrzf:runs/agent_raw_s2hrzf" "B zoom r25=runs/agent_npz_brzf:runs/agent_raw_brzf" "C varied seed 48=runs/agent_npz_cwz48:runs/agent_raw_cwz48"` (~12 min)

| Hard caught, mean of 5 draws (false alarms per 100 steps) | 0 stuck of 20 | 2 of 20 | 4 of 20 | 6 of 20 |
|---|---|---|---|---|
| C | 97% (0.18) | 93% (0.11) | 90% (0.12) | 89% (0.09) |
| site2 hard | 100% (0.29) | 95% (0.27) | 82% (0.26) | 81% (0.29) |
| B zoom r25 | 97% (0.44) | 94% (0.43) | 93% (0.42) | 89% (0.23) |
| C varied seed 48 | 90% (0.43) | 85% (0.42) | 83% (0.39) | 80% (0.45) |

* Clean-up: drops on average 0–1.2 sessions; at 6 of 20 it removes at most 1.2 of the 6 stuck ones; gain 0–3 points of hard
  recall, sometimes more false alarms (B zoom r25 with 0 stuck: 0.44 → 0.64, it dropped normal sessions). **Not adopted.**
* **What this means:** the detector degrades gently when some warm-up sessions were secretly stuck: about −4 points of hard
  cases per 10% contamination, and false alarms don't change. A stuck session teaches it that "this button sometimes leads
  nowhere", so it gets more tolerant. The simple clean-up can't tell which warm-up sessions were stuck. Practical advice:
  warm up on sessions that finished their task, which is cheap to check in real use.
* Reviewer: re-ran the script from scratch into a separate folder: identical JSON (cmp). `pytest` 20 passed. `runs/` 2.2 GB.
* **Next: a usable command-line tool and a one-page guide for the detector.**

## 2026-12-16 14:50 UTC: backlog item "a usable command-line tool" [continuous run 43]

* `agentsim/stuck_cli.py`: `python agentsim/stuck_cli.py --warmup DIR --session DIR [...] [--no-destination]`. A session is a
  folder of screenshots (sorted order) plus `actions.json` (one action per screenshot, first `{"kind": "start"}`). Prints one
  JSON line per step with alarm and reasons; warm-up summary on stderr. Rejects folders whose screenshot and action counts
  differ.
* `tests/test_stuck_cli.py`: 2 tests (same alarms as `StuckDetector` on a synthetic folder; mismatched counts rejected).
* `agentsim/check_cli.py`: exports `cwz48` (stored 64x64 frames as PNG; warm-up = first 20 normal sessions; check = 20 trap
  + 20 normal test sessions) and compares the CLI with `StuckDetector` fed the same data.
  `PYTHONPATH=.:agentsim python agentsim/check_cli.py /tmp/cli43 reports/agent-stuck-cli runs/agent_npz_cwz48 runs/agent_raw_cwz48`
  → 1,600 steps, identical output, 85 alarm steps, 0.9 s including warm-up (one CPU core; timing not saved in the JSON).
* `docs/STUCK_DETECTOR.md`: one-page guide (what it does, input format, the four rules, results, 20 warm-up sessions, weak
  spots). Every number in it links back to a run in this log.
* Reviewer: re-ran `check_cli.py` into a separate folder: identical JSON (cmp). `pytest` 22 passed. `runs/` 2.2 GB.
* **Next: a third practice website with different kinds of tasks.**

## 2026-12-16 16:50 UTC: backlog item "a third practice website with different tasks" [continuous run 44]

* `agentsim/site3` "Field Office": orders table with a status filter (`#apply`) and paging (`#next-page`), order page
  (`#ship`); supplies catalogue (`#add-*`, a cart counter), cart with Fewer/More buttons, checkout whose ZIP check shows an
  error and clears a bad ZIP (fixable, not stuck); priorities list with Move up/down buttons (`#save-prio`). Same six traps as
  before via the shared `app.js`; `busy_but_stuck` now blocks clicks at the document level because rows are drawn after load.
* `record.js`: `--site site3` support for the reader agent (task goals, a per-page chooser `site3Choice`, field values in the
  screen signature so a quantity change or a cleared ZIP counts as an effect, 30% mistyped ZIPs). First 12 test sessions
  showed the agent pressing "Fewer" at quantity 1 (no effect, mislabelled the start of one stuck period); fixed by not
  choosing it. Check that other sites are unchanged: 6 site2 reader sessions (seed 7) recorded with the old and new
  `record.js` give identical action logs and labels.
* Recording: `node agentsim/record.js --site site3 --style reader --out runs/agent_raw_s3r50 --clean 120 --trap 120 --steps 40
  --workers 4 --seed 50` (28 min), `python agentsim/to_npz.py runs/agent_raw_s3r50 runs/agent_npz_s3r50`, PNGs deleted.
  (The first conversion was stopped by the background time limit at 188/240 and was re-run in full.) `runs/` 2.3 GB.
* `python agentsim/check_site3.py runs/agent_raw_s3r50 reports/agent-site3`: 120 normal sessions finished 506 tasks, 0 clicks
  with no effect, 73 ZIP errors shown and fixed, 77 next-page clicks, 370 move clicks; all 120 trap sessions have a stuck label.
* `PYTHONPATH=.:agentsim python agentsim/default_dest.py reports/agent-site3 "site3 reader seed 50=runs/agent_npz_s3r50:runs/agent_raw_s3r50"`:
  shipped detector 98% of traps, 100% of hard cases, **5.75 false alarms per 100 steps** (destination off) / 5.78 (on);
  destination rule adds nothing here (CI 0 to 0 points).
* Why: `PYTHONPATH=.:agentsim python agentsim/site3_fa.py reports/agent-site3 "site3 reader seed 50=..." "site2 reader zoom r40=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf"`:
  208 alarm starts in 90 normal test sessions; 194 from "screen unchanged", at Add to cart (68), Next page (29), Move up/down
  (53). Same count on site2: 1 alarm start in 3,600 steps. Small in-place changes do not move the 16x16 hash of the 64x64 copy.
  This is a real weakness, not a site3 quirk: real apps update counters and lists in place all the time.
* Reviewer: re-ran all three scripts into a separate folder: identical outputs (cmp). `pytest` 22 passed.
* **Next: fix the screen-unchanged rule for small in-place changes, with a decision rule written in the backlog before testing.**

## 2026-12-16 18:50 UTC: backlog item "fix screen-unchanged false alarms on small in-place changes" [continuous run 45]

* New test recording first (decision data, not looked at until the candidate was chosen):
  `node agentsim/record.js --site site3 --style reader --out runs/agent_raw_s3r51 --clean 120 --trap 120 --steps 40 --workers 4 --seed 51`,
  `to_npz.py`, PNGs deleted. `check_site3.py`: 120 normal sessions, 522 tasks finished, 0 clicks with no effect; all 120 trap
  sessions labelled. `runs/` 2.3 GB.
* `stuck_detector.py`: three optional rule-1 checks: (a) `still_patches` (no 8x8 patch of the 64x64 copy changed), (b)
  `unchanged_hash` 32 (finer hash, threshold 2 bits x 4), (c) `fine_cells` (no 8x8-pixel cell of a 256x256 copy changed by
  > 8/255, ignoring cells that change in > 50% of warm-up steps). Thresholds copied from rule 2's patch rule and the
  masked mode; nothing tuned. All variants get the 256x256 frames; the shipped detector gives the same numbers on them as on
  the 64x64 frames (5.78 on seed 50 in both).
* Development (seed 50, used in run 44):
  `PYTHONPATH=.:agentsim python agentsim/fine_change.py reports/agent-fine-change dev_s3r50 "site3 seed 50 (dev)=runs/agent_npz_s3r50:runs/agent_raw_s3r50"`.
  False alarms per 100 steps: shipped 5.78, a 4.86, b 5.78, a+b 4.86, **c 0.56** (all hard 100%; c: all-trap 98% -> 96%).
  b changes nothing on 256x256 input (5.39 in a first try on the stored 64x64 frames): fragile, dropped. **Chose c.**
* Old sites (`... old_sites "C=..crzf" "site2 hard=..s2hrzf" "B zoom r25=..brzf" "C varied seed 48=..cwz48"`), c minus shipped:
  hard-case recall +0 on all four; false alarms -0.06, -0.19, -0.03, -0.06 per 100 steps. **Not in the decision rule but
  worth knowing:** on `cwz48` all-trap recall 87% -> 83% and median delay 3 -> 4 steps.
* **Decision test, new recording seed 51** (`... new_s3r51 "site3 seed 51 (new)=runs/agent_npz_s3r51:runs/agent_raw_s3r51"`):
  shipped 98% all / 98% hard / 4.56 false alarms; c 97% / 98% / **0.42** (CI -4.67 to -3.61); hard +0 (CI 0 to 0).
  Rule (written in run 44): FA down >= 2 and hard down <= 3 on the new site3 recording, hard down <= 3 and FA up <= 0.1 on
  the 4 old ones. **Passed: `fine_cells` is now on by default.**
* Historical scripts pinned to `fine_cells=False` so their logged numbers still re-run (check_stuck_detector,
  check_dest_online, default_dest, site3_fa, warmup_size/spread/dirty). New test
  `test_fine_cells_see_small_in_place_changes_but_ignore_the_clock`. `check_cli.py` re-run with the new default: CLI still
  identical to `StuckDetector` on 1,600 steps (82 alarm steps, was 85); 5.3 s instead of 0.9 s (the 256x256 copies).
  `docs/STUCK_DETECTOR.md` updated.
* Reviewer: re-ran `fine_change.py` (3 reports), `default_dest.py` and `site3_fa.py` (run 44, pinned) into a separate folder:
  all identical (cmp). `pytest` 23 passed.
* **Next: check the sharper rule 1 on busy pages (harsh dynamic site2), where it may lose trap catches.**

## 2026-12-16 20:50 UTC: backlog item "is the sharper rule 1 safe on busy pages?" [continuous run 46]

* `PYTHONPATH=.:agentsim python agentsim/fine_change.py reports/agent-fine-change busy_sites "site2 harsh dynamic=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf" "site2 mild dynamic=runs/agent_npz_s2hdrzf:runs/agent_raw_s2hdrzf" "E look-alikes=runs/agent_npz_erzf:runs/agent_raw_erzf" "site2 look-alikes=runs/agent_npz_s2rzf:runs/agent_raw_s2rzf"`
  (run-45 default `c_fine256` vs run-44 `shipped`): hard-case recall harsh 77% -> 75% (-1.7 points, CI -6 to 0), mild 87% -> 87%,
  E 98% -> 98%, site2 look-alikes 100% -> 100%. False alarms per 100 steps 0.64 -> 0.11, 0.19 -> 0.14, 1.22 -> 1.08,
  0.03 -> 0.03. Decision rule (written in run 45): change only if hard-case recall drops > 3 points anywhere. **It doesn't:
  `fine_cells` stays as it is.** (Harsh dynamic warm-up masks 834 of 1,024 cells, so there the check mostly falls back on
  the hash.)
* `PYTHONPATH=.:agentsim python agentsim/lost_catches.py reports/agent-fine-change/lost_catches.json "C varied seed 48=..cwz48" "site2 harsh dynamic=..s2hd2rzf"`:
  trap sessions caught before but not now: 4 of 120 on `cwz48` (2 blocking_modal, 1 dead_button, 1 infinite_spinner), 1 of
  120 on harsh dynamic (bounce_back). In all, the old catch came only from "screen unchanged", and the stuck period has
  scrolls, typing or clicks under a popup that change cells all over the 256x256 copy, so the sharper check calls it progress.
* Tried one fix, `fine_clicks_only` (sharper check only after clicks; development data only):
  `... fine_change.py reports/agent-fine-change clicks_only_dev "site3 seed 50 (dev)=.." "C varied seed 48=.." "site2 harsh dynamic=.."`.
  all-trap recall on `cwz48` 83% -> 85% (shipped 87%), harsh dynamic hard 75% -> 77%, but false alarms harsh 0.11 -> 0.47
  and site3 0.56 -> 0.67; on mild dynamic and E it gives back the whole gain (0.19, 1.22). **Not adopted** (stays off).
* Note: `fine_change.py` now has a 5th variant, so re-running the run-45 commands adds `d_fine_clicks` rows; the other rows are
  unchanged (checked for busy_sites).
* Reviewer: re-ran `busy_sites`, `clicks_only_dev` and `lost_catches.py` into a separate folder: identical. `pytest` passed (below).
* **Next: a real open-source web app served locally with real faults (request interception).**

## 2026-12-16 22:50 UTC: backlog item "a real web app with real faults" [continuous run 47]

* App: Datasette 0.65.7 (open-source data browser, `pip install datasette==0.65.7`, served on 127.0.0.1, no network),
  database from `python agentsim/realapp/make_db.py runs/realapp/data.db` (staff, products, 240 orders; fixed seed; re-run
  gives an identical dump).
* `agentsim/realapp/record_real.js`: agent goals filter orders (column + value + Apply, maybe next page, open a row), sort
  products (at 512 px Datasette uses its phone layout and hides column headers, so sorting is "Sort by" + Apply), facet orders
  (suggested facet, a value, maybe next page), run SQL (CodeMirror editor + Run SQL). Faults switched on silently at step
  6-15: `request_hangs` (page requests never answered), `server_error` (500), `slow_then_error` (2.5 s then 500),
  `dead_clicks` (script blocks clicks outside the nav), `blocking_modal` (injected popup, dead Close), `bounce_back` (302 to the
  previous page). Stuck behaviour: retry 35%, wait, scroll, Back, Escape, Close, home; gives up after 6-12 steps.
* First 10 sessions checked by eye (screenshots tiled): fixed two problems before recording: sort headers are off-screen in the
  phone layout, and a failed task restarted from the wrong page (tasks now start from home). After that: 0 failed actions in
  4 normal sessions, every trap session labelled.
* Recording: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_real47 --clean 120 --trap 120 --seed 47 --workers 8`.
  **Problem:** all 20 `request_hangs` sessions lost 6+ screenshots (Playwright's screenshot waits for the pending page load,
  which never ends), so `to_npz.py` refused them. Fixed by taking screenshots through the DevTools protocol, and re-recorded
  only those 20 with `--only 120,126,...,234` (same seeds). The other 220 sessions were taken with the old screenshot call
  (same viewport, same pixels expected; not checked pixel by pixel). `to_npz.py`, PNGs deleted. `runs/` 2.4 GB.
* `PYTHONPATH=.:agentsim python agentsim/real_score.py reports/agent-real-app runs/agent_npz_real47 runs/agent_raw_real47`
  (warm-up first 30 normal sessions, 90 normal test sessions, 120 trap sessions; nothing changed for this app):
  default detector 99% of stuck periods (request_hangs 100, server_error 100, slow_then_error 100, dead_clicks 100,
  blocking_modal 95, bounce_back 100), precision 95%, **0.08 false alarms per 100 steps**, median delay 2. Run-44 version
  100% / 0.19. Rule 4 off: 98% / 0.08, delay 3. Rule 4 ("did not lead anywhere expected") raises the first alarm in 91 of
  the catches. **Caveat:** our scripted agent is predictable when stuck; this measures the faults, not real AI agents.
* Reviewer: re-ran `real_score.py` into a separate folder: identical. `make_db.py` re-run: identical database dump.
* **Next: a less predictable "persistent" stuck agent on the real app.**

## 2026-12-17 00:50 UTC: backlog item "a less predictable agent on the real app" [continuous run 48]

* `record_real.js --style persistent`: when stuck the agent picks (10%) the failed action again, (10%) wait/scroll, else one of:
  type the goal's address (`/data/orders?city=Oslo`, `/data/products?_sort=price`, `/data?sql=...`), reload, home, the `data`
  crumb, another table's address, re-type the filter or the SQL; never the same alternative twice in a row. Normal sessions
  take an 8%-per-step detour: reload, re-type the current address, or visit another page and come back by address (normal
  test data: 140 reloads, 323 typed addresses). Default style unchanged (run 47 re-scored: identical).
* Bug found in the trial: one `request_hangs` session froze (a page check waited for the never-ending load). Every page check
  now has a 1.5 s limit (`within`). Trial of 10 sessions after that: 0 failed actions outside stuck periods, all 6 traps labelled.
* Recording: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realp48 --clean 120 --trap 120 --seed 48 --workers 8 --style persistent`
  (~25 min), `to_npz.py`, PNGs deleted. All 120 trap sessions labelled. `runs/` 2.5 GB.
* `PYTHONPATH=.:agentsim python agentsim/real_score.py reports/agent-real-app-persistent runs/agent_npz_realp48 runs/agent_raw_realp48`
  (the report title still says "run 47": same script):
  default detector **92%** of stuck periods (hangs 100, 500 100, slow 500 100, **dead clicks 75, popup 80**, bounce 100),
  precision 94%, **0.22 false alarms per 100 steps**, delay 3 (run 47 agent: 99%, 0.08, 2). Run-44 version 97% / 0.69. Rule 4
  off 91% / 0.22. First alarms now mostly "screen unchanged" (73 of the catches) instead of rule 4 (91 in run 47).
* `PYTHONPATH=.:agentsim python agentsim/lost_catches.py reports/agent-real-app-persistent/lost_catches.json "real app persistent seed 48=runs/agent_npz_realp48:runs/agent_raw_realp48"`:
  run-45 `fine_cells` loses 4 popup sessions and 1 dead-clicks session that the run-44 version caught; in all, the stuck agent
  types into the filter under the popup, reloads or types addresses, so the screen keeps changing. **UNVERIFIED realism:**
  Playwright's `fill` types into a field under the injected popup, which a person could not.
* Reviewer: re-ran `real_score.py` (seed 48 and run 47) and `lost_catches.py` into a separate folder: identical. `pytest` below.
* **Next: a "going in circles" rule (no new screen for W actions), decision rule written in the backlog.**

## 2026-12-17 02:50 UTC: backlog item "going in circles rule for busy-but-stuck agents" [continuous run 49]

* Decision data recorded first: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realp49 --clean 120 --trap 120 --seed 49 --workers 8 --style persistent`,
  `to_npz.py`, PNGs deleted; all 120 trap sessions labelled. `runs/` 2.6 GB.
* `stuck_detector.py`: optional rule 5 `circles` (off by default): a step is "new" if its 16x16 hash is more than T bits
  from every earlier screen of the session (T = rule 4's warm-up threshold); alarm when none of the last W screens was new;
  W = smallest of 6/8/10/12/16 with no alarm on the warm-up sessions (none: rule off). Nothing set on test data.
* Development (`PYTHONPATH=.:agentsim python agentsim/circles.py reports/agent-circles dev_realp48 "real app persistent seed 48 (dev)=runs/agent_npz_realp48:runs/agent_raw_realp48"`):
  W = 16, T = 0; recall 92% -> 92%, false alarms 0.22 -> 0.31. Why: on warm-up sessions the longest run without a new screen
  is 4-13 steps (home and Back revisits), while during dead-clicks stuck periods the agent reaches 2-6 new screens by typing
  addresses; stuck periods end after 6-12 steps, before a 16-step window can fill.
* Old sets (`... old_sets "real app run 47=.." "site3 seed 51=.." "C varied seed 48=.." "site2 harsh dynamic=.."`): W = 16 /
  off / 10 / off; recall change +0 / +0 / +0.8 / +0 points; false alarms +0.06 / 0 / **+0.11** (0.03 to 0.22) / 0.
* **Decision test, new seed 49** (`... new_realp49 "real app persistent seed 49 (new)=runs/agent_npz_realp49:runs/agent_raw_realp49"`):
  recall 94% -> 94% (+0), false alarms 0.36 -> 0.47 (+0.11, 0.03 to 0.22). Rule (written in run 48): recall >= +4 and false
  alarms <= +0.15 here, and false alarms <= +0.1 on the old sets. **Fails both: NEGATIVE, rule 5 stays off.**
* Replication of run 48 on the new seed (`python agentsim/real_score.py reports/agent-real-app-persistent-49 runs/agent_npz_realp49 runs/agent_raw_realp49`):
  default detector 94% (dead clicks **70%**, popup 100%, bounce 95%, the rest 100%), 0.36 false alarms per 100 steps; run-44
  version 96% / 0.78. So dead clicks is the consistent weak spot; run 48's popup 80% did not repeat (100% here).
* `circles.py` has its own paired bootstrap over sessions for all-fault recall (`big_test_b.boot` only reports the 3 hard
  site traps, which the real app does not have).
* Reviewer: re-ran `circles.py` (dev, new) and `real_score.py` (seeds 48, 49) into a separate folder: identical; seed 48
  unchanged by the new code. `pytest` below.
* **Next: dead buttons with a persistent agent: count ineffective clicks over the last N clicks, not the last 5 actions.**
