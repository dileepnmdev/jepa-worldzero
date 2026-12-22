# Research log

Newest entries at the bottom. Each entry: date/time (UTC), step, what was done, results
(with the command that produced them), reviewer check, next step.


Earlier entries (setup to run 39): `docs/RESEARCH_LOG_ARCHIVE_1.md`.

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

## 2026-12-17 04:50 UTC: backlog item "dead buttons with a persistent agent" [continuous run 50]

* Decision data recorded first: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realp50 --clean 120 --trap 120 --seed 50 --workers 8 --style persistent`,
  `to_npz.py`, PNGs deleted; all 120 trap sessions labelled. `runs/` 2.7 GB (near the ~3 GB limit: next recording must free space).
* `stuck_detector.py`: optional `clicks_only` (off by default): rule 2 also fires when >= 2 of the last N CLICKS were
  ineffective (non-click actions in between ignored); N = smallest of 3/4/5 with no leave-one-out alarm on the warm-up.
* Development (`PYTHONPATH=.:agentsim python agentsim/clicks_window.py reports/agent-clicks-window dev_realp48 "real app persistent seed 48 (dev)=runs/agent_npz_realp48:runs/agent_raw_realp48"`):
  N = 3; no change at all (92%, 0.22). Why (per-step look at the 5 missed dead-clicks sessions): each has only 1-2 dead clicks
  on known buttons in its stuck period; the rest is address-bar navigation, the home link (which works) and reloads, so the
  screen shows real movement. A screen-only detector cannot tell "working around a dead button" from progress.
* Old sets (`... old_sets "real app run 47=.." "site3 seed 51=.." "C varied seed 48=.." "site2 harsh dynamic=.."`): N = 3 /
  off / off / off; no change anywhere.
* **Decision test, new seed 50** (`... new_realp50 "real app persistent seed 50 (new)=runs/agent_npz_realp50:runs/agent_raw_realp50"`):
  dead clicks 80% -> 80%, false alarms +0.00. Rule (written in run 49): dead clicks >= +10 points. **NEGATIVE, stays off.**
* Third persistent seed (`python agentsim/real_score.py reports/agent-real-app-persistent-50 runs/agent_npz_realp50 runs/agent_raw_realp50`):
  default 94% (dead clicks 80, popup 85, the rest 100), 0.56 false alarms per 100 steps; run-44 version 98% / 0.86. Over seeds
  48/49/50: default 92/94/94%, false alarms 0.22/0.36/0.56; run-44 version 97/96/98%, 0.69/0.78/0.86. The run-45 sharper rule 1
  trades popup catches (80/100/85 vs 100/100/100) for fewer false alarms on this app.
* Reviewer: re-ran `clicks_window.py` (dev, new), `real_score.py` (seed 50) and run 49's `circles.py` (unchanged by the new
  code) into a separate folder: identical. `pytest` below.
* **Next: bring the results summary up to date (runs 41-50).**

## 2026-12-17 06:50 UTC: backlog items "results summary up to date" and "is the popup loss real?" [continuous run 51]

* `docs/AGENT_STUCK_RESULTS.md`: new section "Runs 41-50" (warm-up size and dirt, the tool, site3 and the sharper rule 1,
  the real app with both agents, the three rejected rules), updated "Current best detector" and "Limits".
  `docs/STUCK_DETECTOR.md`: real-app numbers and the dead-button weak spot. Reviewer check of every number against the
  reports/log: three fixed while writing (warm-up N=10 is 87-95% in the run-41 table, not 87-96; 6 of 20 stuck gives 80-89%,
  not 80-91; practice-site hard-case range 87-100% and 75-87% on changing sites, from the `c_fine256` rows of
  `reports/agent-fine-change`).
* Popup check: `record_real.js --human-typing 1` (typing first clicks the field normally, so the popup blocks it; default
  unchanged). Re-recorded only the 20 popup sessions per seed:
  `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realp48h --clean 120 --trap 120 --seed 48 --workers 8 --style persistent --human-typing 1 --only 124,130,...,238`
  (same for 49, 50; `to_npz.py` into `runs/agent_npz_realp4Xh`). 26-30 typing attempts per seed now fail under the popup;
  all 20 sessions per seed labelled. Combined with the untouched sessions by
  `python agentsim/realapp/combine.py runs/agent_npz_realp48 runs/agent_raw_realp48 runs/agent_npz_realp48h runs/agent_raw_realp48h runs/realp48_humantyping`
  (symlinks; same for 49, 50), scored with `python agentsim/real_score.py reports/agent-real-app-humantyping/seed48 runs/realp48_humantyping/npz runs/realp48_humantyping/raw`.
* Result, popup catches, default detector seeds 48/49/50: **90 / 100 / 85%** (was 80 / 100 / 85% with Playwright `fill`);
  run-44 version 100 / 100 / 100%. All-fault 94 / 94 / 94%. So the typing artifact explains 2 of the 4 seed-48 misses and
  none of seed 50's: the loss is mostly real (the agent reloads and types addresses under the popup, which the sharper rule 1
  counts as change). Note: re-recording also changes page timing, not only the typing; 20 sessions per seed.
* Reviewer: rebuilt the seed-48 combination in a separate folder and re-scored all three: identical. `pytest` below.
  `runs/` 2.8 GB (see Housekeeping in the backlog).
* **Next: sketch what an optional "agent's stated intent" input would add (no code).**

## 2026-12-17 08:50 UTC: backlog item "what can't screens tell us?" [continuous run 52]

* `docs/INTENT_SIGNAL.md`: why the remaining real-app misses (dead buttons worked around: 70-80%; popup fought by
  reloading: 85-100% with human-like typing) need the agent's goal; what an optional per-step "intent" text could add (same
  intent for K steps; returning to an unfinished sub-goal; later, distance to the goal with a pretrained world model); risks
  (unreliable wording, formats, privacy: compare hashes of normalised text); and a test that does not leak the labels (intent
  only from the agent's own plan, never the fault state; noise fixed in advance; K from warm-up; sanity check with intents
  stripped). No numbers in this note.
* `record_real.js --intent 1`: each step's log entry gets `intent`. Plan steps map to sub-goals ("open the orders page",
  "filter orders where city is Pune" over select + type + Apply, "look at the next page of results", ...); 30% reworded
  ("go to the", "show only orders where", ...); detours "reload the page" / "go to <address>"; a stuck agent keeps its
  sub-goal and switches to another goal with p = 0.15 per step; give-up "start over from the start page". Own random stream.
* Trial, 10 sessions, seed 52, `--style persistent --human-typing 1`, with and without `--intent 1`: identical action
  sequences in 10 of 10 sessions; intents look as intended (normal sessions repeat a sub-goal for 2-3 steps; stuck sessions
  hold one for 5+ steps or switch). Trial data in the scratchpad only; no scores.
* Reviewer: numbers quoted in the note checked against `reports/agent-real-app-persistent*` and
  `reports/agent-real-app-humantyping` (dead clicks 75/70/80, popup 90/100/85). `pytest` below.
* **Next: record seed 51 with intents and test rule I1 against the decision rule in the backlog.**

## 2026-12-17 10:50 UTC: backlog item "test the optional intent input" [continuous run 53]

* Disk: deleted `runs/*_s2hd2train` (only the parked learned model of runs 37-38 used it; command in the archive, line 1151).
* Decision data: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpi51 --clean 120 --trap 120 --seed 51 --workers 8 --style persistent --human-typing 1 --intent 1`,
  `to_npz.py`, PNGs deleted; all 120 trap sessions labelled. `runs/` 2.8 GB.
* `stuck_detector.py`: rule I1: same normalised intent (lower case, spaces collapsed) for K steps; K = smallest of 4/6/8 with
  no alarm on the warm-up sessions; inactive when the warm-up has no intents. Test
  `test_intent_rule_needs_intents_and_fires_on_a_held_goal`.
* `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent "real app persistent + intents, seed 51=runs/agent_npz_realpi51:runs/agent_raw_realpi51"`:
  K = 8. Default (intent off): 92% (dead clicks 60, popup 95, bounce 100, others 100), 0.25 false alarms, delay 3.
  **Default + I1: 98%** (dead clicks **85**, popup 100), **0.25** false alarms, delay 3. 95%: all-fault +2 to +9 points, false
  alarms 0.00 to 0.00. Dead clicks +25 points (5 sessions gained, 0 lost). Intents removed: identical to default (True).
  Decision rule (written in run 52): dead clicks >= +10, false alarms <= +0.15, removed == default. **Passed: I1 adopted**
  (`intent` on by default; it only acts when actions carry intents, so all earlier numbers are unchanged).
* Checked after switching it on: `real_score.py` on seed 50 (no intents) identical to run 50; `fine_change.py` on site3
  seed 51: rows shared with run 45 identical (the file gained run 46's 5th variant, known); `intent_score.py` re-run with its
  "default" pinned to intent off: identical.
* Caveat (stays in every write-up): the scripted agent's intents are cleaner than a real agent's words; K = 8 works because
  normal sessions here never hold one intent for 8 steps.
* Reviewer: re-ran `intent_score.py` into a separate folder: identical. `pytest` 24 passed.
* **Next: stress-test I1 with much noisier intents (measurement on new recordings).**

## 2026-12-17 12:50 UTC: backlog item "how noisy can intents get?" [continuous run 54]

* `record_real.js --intent-noise high` (fixed before recording): 60% of plan steps reworded (not 30%); a stuck agent rewords
  its held goal with p = 0.5 per step ("try again: X", "X again", "X (another way)", "retry: X"); goal switch p = 0.3 (not
  0.15). Intent random stream only, so actions match the normal-noise recorder for the same seed and session.
* `stuck_detector.py`: option `intent_match` ("exact", default; "prefix3" = first 3 words, the tolerance fixed in run 53's
  backlog item). `intent_score.py` gained a 4th row "default + I1, first 3 words".
* Recording: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpn52 --clean 120 --trap 120 --seed 52 --workers 8 --style persistent --human-typing 1 --intent 1 --intent-noise high`,
  `to_npz.py`, PNGs deleted; all 120 trap sessions labelled. `runs/` 2.8 GB.
* `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent-noisy "real app persistent + noisy intents, seed 52=runs/agent_npz_realpn52:runs/agent_raw_realpn52"`:
  K = 6 (longest same intent in the warm-up is 4 steps, 7 with normal noise). Dead clicks: default 65%, exact I1 **70%**
  (1 session gained), first-3-words **75%**; all faults 92 / 93 / 94%; false alarms 0.47 in all rows; intents removed ==
  default (True). With normal noise (run 53) exact I1 gave +25 points; with high noise +5.
* Same script on run 53's data (`reports/agent-intent-prefix-on-run53`): first-3-words equals exact (dead clicks 85%, 0.25);
  the three run-53 rows are identical to run 53's report.
* Reading: the intent idea still holds (no extra false alarms anywhere), but its gain depends on recognising a reworded
  goal as the same goal. Next: a word-overlap match fixed in advance, tested on a new noisy seed.
* Reviewer: re-ran `intent_score.py` on seed 52 into a separate folder: identical. `pytest` below.

## 2026-12-17 14:50 UTC: backlog item "intent matching that survives rewording" [continuous run 55]

* `stuck_detector.py`: `intent_match="jaccard"`: lower-case, strip punctuation, drop filler words {try, again, retry,
  another, way, now, next, i, will, the, a, to, please}; consecutive intents are the same goal if their word sets overlap
  (Jaccard) >= 0.5 (`same_intent`). Candidate and decision rule were written in run 54's backlog, before this data existed.
  `intent_score.py` gained the row "default + I1, word overlap"; the "default + I1" row is now pinned to `exact`.
* Guardrails: `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent-overlap-s51 "real app persistent + intents, seed 51=runs/agent_npz_realpi51:runs/agent_raw_realpi51"`
  and the same for seed 52 into `reports/agent-intent-overlap-s52`. Seed 51: word overlap = exact (dead clicks 85%, all 98%,
  false alarms 0.25, K = 8). Seed 52: dead clicks 70% -> 80%, all 93% -> 96%, false alarms 0.47 -> 0.47, K = 6. Both pass
  (not below exact, false alarms +0.00 <= 0.1). Seed 52 was seen before the rule was chosen, so it is a guardrail only.
* Fresh data: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpn53 --clean 120 --trap 120 --seed 53 --workers 8 --style persistent --human-typing 1 --intent 1 --intent-noise high`
  (1421 s, all 120 trap sessions labelled), `python agentsim/to_npz.py runs/agent_raw_realpn53 runs/agent_npz_realpn53`,
  PNGs deleted; `runs/` 2.9 GB (nothing deleted this run; next run must free space first).
* `intent_score.py reports/agent-intent-overlap-s53 "real app persistent + noisy intents, seed 53=runs/agent_npz_realpn53:runs/agent_raw_realpn53"`:
  | | dead clicks | all | false alarms |
  |---|---|---|---|
  | default (no intents) | 75% | 92% | 0.31 |
  | exact I1 | 75% | 92% | 0.31 |
  | first 3 words | 75% | 92% | 0.31 |
  | **word overlap** | **95%** | **98%** | 0.31 |
  Word overlap also lifted blocking_modal 85 -> 90% and bounce_back 95 -> 100%. K = 6. Sanity (intents removed == default) True.
* Decision (pre-registered): dead clicks +20 points over exact (needed >= +10), false alarms +0.00 (allowed +0.15), seeds 51/52
  guardrails pass -> **adopted**: `intent_match` default is now `"jaccard"`. First-3-words rejected (no gain on seed 53).
  The bootstrap line in the report compares exact I1 with default only, so no interval for word overlap is given:
  UNVERIFIED how wide the interval is (20 dead-click sessions per fault; +20 points = 4 sessions).
* Reviewer: re-ran seed 53 scoring into the scratchpad, identical bytes; after the default change, re-ran again: the report
  is identical (old rows are pinned). New test `test_word_overlap_intent_match_treats_retries_as_the_same_goal`; pytest
  25 passed.

## 2026-12-17 16:50 UTC: backlog item "intents reworded with different words" [continuous run 56]

* `record_real.js --intent-noise paraphrase` (table fixed before recording): as `high`, plus with p = 0.3 a reworded plan
  step, and on each stuck step the restated goal, is replaced by a different-words paraphrase (2-3 per pattern, e.g. "group
  orders by city" -> "count orders per city" / "break down sales by city"; "go back to the start page" -> "head home").
  Smoke test on 6 sessions (seed 99, deleted) showed paraphrases in the log. Intent random stream only; actions unchanged.
* Housekeeping: deleted `runs/agent_npz_realpn52` and `runs/agent_raw_realpn52` (run 54/55 reports committed; those rows
  can no longer be re-run without re-recording with the run-54 command).
* `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpp54 --clean 120 --trap 120 --seed 54 --workers 8 --style persistent --human-typing 1 --intent 1 --intent-noise paraphrase`
  (1422 s, 0 unlabelled trap sessions), `to_npz.py`, PNGs deleted; `runs/` 2.9 GB.
* `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent-paraphrase "real app persistent + paraphrased intents, seed 54=runs/agent_npz_realpp54:runs/agent_raw_realpp54"`:
  | | dead clicks | all | false alarms |
  |---|---|---|---|
  | default (no intents) | 50% | 90% | 0.31 |
  | exact I1 | 50% | 90% | 0.31 |
  | first 3 words | 55% | 91% | 0.31 |
  | **word overlap (default since run 55)** | **75%** | **96%** | 0.33 |
  Word overlap also lifted blocking_modal 90 -> 100%. K = 6; sanity True.
* Reading: the pre-registered trigger (word overlap below default + 10 on dead clicks) did not fire (+25). Gain is smaller
  than on seed 53 (+20 over a 75% base there; here the base is lower). False alarms +0.02 (no interval computed for this
  row: UNVERIFIED whether it is noise). Our paraphrases still keep the key noun (city, status, query text), which may be
  kinder than a real agent.
* Reviewer: re-ran the scoring into the scratchpad, identical bytes. pytest 25 passed.

## 2026-12-17 18:50 UTC: backlog item "catch paraphrases that share few words" [continuous run 57]

* Candidate (written in run 56's backlog): `intent_match="jaccard_tri"` = word overlap >= 0.5 OR character 3-gram Jaccard
  >= 0.4 on the filler-stripped text (`stuck_detector.trigrams`). New `intent_score.py` row; new unit test.
* Spot check before data (prints in the run transcript, re-runnable with `same_intent`): "group orders by city" vs "count
  orders per city", vs "break down sales by city", "go back to the start page" vs "head home", "sort products by price" vs
  "rank items by price": all False for both rules. Side finding: word overlap says "open the products page" == "open the
  orders page" (True; {open, products, page} vs {open, orders, page} = 2/4).
* Guardrails (`intent_score.py` into `reports/agent-intent-tri-s51`, `-s53`, `-s54`): seeds 51 and 53 identical to word overlap
  (dead clicks 85% / 95%; false alarms 0.25 / 0.31). Seed 54: dead clicks 75% = 75%, false alarms 0.33 -> 0.36 (allowed +0.1).
* Fresh data: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpp55 --clean 120 --trap 120 --seed 55 --workers 8 --style persistent --human-typing 1 --intent 1 --intent-noise paraphrase`,
  0 unlabelled trap sessions, `to_npz.py`, PNGs deleted.
* `intent_score.py reports/agent-intent-tri-s55 "real app persistent + paraphrased intents, seed 55=runs/agent_npz_realpp55:runs/agent_raw_realpp55"`:
  dead clicks: no intents 55%, exact 55%, first 3 words 55%, word overlap 60%, word overlap or letter groups 60%; all faults
  91 / 91 / 91 / 92 / 92%; false alarms 0.42 for all. K = 6; sanity True.
* Decision (pre-registered): +0 over word overlap (needed +10) -> **rejected**; default stays `"jaccard"`.
* Honest reading: word overlap's gain on paraphrased notes is +25 on seed 54 but +5 on seed 55. With 20 dead-button
  sessions per seed the gain is noisy; the "paraphrase" setting is where intents help least.
* Housekeeping: deleted `runs/agent_*_realpp54` (reports committed). `runs/` 2.9 GB.
* Reviewer: re-ran seed 55 scoring into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-17 20:50 UTC: backlog item "why dead buttons get missed on the real app" [continuous run 58]

* New `agentsim/dead_miss.py`: shipped detector (default settings; warm-up = first 30 normal sessions), per dead_clicks
  session, what happened inside the labelled stuck window and how close each rule came; plus rule-I1 alarm events on
  normal sessions with word overlap vs exact matching.
* `PYTHONPATH=.:agentsim python agentsim/dead_miss.py reports/agent-dead-miss "noisy intents, seed 53=runs/agent_npz_realpn53:runs/agent_raw_realpn53" "paraphrased intents, seed 55=runs/agent_npz_realpp55:runs/agent_raw_realpp55"`:
  * Seed 53: 1 missed / 19 caught. Seed 55: 8 missed / 12 caught (same as run 57's 60%).
  * Missed sessions (seed 55, means): 10 steps, 3.2 clicks of which only 1.0 measured as "did nothing" (rule 2 needs 2),
    3.8 address-bar visits, longest unchanged screen run 1.6 (rule 1 needs 3), longest held goal 3.8 (K = 6).
  * **Label problem.** In `record_real.js` the persistent stuck agent's options include typing the goal URL into the
    address bar. Under dead_clicks (which only blocks clicks on in-page links and buttons) that page loads, so the task is
    in effect done, but the label runs on until the agent gives up. Goal-like address-bar visits (any URL other than `/`
    and the three plain table pages; a lower bound) inside the stuck window: 30 of 40 sessions. Seed 55 missed: 6 of 8
    (5 within 3 steps of the fault starting). Caught: 23 reach the goal URL; 16 of these were caught before that step, 7 only after.
  * Rule I1 alarm events on 90 normal test sessions: 0 with word overlap, 0 with exact (both seeds), so the
    "products page" == "orders page" merge (2 of 4 words) costs nothing here.
* Reading: real-app dead-button recall (runs 47-57, all style "persistent") measures partly how quickly the test agent
  stumbles on the address-bar workaround, not only the detector. The other five faults also block address-bar loads
  (route faults, or the popup re-appears on load), so they should not be affected. UNVERIFIED: this was read from the
  code, not measured. The pre-registered decisions of runs 55 and 57 were made on these labels; run 55's adoption of
  word overlap should be re-checked on corrected labels.
* Reviewer: re-ran `dead_miss.py` into the scratchpad, identical bytes; tallies recomputed from `dead_miss.json`.
  pytest 26 passed.

## 2026-12-17 22:50 UTC: backlog item "fix the dead-button labels on the real app" [continuous run 59]

* `record_real.js --goal-done 1` (default off; old recordings reproduce): if a stuck agent's address-bar navigation to
  `ep.goalUrl` succeeds and the page shows that URL with no error page and no popup (`#__modal`), the label ends at that
  step (`"ended": "goal_by_address_bar"` in meta.json), the fault is switched off and the next step starts a new task
  from `/`. `meta.json` records `goal_done`.
* Smoke test (18 trap sessions, seed 98, deleted): only dead_clicks labels ended early (2 of 3); a hand check of one session
  showed the label ending at the goal visit and a new task after it.
* Housekeeping: deleted `runs/agent_*_realpp55` (run 57/58 reports committed). `runs/` 2.8 GB before recording.
* `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg56 --clean 120 --trap 120 --seed 56 --workers 8 --style persistent --human-typing 1 --intent 1 --intent-noise high --goal-done 1`,
  0 unlabelled trap sessions, `to_npz.py`, PNGs deleted.
* Label check (inline script over meta.json, in this run's transcript): mean label length per fault, seed 53 (old labels)
  vs seed 56: dead_clicks 10.6 -> 6.5 (16 of 20 ended by the goal visit); others 10.6-11.9 both, 0 ended. So the fix touches
  only dead_clicks, as the code reading in run 58 said (now measured).
* `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent-goaldone "real app persistent + noisy intents, goal-done labels, seed 56=runs/agent_npz_realpg56:runs/agent_raw_realpg56"`:
  dead clicks: no intents 60%, exact 60%, first 3 words 65%, word overlap 60%, + letter groups 60%. All faults 90% (91%
  first 3 words); false alarms 0.14 for all. blocking_modal 80%. K = 6 exact, 8 word overlap. Sanity True.
* `dead_miss.py reports/agent-dead-miss-goaldone "...seed 56..."`: 8 missed sessions, stuck windows 5.5 steps, 2.0 clicks,
  0.6 low-effect clicks, longest unchanged run 1.1, held goal 4.5 (K = 8). Rule I1 alarm events on 90 normal sessions: 0.
* Reading: on corrected labels the intent rule gives no gain on dead buttons with noisy notes; runs 54-57's dead-click
  gains came mostly from the over-long labels. Run 55's adoption of word overlap rested on those labels; it is kept for
  now since it costs no false alarms anywhere, but its benefit is UNVERIFIED. The dead-button misses that remain are
  short (about 5 steps) with little evidence on screen.
* Reviewer: re-ran `intent_score.py` on seed 56 into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 00:50 UTC: backlog item "re-check run 53's intent result on corrected labels" [continuous run 60]

* Housekeeping: deleted `runs/agent_*_realpn53` (reports committed). `runs/` 2.8 GB before recording.
* `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg57 --clean 120 --trap 120 --seed 57 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1`
  (normal-noise notes as in run 53), 0 unlabelled trap sessions, `to_npz.py`, PNGs deleted.
* `PYTHONPATH=.:agentsim python agentsim/intent_score.py reports/agent-intent-goaldone-s57 "real app persistent + intents, goal-done labels, seed 57=runs/agent_npz_realpg57:runs/agent_raw_realpg57"`:
  | | dead clicks | popup | all | false alarms | K |
  |---|---|---|---|---|---|
  | no notes | 75% | 95% | 95% | 0.39 | - |
  | exact | 80% | 100% | 97% | 0.42 | 6 |
  | first 3 words | 80% | 100% | 97% | 0.42 | 6 |
  | word overlap (default) | 80% | 100% | 97% | 0.39 | 8 |
  Exact vs none, 95% bootstrap: all-fault recall 0 to 4 points, false alarms 0.00 to 0.08. Dead clicks +5 (1 session
  gained, 0 lost). Sanity True.
* `dead_miss.py reports/agent-dead-miss-goaldone-s57 "...seed 57..."`: 4 missed dead-click sessions, stuck windows 5.2 steps,
  0.8 low-effect clicks; rule-I1 alarm events on 90 normal sessions: word overlap 0, exact 1.
* Decision (written in run 59's backlog): word overlap within +5 of no notes on dead clicks -> the intent rule has no shown
  benefit on the real app. Kept on (no false-alarm cost on any seed). Run 53's +25 points is withdrawn in the docs.
* Reviewer: re-ran `intent_score.py` on seed 57 into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 02:50 UTC: backlog item "why popups get missed on the real app" [continuous run 61]

* `dead_miss.py` takes `--fault=NAME` (default dead_clicks; re-running the seed-57 dead-click report gives identical bytes).
* `PYTHONPATH=.:agentsim python agentsim/dead_miss.py reports/agent-popup-miss --fault=blocking_modal "noisy intents, goal-done labels, seed 56=runs/agent_npz_realpg56:runs/agent_raw_realpg56" "intents, goal-done labels, seed 57=runs/agent_npz_realpg57:runs/agent_raw_realpg57"`:
  seed 57: 0 missed / 20 caught. Seed 56: 4 missed / 16 caught. Missed (means): 9.8 steps, 3.0 clicks (1.2 on known buttons,
  0.5 low-effect), 4.2 address-bar visits, longest unchanged run 2.0, held goal 3.8 (K = 8). Caught: longest unchanged run
  4.2, 2.2 low-effect clicks.
* Step traces of two missed seed-56 sessions (inline script in this run's transcript, re-runnable with
  `dead_miss.trace`): blocked clicks (home, crumb:data) alternate with address-bar visits (incl. the goal URL, which loads
  under the popup, so `--goal-done` rightly does not end the label) and reloads; the unchanged-screen run resets at every
  visit (0) and never passes 2; rule 2 reaches 1 bad click in its window.
* Normal agent: 99 address-bar steps of 1,200 in the 30 warm-up sessions (seed 56).
* Candidate fix pre-registered in BACKLOG item 5 (address-bar destinations, `nav_dest`), with its decision rule; to be
  tested on a fresh seed 58 next run. Nothing changed in the detector this run.
* Reviewer: re-ran the popup report into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 04:50 UTC: backlog item "address-bar destinations" (pre-registered in run 61) [continuous run 62]

* `stuck_detector.py`: setting `nav_dest` (default False). Warm-up stores, per URL path (`nav_path`: query dropped), the
  screen hashes right after address-bar visits (paths with >= 3 visits); online, a visit whose screen is farther than
  `dest_T` (learned from buttons, unchanged) from all known screens for its path is a rule-4 miss tagged "address bar", so
  all address-bar misses count together (2 within 6 steps -> alarm). New `agentsim/nav_dest_score.py` (default vs
  default + nav_dest, paired bootstrap, sessions gained/lost per fault).
* Guardrails:
  * `PYTHONPATH=.:agentsim python agentsim/nav_dest_score.py reports/agent-nav-dest-guard "noisy intents, goal-done labels, seed 56=runs/agent_npz_realpg56:runs/agent_raw_realpg56" "intents, goal-done labels, seed 57=runs/agent_npz_realpg57:runs/agent_raw_realpg57"`:
    seed 56: popups 80% -> 100% (4 sessions gained, 0 lost), all 90% -> 93% (95%: 1 to 7), false alarms 0.14 -> 0.17.
    Seed 57: no recall change, false alarms 0.39 -> 0.47 (95%: 0.00 to 0.19). Both within +0.15. 5 paths learned.
  * `nav_dest_score.py reports/agent-nav-dest-sites "C=..crzf" "site2 hard=..s2hrzf" "C varied seed 48=..cwz48"` and
    `reports/agent-nav-dest-sites2 "site2 harsh dynamic=..s2hd2rzf" "site3 seed 51=..s3r51" "real app persistent seed 48=..realp48"`:
    websites identical (intervals 0 to 0); real-app seed 48 (old labels): +2 popup, +1 dead-click sessions, 0 lost.
* Fresh test: `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg58 --clean 120 --trap 120 --seed 58 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1`,
  0 unlabelled, `to_npz.py`, PNGs deleted; `runs/` 3.0 GB.
  `nav_dest_score.py reports/agent-nav-dest-s58 "intents, goal-done labels, seed 58 (fresh)=runs/agent_npz_realpg58:runs/agent_raw_realpg58"`:
  identical recall (popups 100%, dead clicks 60%, all 93%), false alarms 0.14 both, precision 91% -> 90%.
* Decision (pre-registered): needs popups +10 or all +3 on seed 58: got +0 -> **not adopted**; option stays off. The
  test had no room (default already caught every popup); the rule is harmless on every set but its benefit is UNVERIFIED.
  Not re-testing on another seed now (popup misses are 4 of 60 sessions across seeds 56-58).
* Reviewer: re-ran seed 58 scoring into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 06:50 UTC: backlog item "real-app summary on honest labels" [continuous run 63]

* New `agentsim/real_summary.py` (per seed: warm-up = first 30 normal sessions; pooled per-fault recall with bootstrap
  intervals over sessions; false alarms with an interval over normal sessions; dead-click miss details via `dead_miss.py`).
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary "seed 56 (noisy notes)=runs/agent_npz_realpg56:runs/agent_raw_realpg56" "seed 57=runs/agent_npz_realpg57:runs/agent_raw_realpg57" "seed 58=runs/agent_npz_realpg58:runs/agent_raw_realpg58"`:
  * Per seed, all faults 90 / 97 / 93%, false alarms 0.14 / 0.39 / 0.14, median delay 3 (same as runs 59, 60, 62 reports).
  * Pooled (60 sessions per fault): popups 93% (87-98%), bounce_back 100%, dead clicks 67% (55-78%), request_hangs,
    server_error, slow_then_error 100%; all 93% (91-96%). False alarms 0.22 per 100 steps (0.14-0.31), 270 normal sessions.
  * Dead clicks: 20 of 60 missed; 7 of these had no failed click inside the stuck window; mean stuck window 4.8 steps
    (missed) vs 7.1 (caught).
* Docs: real-app sections of `docs/STUCK_DETECTOR.md` and `docs/AGENT_STUCK_RESULTS.md` replaced with these numbers;
  runs 47-57 real-app numbers marked superseded; new "Runs 51-63" section.
* Next direction chosen (BACKLOG item 5): learned check trained and tested inside the same app, while item 1 stays blocked.
* Reviewer: re-ran `real_summary.py` into the scratchpad, identical bytes; per-seed numbers match the earlier per-seed
  reports. pytest below.

## 2026-12-18 08:50 UTC: backlog item "learned check inside one app", slice 1 [continuous run 64]

* New `agentsim/inapp_world.py`: same model and settings as `cross_site.py` (tiny encoder, conv predictor, 3,000 + 1,500
  steps, seed 0, quantile 0.995), trained on normal sessions 0-89 of `realp48`, `realp49`, `realp50`, `realpi51` (360
  sessions; normal sessions are unaffected by the run-58 label problem), model calibration on `realp48` normal 90-119.
  Per test seed: thresholds from normal sessions 0-29, false alarms on 30-119, recall on traps.
* `PYTHONPATH=.:agentsim python agentsim/inapp_world.py reports/agent-inapp-world runs/agent_npz_realp48:runs/agent_raw_realp48,runs/agent_npz_realp49:runs/agent_raw_realp49,runs/agent_npz_realp50:runs/agent_raw_realp50,runs/agent_npz_realpi51:runs/agent_raw_realpi51 runs/agent_npz_realpg56:runs/agent_raw_realpg56,runs/agent_npz_realpg57:runs/agent_raw_realpg57,runs/agent_npz_realpg58:runs/agent_raw_realpg58`
  (25 min). First attempt crashed early on `common.table` (practice-site fault names) and was restarted; the second run
  printed per-fault recall only for faults the practice sites share, so per-fault recall was added (via `per_session`) and
  the script re-run: totals and false alarms identical to the second run (deterministic).
  * Next-screen error on held-out normal sessions: 0.028-0.029 vs 0.061-0.063 for copying the last screen (all 3 seeds).
  * Detection (screen only / + actions), seeds 56, 57, 58: all 44/52%, 51/54%, 82/88%; dead clicks 5/30%, 10/15%, 15/50%;
    popups 35%, 80%, 75%; bounce_back 10-15%, 5-10%, 100%; hangs 20-35%, 20%, 100%; server errors 100%; slow errors 90-100%.
    False alarms 0.36/0.72, 0.36/0.53, 1.22/1.25 per 100 steps. Median delay 1.
  * Shipped detector on the same seeds (run 63): 90 / 97 / 93%, false alarms 0.14 / 0.39 / 0.14.
* Reading: inside one app the model does predict (unlike across websites), but its alarms are noisier and it misses most
  "nothing happens" faults. Its own false alarms already exceed the +0.15 bound planned for an OR test, so that test was
  not run (it cannot pass). Recorded as negative; next direction: a second real app with a different structure.
* Reviewer: the final run reproduced the previous run's totals and false alarms exactly. pytest 26 passed.

## 2026-12-18 10:50 UTC: backlog item "a second real app with a different structure", slice 1 [continuous run 65]

* TiddlyWiki 5.4.1 (npm, BSD licence) installed under `runs/realapp2` (git-ignored); setup line added to
  `docs/RESEARCH_PLAN.md`. New `agentsim/realapp2/make_wiki.py` writes 48 sample notes (cities, products, projects; tags).
  Served with `npx tiddlywiki wiki --listen port=8960`.
* Probe (scratchpad script, not committed): at 512x512 the sidebar sits above the notes; selectors found for search,
  search results, "new tiddler", edit/confirm buttons, tag input; saving is a PUT to `/recipes/default/tiddlers/<title>`;
  every page also PUTs `$:/StoryList` (the recorder answers those locally so parallel sessions don't disturb each other).
  The edit frame holds 1 textarea and 1 iframe.
* New draft `agentsim/realapp2/record_tw.js`: goals open-by-search, create note, tag note, open-most-recent; faults
  dead_clicks, blocking_modal, save_error (PUT -> 500), save_hangs (PUT never answered), bounce_close (opened note closes
  after 0.5 s); persistent stuck behaviour; labels end when the goal is reached by any route (honest from the start).
* Smoke tests (scratchpad, deleted; `--clean 2 --trap 10 --seed 99` then, after fixes, `--clean 4 --trap 10 --seed 98`):
  every trap session got a stuck label, but normal sessions still had 3-8 failed steps each (note body typing, save
  check, "Recent" tab click), and 3 trap labels ended after 4-6 steps because the goal check passes when the note is
  already open. **The recorder is not ready; no recording was made and no numbers are reported.** Causes and the fix
  order are in BACKLOG item 5 (slice 2).
* Reviewer: nothing to re-run (no result numbers). pytest 26 passed. The wiki server was stopped.

## 2026-12-18 12:50 UTC: backlog item "a second real app", slice 2 [continuous run 66]

* Probe (scratchpad `tw_probe2.js`, not committed): the note text box is a textarea inside an iframe; a save is a PUT
  answered (204) about 0.1 s after "confirm"; nothing covers the Recent tab once the search box is closed.
* `record_tw.js` fixes: body typed via `frameLocator("iframe")`; the local reply to `$:/StoryList` PUTs now carries an
  Etag (without it TiddlyWiki's save queue stalled, so later saves never went out: the main cause of failed "confirm"
  checks, found by logging `st.saved`); sidebar checks use visible links only; goal targets are notes not already open;
  a goal cannot count as reached while the popup is showing; failed steps log their error text.
* Smoke tests (scratchpad, deleted): seed 97 (14 sessions) still failed on save checks; after the Etag fix, seed 97 (3 normal
  sessions) 1 failed step; seed 96 (14 sessions): normal sessions 0-1 failed steps, all trap sessions labelled.
* Recording: `python agentsim/realapp2/make_wiki.py runs/realapp2/wiki`, server `(cd runs/realapp2 && npx tiddlywiki wiki --listen port=8960)`,
  `node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw66 --clean 120 --trap 120 --seed 66 --workers 8`,
  `to_npz.py`, PNGs deleted. 3 of 120 trap sessions without a stuck label (117 used). Normal sessions: 0.95 failed steps
  on average, max 5, 49 of 120 with none. Mean label length 9.9-10.7 steps per fault; ended by reaching the goal:
  dead_clicks 6, save_error 3, save_hangs 3 (inline script over meta.json, in this run's transcript).
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-tiddlywiki "TiddlyWiki seed 66=runs/agent_npz_tw66:runs/agent_raw_tw66"`:
  all 97% (93-99%), popups 92% (79-100%), bounce_close 100% (21 sessions), dead clicks 96%, save_error 96%, save_hangs 100%;
  false alarms 0.78 per 100 steps (0.47-1.11), precision 49%, median delay 0.
* False-alarm diagnosis (inline script, saved output in this run's transcript): on 90 normal test sessions, alarm events by
  first reason: rule 4 destination 11, same action repeated 10, screen unchanged 6, clicks did nothing 1, back-and-forth 1;
  by action: Escape 13, search-result click 9. Rule I1 inactive (K = None).
* UNVERIFIED: why precision is only 49% (alarms in trap sessions outside the stuck stretch); likely the same false-alarm
  causes before the fault starts, not checked.
* Housekeeping: deleted `runs/agent_*_realp4{8,9}h`, `runs/agent_*_realp50h` and the `realp4*_humantyping` links (no script
  or test uses them; run-51 reports are committed). `runs/` 3.2 GB.
* Reviewer: re-ran `real_summary.py` on seed 66 into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 14:50 UTC: backlog item "fewer false alarms on the second app" (pre-registered in run 66) [continuous run 67]

* `stuck_detector.py`: settings `dest_consistent` (rule 4 keeps only buttons whose median leave-one-out destination
  distance <= `dest_T`) and `repeat_learned` (action keys that repeat rep_k times within rep_w steps in a warm-up session are
  exempt from rule 3), both default off. Settings comments tidied. New `agentsim/fa_fix_score.py` (default, each, both;
  paired bootstrap vs default).
* Housekeeping: deleted `runs/agent_*_real47`, `runs/agent_*_s2rzf`, `runs/agent_*_erzf` (reports committed). `runs/` 3.2 GB.
* Guardrails, `PYTHONPATH=.:agentsim python agentsim/fa_fix_score.py reports/agent-fa-fix-guard-real "Datasette seed 56=..realpg56" "... 57" "... 58"`
  and `reports/agent-fa-fix-guard-sites "C=..crzf" "site2 hard=..s2hrzf" "C varied seed 48=..cwz48" "site2 harsh dynamic=..s2hd2rzf" "site3 seed 51=..s3r51"`:
  every variant identical to default on all eight sets (site3: dest_consistent drops 3 of 38 rule-4 buttons, repeat_learned
  exempts 2 keys, no effect on results).
* Fresh data: wiki rebuilt (`make_wiki.py`), server started fresh, `node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw67 --clean 120 --trap 120 --seed 67 --workers 8`,
  8 trap sessions unlabelled (112 used), `to_npz.py`, PNGs deleted.
* `fa_fix_score.py reports/agent-fa-fix-tw67 "TiddlyWiki seed 67 (fresh)=runs/agent_npz_tw67:runs/agent_raw_tw67" "TiddlyWiki seed 66 (seen in run 66)=runs/agent_npz_tw66:runs/agent_raw_tw66"`:
  seed 67: default 96% caught, precision 42%, **false alarms 5.86** per 100 steps; dest_consistent identical; repeat_learned
  and both 5.97 (95%: +0.03 to +0.22). Seed 66: all variants identical (0.78).
* Decision (pre-registered): no variant lowers false alarms by >= 0.3 -> **both rejected**, options stay off.
* Why seed 67 differs (inline scripts in this run's transcript): normal-session agent behaviour is the same (0.95 vs 0.97
  failed steps per session; same causes). False-alarm events on 90 normal sessions: seed 66 28 (rule 4: 11), seed 67 211
  (rule 4: 191; search-result 122, confirm 29, new-tiddler 22, tab-recent 15). Rule-4 events by thirds of the test
  sessions: seed 66 0 / 0 / 11; seed 67 49 / 76 / 66. `dest_T` 32 vs 39. Reading: sessions share one wiki server and
  keep adding notes, so the sidebar content drifts away from the warm-up screens; seed 66's server had been running
  since the smoke tests (its files were rebuilt under a running server, which keeps its content in memory), so its
  starting content differed. UNVERIFIED: the drift explanation is inferred from the timing pattern, not measured on the
  screens; BACKLOG item 5 measures it.
* Reviewer: re-ran the seed-67/66 scoring into the scratchpad, identical bytes. pytest 26 passed. Wiki server stopped.

## 2026-12-18 16:50 UTC: backlog item "rule 4 and an app whose content changes over time" + pre-registered dest_online [continuous run 68]

* New `agentsim/drift_check.py` (default vs rule 4 off; warm-up spread over the recording; distance of test click screens to
  the nearest learned destination by thirds of the recording; normal sessions are numbered in recording order).
* `PYTHONPATH=.:agentsim python agentsim/drift_check.py reports/agent-drift-tw "TiddlyWiki seed 67=runs/agent_npz_tw67:runs/agent_raw_tw67" "TiddlyWiki seed 66=runs/agent_npz_tw66:runs/agent_raw_tw66"`
  and `reports/agent-drift-datasette "Datasette seed 57=..realpg57" "Datasette seed 58=..realpg58"`:
  * TW 67: default 96% / 5.86 false alarms; rule 4 off 94% / 0.69; spread warm-up 94% / 0.83. Distance by thirds 46 / 63 / 71
    bits (dest_T 39), share above dest_T 0.68 / 1.0 / 1.0.
  * TW 66: default 97% / 0.78; rule 4 off 95% / 0.47; spread 97% / 0.64. Distance 11 / 12 / 23 (dest_T 32).
  * Datasette 57 / 58: distance 0 in every third; rule 4 off loses 3 / 1 points of recall, same false alarms.
* Pre-registered (BACKLOG, committed before testing) `dest_online`: after a clean click (no alarm, screen changed) on a
  rule-4 button, add its screen to that button's destinations (newest 200). Added as a `fa_fix_score.py` row.
* Guardrails (`fa_fix_score.py reports/agent-dest-online-guard-real ...realpg56/57/58` and `reports/agent-dest-online-guard-sites`
  C, site2 hard, C varied 48, site2 harsh dynamic, site3 51): dest_online all-fault recall 90->88, 97->94, 93->92 (Datasette);
  98->90, 98->88, 83->72, 87->82, 97->96 (sites); false alarms equal or lower. Mostly bounce_back losses (C 90->60%,
  site2 hard 95->55%).
* Fresh: wiki rebuilt, fresh server, `node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw68 --clean 120 --trap 120 --seed 68 --workers 8`
  (2 unlabelled trap sessions), `to_npz.py`, PNGs deleted. `fa_fix_score.py reports/agent-dest-online-tw68 "TiddlyWiki seed 68 (fresh)=..tw68"`:
  default 100% caught, precision 50%, false alarms 0.83; dest_online 100%, 0.72 (95%: -0.31 to +0.08); other variants 0.83.
  `drift_check.py reports/agent-drift-tw68`: rule 4 off 0.64, spread 0.72; distance 25 / 28 / 37 (dest_T 49), share above
  0.09 / 0.08 / 0.08.
* Decision (pre-registered): dest_online fails both parts (guardrail recall drops up to 11 points; seed 68 false alarms
  -13%, needed -50%) -> **rejected**, stays off.
* Reading: seed 67 looks like an outlier among three TiddlyWiki recordings (0.78 / 5.86 / 0.83). Rule 4's sensitivity to
  drift depends on how tight the warm-up threshold happens to be (39 bits vs drift of 46+ in seed 67). Why seed 67
  drifted so much from the start is UNVERIFIED (next backlog item).
* Housekeeping: deleted `runs/agent_*_tw66` (reports committed). `runs/` 3.2 GB. Wiki server stopped.
* Reviewer: re-ran the seed-68 scoring into the scratchpad, identical bytes. pytest 26 passed.

## 2026-12-18 — Run 69 (continuous): why TiddlyWiki seed 67 drifted — recorder artefact, fixed

* WORKER. Backlog item 5 (diagnosis, no rule changes). New `agentsim/drift_frames.py`: contact sheets of the screen after a
  progressed `search-result` click, early (normal sessions 0-29) vs late (90-119):
  `PYTHONPATH=.:agentsim python agentsim/drift_frames.py reports/agent-drift-tw search-result "tw67=runs/agent_npz_tw67:runs/agent_raw_tw67" "tw68=runs/agent_npz_tw68:runs/agent_raw_tw68"`.
  Looking at them: the late screens are covered at the bottom by many red "Draft of 'New Tiddler N'" chips.
* Measured (`drift_frames.py --red BUTTON "name=npz:raw"`, share of screen that is pure red, after progressed clicks, normal
  sessions by thirds 0-39 / 40-79 / 80-119): seed 67 search-result 1.85 / 9.16 / 13.58%, seed 68 1.91 / 5.41 / 9.47%;
  same pattern for confirm, new-tiddler and tab-recent buttons. Matches the rule-4 distance growth of run 68 (seed 67
  grew more).
* Cause: `record_tw.js` passed draft saves ("Draft of ...") through to the one wiki server that all sessions share, so
  every edit a session abandoned (trap sessions giving up, sessions ending mid-edit) stayed on the server and appeared in
  every later session. A real user does not inherit 100+ strangers' drafts: **recorder artefact.**
  (Seed 67's wiki also started with 48 leftover drafts if it was not rebuilt: UNVERIFIED, the seed-67 wiki is gone.)
* Fix: draft PUTs are answered locally with an Etag and draft DELETEs with 204 (like `$:/StoryList` since run 66).
  Smoke test (16 sessions, scratchpad): 0 drafts on the server, notes still save (normal sessions' confirm clicks all
  progressed).
* Fresh recording with the fix: wiki rebuilt, fresh server,
  `node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw69 --clean 120 --trap 120 --seed 69 --workers 8`
  (3 unlabelled trap sessions), `to_npz.py`, PNGs deleted; 0 drafts on the server afterwards.
  `drift_frames.py --red`: 0.0 / 0.0 / 0.0% for search-result and confirm. Sheet `reports/agent-drift-tw/tw69_search-result.png`.
  `PYTHONPATH=.:agentsim python agentsim/drift_check.py reports/agent-drift-tw69 "TiddlyWiki seed 69 (drafts kept per session)=runs/agent_npz_tw69:runs/agent_raw_tw69"`:
  default 97% caught (dead clicks 88%, save_hangs 96%, others 100%), precision 86%, **0.50 false alarms per 100 steps**;
  rule 4 off 96% / 0.33; spread warm-up 97% / 0.56. Distance to learned destinations by thirds 10 / 11 / 13 bits
  (dest_T 34); share above 0.07 / 0.06 / 0.09. No drift.
* Reading: the seed-67 false alarms (5.86) and the drift of seeds 66-68 were caused by the recorder, not by TiddlyWiki.
  Runs 66-68 TiddlyWiki numbers are superseded; one clean seed is not a summary yet (next item: seeds 70-71, pooled).
* Housekeeping: deleted `runs/agent_*_realp48` and `runs/agent_*_tw67` (reports committed). `runs/` 3.0 GB. Wiki server stopped.
* REVIEWER: re-ran `drift_check.py` for seed 69 into the scratchpad: identical bytes. Red-chip numbers above are from the
  committed `--red` mode. pytest 26 passed.

## 2026-12-18 — Run 70 (continuous): honest TiddlyWiki summary on three clean recordings

* WORKER. Backlog item 5. Deleted `runs/agent_*_tw68` (recorded with the draft bug). Recorded seeds 70 and 71 with the
  fixed recorder, each with a rebuilt wiki and a fresh server (script in the scratchpad; per seed:
  `make_wiki.py runs/realapp2/wiki`, restart server, `record_tw.js --out runs/agent_raw_tw$s --clean 120 --trap 120 --seed $s --workers 8`,
  `to_npz.py`, PNGs deleted). Unlabelled trap sessions: 3 (seed 70), 5 (seed 71). Drafts on the server afterwards: 0 and 0.
  (The script's final `pkill` of the server also ended its own wrapper before it wrote its done-marker; all steps had
  finished, checked by file counts and the npz conversion lines.)
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-tw "TiddlyWiki seed 69=runs/agent_npz_tw69:runs/agent_raw_tw69" "TiddlyWiki seed 70=..tw70" "TiddlyWiki seed 71=..tw71"`
  (default detector, warm-up = first 30 normal sessions of each seed):
  * Per seed: 97% / 97% / 95% caught; precision 86 / 85 / 81%; false alarms 0.50 / 0.67 / 0.44 per 100 steps; median delay 2.
  * Pooled (349 trap sessions, 270 normal): **96% caught (94-98%)**, **0.54 false alarms per 100 steps (0.40-0.69)**.
    Popups 96% (90-100), bounce close 100%, dead clicks 88% (79-94), save error 100%, save hangs 97% (93-100).
  * Missed dead clicks: 9 of 72, all had a failed click in their stuck window; mean stuck window 2.6 steps (caught 10.2).
* Reading: on the second real app the detector is as good as on the first (Datasette run 63: 93%, 0.22 false alarms)
  with somewhat more false alarms; the remaining misses are very short stuck periods (next item).
* Housekeeping: deleted `runs/agent_*_realp49` and `*_realp50` (superseded pre-run-59 labels). `runs/` 3.0 GB.
* REVIEWER: re-ran `real_summary.py` into the scratchpad: identical bytes. pytest 26 passed.

## 2026-12-18 — Run 71 (continuous): are the remaining misses just very short stuck periods?

* WORKER. Backlog item 5. New `agentsim/window_recall.py` (+ `tests/test_window_recall.py`): per stuck label, caught or
  not (same matching and tolerance as the headline numbers), grouped by label length 1-2 / 3-4 / 5+ steps, pooled per app.
  `PYTHONPATH=.:agentsim python agentsim/window_recall.py reports/agent-window-recall "Datasette=runs/agent_npz_realpg56:runs/agent_raw_realpg56" ... realpg57, realpg58 "TiddlyWiki=runs/agent_npz_tw69:runs/agent_raw_tw69" ... tw70, tw71`.
  Its "any" column reproduces the headline numbers (Datasette 93% of 360, TiddlyWiki 96% of 349).
  * All faults, 1-2 / 3-4 / 5+ steps: Datasette 0% of 2 / 45% of 20 / **97% of 338**; TiddlyWiki 12% of 8 / 75% of 4 /
    **98% of 337**. Only dead clicks (and one bounce) have windows under 5 steps.
  * Dead clicks: Datasette 0% of 2 / 45% of 20 / 82% of 38; TiddlyWiki 12% of 8 / 67% of 3 / 98% of 61.
  * 3+ steps (pre-registered cut, counts from the json): Datasette 336 of 358 (93.9%), dead clicks 40 of 58 (69.0%);
    TiddlyWiki 334 of 341 (97.9%), dead clicks 62 of 64 (96.9%).
* Pre-registered decision: "if nearly all misses are 1-2 step windows, report 3+ as the 'really stuck' number".
  TiddlyWiki: yes (7 of 9 dead-click misses). Datasette: no (only 2 of 20 dead-click misses are 1-2 steps). So both
  numbers are reported; Datasette dead buttons stay a real weakness.
* Why the Datasette misses (3+ steps), from run 63's `reports/agent-real-summary/real_summary.json` dead-click rows
  (one-off inline average, not a committed script; UNVERIFIED beyond these means): missed 18 vs caught 40 sessions;
  failed clicks in the window 0.7 vs 2.2, clicks 1.9 vs 3.6, address-bar visits 1.4 vs 1.8, longest unchanged-screen run
  0.9 vs 2.9 steps. The missed agent hardly clicks the dead button and mostly goes around it, so the screen shows little
  sign of being stuck (consistent with runs 58-61).
* Next: a third real app of a different kind (backlog item 5), to check the detector generalises beyond two apps.
* REVIEWER: re-ran `window_recall.py` into the scratchpad: identical bytes. pytest 27 passed.

## 2026-12-19 — Run 72 (continuous): third real app, Django admin, first recording

* WORKER. Backlog item 5, slice 1. Chose Django's stock admin (django 5.2.20 from PyPI, no sign-up, own venv in
  `runs/realapp3`): a very common form-heavy admin UI, different from Datasette (read-only browser) and TiddlyWiki
  (single-page notes). New `agentsim/realapp3/make_site.py` (shop: 40 customers, 60 orders, 300 local logins
  `agent0..299` so each session is a fresh user and no session sees another's "Recent actions") and
  `agentsim/realapp3/record_dj.js` (goals: open customer via search, filter orders by status, add order, change order
  status; faults: dead_clicks, blocking_modal, save_error = 500 page, save_hangs, bounce_back; persistent agent and
  honest labels as `record_tw.js`). Setup lines added to `docs/RESEARCH_PLAN.md`.
* Probe at 512x512 (scratchpad): login, search, change page, add form, success message, filter links all work.
  Smoke test 16 sessions (seed 720, scratchpad): normal sessions 0 failed steps, all 10 trap sessions labelled; frames
  show the 500 page, the hung save, the bounce and the popup.
* Recording: site rebuilt, fresh server,
  `node agentsim/realapp3/record_dj.js --out runs/agent_raw_dj72 --clean 120 --trap 120 --seed 72 --workers 8`
  (3 unlabelled trap sessions), `to_npz.py`, PNGs deleted. Normal sessions: 30 failed steps of 3,559 (26 are the
  breadcrumb "Home" click; cause UNVERIFIED, next slice).
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-dj "Django admin seed 72=runs/agent_npz_dj72:runs/agent_raw_dj72"`:
  **97% caught (94-100%)**, precision 94%, **0.08 false alarms per 100 steps (0.00-0.19)**, median delay 2 steps.
  Popups, bounce back, save error, save hangs 100%; dead clicks 88% (75-100), 3 missed with mean stuck window 2.7 steps.
  `window_recall.py reports/agent-window-recall-dj "Django admin=..dj72"`: stuck 5+ steps 100% of 109; 3-4 steps 83%
  of 6; 1-2 steps 0% of 2.
* Reading: on a third, never-seen kind of real app, the detector works without any change. One seed only: two more
  are next before calling it a result.
* Housekeeping: deleted `runs/agent_*_realpi51` (the withdrawn run-53 intent result). `runs/` 3.1 GB. Server stopped.
* REVIEWER: re-ran `real_summary.py` into the scratchpad: identical bytes. pytest 27 passed.

## 2026-12-19 — Run 73 (continuous): Django "Home" click failures were real database errors; two clean seeds

* WORKER. Backlog item 5, slice 2. Seed 72's 26 failing "Home" clicks: 23 in one normal session (ep_0035) right after a
  save that did not progress; the server log of that recording shows 6 `500` answers, all
  `django.db.utils.OperationalError: database is locked` (6 of 485 form saves; SQLite with 8 sessions saving at once).
  The 500 debug page has no breadcrumb, so "Home" could not be clicked. **Recorder/test-site artefact**: normal sessions
  must not hit real errors.
* Fix: `make_site.py` sets SQLite `transaction_mode: "IMMEDIATE"` (Django 5.1+; takes the write lock at the start of a
  transaction, so waiting writers use the 20 s timeout instead of failing). Check: 40 normal sessions with 12 workers
  (scratchpad): 0 server errors of 103 saves, 0 failed steps of 1,454.
* Recorded seeds 73 and 74 (site rebuilt and server restarted before each; `record_dj.js --clean 120 --trap 120 --workers 8`;
  4 and 1 unlabelled trap sessions; `to_npz.py`; PNGs deleted). Server logs: 0 errors of 473 and 480 saves. Normal
  sessions: 0 failed steps of 3,583 and 3,562.
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-dj7374 "Django admin seed 73=runs/agent_npz_dj73:runs/agent_raw_dj73" "Django admin seed 74=runs/agent_npz_dj74:runs/agent_raw_dj74"`:
  per seed 95% / 95% caught, precision 98% / 98%, false alarms 0.08 / 0.19. Pooled (235 trap, 180 normal sessions):
  **95% caught (92-97%), 0.14 false alarms per 100 steps (0.06-0.22)**; popups, bounce back, save error 100%, save hangs
  98% (93-100), dead clicks 77% (65-88); 11 dead-click misses, mean stuck window 2.7 steps (caught 9.8).
  `window_recall.py reports/agent-window-recall-dj7374 "Django admin=..dj73" "Django admin=..dj74"`: all faults 1-2 steps
  0% of 9, 3-4 steps 80% of 5, 5+ steps 99% of 221.
* Reading: seed 72's 97% / 0.08 is superseded (it is close anyway). Django admin behaves like TiddlyWiki: almost all
  misses are dead-button moments of 1-2 steps.
* Housekeeping: deleted `runs/agent_*_dj72` (superseded) and the run-30s reader-retry sets `runs/agent_*_brz10`, `brz25`,
  `brz40f` (no open item uses them; commands in `RESEARCH_LOG_ARCHIVE_1.md`). `runs/` ~2.8 GB. Server stopped.
* REVIEWER: re-ran `real_summary.py` into the scratchpad: identical bytes. pytest 27 passed.

## 2026-12-19 — Run 74 (continuous): third clean Django seed and a three-app table

* WORKER. Backlog item 5, last slice. Recorded seed 75 the run-73 way (now saved as `agentsim/realapp3/record_seeds.sh`;
  this run used the identical scratchpad loop before saving it): site rebuilt, fresh server,
  `record_dj.js --out runs/agent_raw_dj75 --clean 120 --trap 120 --seed 75 --workers 8`; 4 unlabelled trap sessions;
  server: 0 errors of 451 saves; normal sessions 0 failed steps of 3,587; `to_npz.py`; PNGs deleted.
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-dj "Django admin seed 73=runs/agent_npz_dj73:runs/agent_raw_dj73" "... seed 74=..dj74" "... seed 75=..dj75"`
  (overwrites the seed-72 report of run 72, which is superseded): per seed 95 / 95 / 95% caught, false alarms
  0.08 / 0.19 / 0.08. Pooled (351 trap, 270 normal sessions): **95% caught (93-97%), 0.12 false alarms per 100 steps
  (0.06-0.19)**; popups 97% (93-100), bounce back 100%, save error 100%, save hangs 99% (96-100), dead clicks 79% (69-89).
  `window_recall.py reports/agent-window-recall-dj "Django admin=..dj73" "Django admin=..dj74" "Django admin=..dj75"`:
  all faults 1-2 steps 0% of 11, 3-4 steps 80% of 10, 5+ steps **98% of 330**; dead clicks 0% of 10 / 75% of 8 / 94% of 54.
* Three-app table in `docs/AGENT_STUCK_RESULTS.md` (from the three committed `real_summary.md` and `window_recall.md`
  files): Datasette 93% / 0.22, TiddlyWiki 96% / 0.54, Django admin 95% / 0.12; stuck 5+ steps 97 / 98 / 98%.
* Next: whether the warm-up must match the app's look (Django dark mode), backlog item 5.
* REVIEWER: re-ran `window_recall.py` for seeds 73-75 into the scratchpad: identical bytes (`real_summary.py` was
  re-checked for 73-74 in run 73; the 75 per-seed row is new and not separately re-run: UNVERIFIED beyond the pooled
  agreement of both scripts on 351 sessions). pytest 27 passed. `runs/` 3.0 GB. Server stopped.

## 2026-12-19 — Run 75 (continuous): does the warm-up have to match the app's look? Yes (dark mode)

* WORKER. Backlog item 5. `record_dj.js --theme dark` (browser asks for dark mode; Django admin follows it by default;
  `THEME=dark bash agentsim/realapp3/record_seeds.sh 76`). Smoke test (4 sessions, scratchpad): screens render dark.
* Pre-registered in BACKLOG and committed before recording (commit "Run 75 (interim)"): a real limit if light-73 warm-up
  / dark-76 test false alarms are more than 2x the dark/dark row, or caught drops more than 5 points.
* Seed 76 (dark): 2 unlabelled trap sessions; server 0 errors of 448 saves; normal sessions 0 failed steps of 3,553.
* New `agentsim/look_shift.py` (warm up on one recording's first 30 normal sessions, test on another's trap sessions and
  normal sessions 30+; also counts which rule raised alarm steps in normal sessions). Check: "73 on 73" reproduces
  seed 73's `real_summary.py` row (95%, 0.08).
  `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-shift-dj "dark 76 warm-up, dark 76 test=runs/agent_npz_dj76:runs/agent_raw_dj76=runs/agent_npz_dj76:runs/agent_raw_dj76" ...`
  (six rows, see the report):
  * dark/dark: 94% caught (90-97), precision 97%, **0.11 false alarms (0.03-0.22)**.
  * light 73 (or 74) warm-up, dark 76 test: 97% caught (93-99), precision 36%, **6.92 false alarms (6.08-7.72)**.
  * controls light/light: 73 on 73 95%, 0.08; 74 warm-up on 73 95%, 0.14 (a different recording alone changes little).
  * reverse, dark 76 warm-up, light 73 test: 96%, 7.11 (6.28-7.94).
  * Alarm steps in normal sessions, cross-look rows: all but 2 are rule 4 "clicks did not lead anywhere expected"
    (e.g. 209 after "home", 80 after "link:customers"); same-look rows: 3-8 steps in total.
* Decision (pre-registered): 63x the false alarms -> **a real limit**. Documented in `STUCK_DETECTOR.md` (re-run the
  warm-up when the look changes) and `AGENT_STUCK_RESULTS.md`. Next: a pre-registered look-change guard for rule 4.
* REVIEWER: re-ran the six-row `look_shift.py` command into the scratchpad: identical bytes. pytest 27 passed.
  `runs/` 3.1 GB. Server stopped.

## 2026-12-19 — Run 76 (continuous): per-step look-change guard for rule 4 — rejected

* WORKER. Backlog item 5. Exact design pinned and committed before any test (commit "Run 76 (interim): pin the
  look-guard design"): per screen an 8-bin grey-level histogram of the 64x64 copy; `look_T` = largest distance (L1) of a
  warm-up screen to the nearest screen of the other warm-up sessions; at test time rule 4 records no miss for a screen
  further than `look_T` from every warm-up screen. Setting `look_guard` in `stuck_detector.py` (off), `grey_hist()`,
  unit test. `look_shift.py` gained `--set=KEY=INT,...`; `fa_fix_score.py` gained a `look_guard` row and `--only=`.
* (a) `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-guard-dj --set=look_guard=1 <the six run-75 rows>`:
  light 73 (or 74) warm-up / dark 76 test **0.06 false alarms (0.00-0.14)**, caught 93% (88-97) (unguarded: 6.92, 97%);
  dark/dark 94%, 0.11 (unchanged); controls light/light unchanged (95%, 0.08 and 0.14); reverse dark 76 warm-up / light
  73 test 95%, 0.08 (unguarded 7.11). Passes (at most 0.22; caught -4 points, within 5).
* (b) `fa_fix_score.py reports/agent-look-guard-guard-real --only=default,look_guard` (Datasette 56-58, TiddlyWiki 69-71,
  Django 73-75) and `reports/agent-look-guard-guard-sites` (C, site2 hard, C varied 48, site2 harsh dynamic, site3 51):
  false alarms identical everywhere; recall lower on Datasette 56 90 -> 88% (blocking_modal 80 -> 65%), Datasette 57
  97 -> 95% (blocking_modal 100 -> 90%), practice C 98 -> 96%, site3 97 -> 96%; site2 hard, C varied, site2 harsh dynamic,
  Datasette 58, all TiddlyWiki and Django seeds identical. Fails ("identical or better").
* Decision (pre-registered): **rejected**, `look_guard` stays off. Reading: the injected popup covers the page with a
  dark overlay, so the screen's brightness make-up changes like a theme change; the guard then mutes rule 4 during
  exactly the popup periods. Next candidate: decide the look once per session from its first screens (a theme lasts the
  whole session, a popup does not), pre-registered in BACKLOG item 5.
* REVIEWER: re-ran the guarded `look_shift.py` rows into the scratchpad: identical bytes; re-ran `fa_fix_score.py` for
  Datasette 56: same two rows. pytest 28 passed.

## 2026-12-19 — Run 77 (continuous): look check once per session — adopted

* WORKER. Backlog item 5, as pre-registered and committed in run 76 (commit "Run 76: per-step look guard ... rejected").
  Setting `look_session` in `stuck_detector.py`: reuses run 76's grey-level histograms and `look_T`; on screens 0-2 of a
  session records whether each is further than `look_T` from every warm-up screen; if all 3 are, rule 4 is off from step
  3 to the end of the session. `fa_fix_score.py` row `look_session`. Unit test `test_look_session_turns_rule4_off_only_for_a_different_look`.
* (a) `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-session-dj --set=look_session=1 <the six run-75 rows>`:
  light 73 (or 74) warm-up / dark 76 test **0.06 false alarms (0.00-0.14)**, caught 93% (88-97), precision 99%
  (unguarded 6.92, 97%, 36%); reverse 0.08 (unguarded 7.11); dark/dark 0.11 and light/light controls 0.08 / 0.14
  unchanged. Passes (at most 0.22; caught -4 points vs the unguarded row).
* (b) `fa_fix_score.py reports/agent-look-session-guard-real --only=default,look_session` (Datasette 56-58, TiddlyWiki
  69-71, Django 73-75) and `reports/agent-look-session-guard-sites` (C, site2 hard, C varied 48, site2 harsh dynamic,
  site3 51): the `look_session` row equals the default row in every column on all 14 sets. Passes.
* Decision (pre-registered): **adopted**, `look_session` on by default. Docs updated (`STUCK_DETECTOR.md`,
  `AGENT_STUCK_RESULTS.md`).
* REVIEWER: with the new default and no `--set`, re-ran the six `look_shift.py` rows into the scratchpad: all rows identical
  to the report (title line differs only). pytest 29 passed.

## 2026-12-19 — Run 78 (continuous): browser zoom after warm-up — a small real limit

* WORKER. Backlog item 5. Pre-registered and committed before recording (commit "Run 78 (interim): pre-register the zoom
  test"). `record_dj.js --zoom Z` (an init script sets CSS zoom on every page; frames stay 512x512);
  `record_seeds.sh` takes `ZOOM=`. Smoke test 11 sessions at 1.25 (scratchpad): normal sessions 0 failed steps, all 5 trap
  sessions labelled, frames visibly zoomed. `ZOOM=1.25 bash agentsim/realapp3/record_seeds.sh 77`: 2 unlabelled trap
  sessions, server 0 errors of 434 saves, normal sessions 0 failed steps of 3,560.
* `look_shift.py` now also counts the test sessions where `look_session` turned rule 4 off.
  `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-zoom-dj "zoom 77 warm-up, zoom 77 test=..dj77=..dj77" "light 73 warm-up (zoom 1), zoom 77 test=..dj73=..dj77" "light 74 ...=..dj74=..dj77" "control: 74 warm-up, 73 test=..dj74=..dj73" "reverse: zoom 77 warm-up, 73 test=..dj77=..dj73"`:
  * zoom/zoom: 93% caught (88-97), **0.06 false alarms (0.00-0.14)**; look check on in 0 of 208 sessions.
  * zoom-1 warm-up (73 or 74), zoom-1.25 test: 93% caught (88-97), precision 97%, **0.33 (0.08-0.64)**; look check on in
    200 of 208 sessions.
  * control 74 on 73: 95%, 0.14, look check on in 0 of 206. Reverse: 96%, 0.08, on in 205 of 206.
* Where the remaining alarms come from (one-off inline check, light-73 warm-up / zoom-77 normal test sessions): all 21
  rule-4 alarm steps are in sessions where the look check stayed off, all after step 9.
* Decision (pre-registered): 5.5x the same-zoom false alarms -> **a real limit** (small in absolute terms; caught
  unchanged). Documented. Next: a look check that also compares layout (backlog item 5, pre-registered there).
* Housekeeping: deleted `runs/agent_*_v2` (Dec-08 data; regenerable). `runs/` 3.1 GB. Server stopped.
* REVIEWER: re-ran the five `look_shift.py` rows into the scratchpad: identical bytes. pytest 29 passed.

## 2026-12-19 — Run 79 (continuous): look check also compares layout — adopted

* WORKER. Backlog item 5, as pre-registered in run 78 (commit "Run 78: zoom 1.25 ..."). Setting `look_layout` in
  `stuck_detector.py`: warm-up stores the 16x16 average hashes of every warm-up session's first 3 screens; `layout_T` =
  largest distance of one of them to the nearest first-3 hash of the other warm-up sessions; at test time rule 4 is off
  for the session if all of its first 3 screens are beyond `look_T` (brightness, run 77) or all beyond `layout_T`.
  `fa_fix_score.py` row `look_layout`; unit test with a moved layout of equal brightness.
* (a) `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-layout-dj --set=look_layout=1` with eight rows
  (zoom 77 / zoom 77; dj73 and dj74 warm-up on zoom 77; dark 76 / dark 76; dj73 on dark 76; reverse dark 76 on dj73;
  control dj74 on dj73; dj73 on dj73):
  * zoom-1 warm-up, zoom-1.25 test: 93% caught (88-97), precision 99%, **0.06 false alarms (0.00-0.14)** (run 78: 0.33);
    rule 4 off in 208 of 208 sessions.
  * dark: light-73 warm-up / dark test 0.06, reverse 0.08 (as run 77); same-look rows unchanged (zoom/zoom 0.06, dark/dark
    0.11, controls 0.14 and 0.08) with rule 4 off in 0 sessions.
  Passes (at most 0.12; caught unchanged; dark rows no worse).
* (b) `fa_fix_score.py reports/agent-look-layout-guard-real --only=default,look_layout` (9 real-app seeds) and
  `reports/agent-look-layout-guard-sites` (5 practice sets): `look_layout` row equals the default row on all 14. Passes.
* Decision (pre-registered): **adopted**, on by default. Caveat written into the user guide and BACKLOG: every recorder
  starts sessions on the home page; a session starting on an unfamiliar page would have rule 4 switched off (next item).
* REVIEWER: with the new default and no `--set`, re-ran the eight rows into the scratchpad: rows identical to the report.
  pytest 30 passed.

## 2026-12-19 — Run 80 (continuous): window size after warm-up — handled one way, small effect the other

* WORKER. Backlog item 5, slice 1 (pre-registration in BACKLOG since run 79: real limit if false alarms more than 2x the
  same-size row or caught more than 5 points below it). `record_dj.js --size WxH` (`to_npz.py` already squeezes other
  sizes to square); smoke test 11 sessions at 768x512 (scratchpad): normal 0 failed steps, all 5 trap sessions labelled.
  `SIZE=768x512 bash agentsim/realapp3/record_seeds.sh 78`: 3 unlabelled trap sessions, server 0 errors of 457 saves,
  normal sessions 0 failed steps of 3,554.
* Process slip, no effect on data: I edited `record_seeds.sh` while bash was still running it, then restored it; bash
  printed two errors after the loop ("-1: command not found", "syntax error near done"). Everything in the loop had
  run (npz written, PNGs deleted); the server was stopped by hand. Rule for later runs: never edit a running script.
* `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-size-dj "768x512 warm-up, 768x512 test=..dj78=..dj78" "512x512 warm-up (73), 768x512 test=..dj73=..dj78" "... (74) ..." "control: 74 warm-up, 73 test" "reverse: 768x512 warm-up, 512x512 test (73)=..dj78=..dj73"`:
  * 768/768: 97% caught (93-99), 0.06 (0.00-0.14); rule 4 off in 0 of 207.
  * 512 warm-up (73 or 74), 768 test: **97%, 0.06** (identical); rule 4 off in 207 of 207.
  * reverse 768 warm-up, 512 test: 95% (91-98), **0.25 (0.11-0.42)** vs 0.08 for 73/73; rule 4 off in 206 of 206; alarm
    steps in normal sessions: "clicks did nothing" 12 (filter 7, home 5), repeat 1, unchanged 1 (rule 2).
* Decision (pre-registered, forward direction): **not a limit**. The reverse direction is ~3x via rule 2: noted as a
  minor limit, not fixed (rule 2 is the main dead-button rule; switching it off with the look check would cost recall).
* Prepared for the next slice (not run): `record_dj.js --start random` and `START=` in `record_seeds.sh`; the
  pre-registration is in BACKLOG item 5.
* Housekeeping: deleted `runs/agent_*_brf`, `brzf` (old reader-agent sets, regenerable). `runs/` 3.1 GB.
* REVIEWER: re-ran the five `look_shift.py` rows into the scratchpad: identical bytes. pytest 30 passed.

## 2026-12-19 — Run 81 (continuous): sessions that start on random pages — no effect (with a caveat)

* WORKER. Backlog item 5 (pre-registered in run 80). `record_dj.js --start random` (written in run 80): smoke test 11
  sessions (scratchpad): normal 0 failed steps, all 5 trap sessions labelled; the first action was "Home" in 9 of 11.
  `START=random bash agentsim/realapp3/record_seeds.sh 79`: 2 unlabelled trap sessions, server 0 errors of 449 saves,
  normal sessions 0 failed steps of 3,552.
* `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-start-dj "random start warm-up, random start test=..dj79=..dj79" "home-start warm-up (73), random-start test=..dj73=..dj79" "... (74) ..." "control: 74 warm-up, 73 test" "reverse: random-start warm-up, home-start test (73)=..dj79=..dj73"`:
  * random/random: 91% caught (86-96), dead clicks 67%, **0.11 false alarms (0.00-0.25)**.
  * home-start warm-up dj73 / dj74, random-start test: 91% / 92% caught, dead clicks 67% / 71%, **0.08 / 0.19**.
  * control 74 on 73: 95%, 0.14; reverse: 95%, 0.08.
  * Rule 4 switched off by the look check: 0 sessions in every row.
* Decision (pre-registered): **not a limit** (caught within 1 point, false alarms at most 1.7x). Caveat: the agent's
  first action is almost always "Home", so the look check's first 3 screens include the familiar home page; the worst
  case (an agent that stays on an unfamiliar start page) is untested: next item, pre-registered in BACKLOG.
* Housekeeping: deleted `runs/agent_*_brz` (old reader set). `runs/` 3.1 GB. Server stopped.
* REVIEWER: re-ran the five `look_shift.py` rows into the scratchpad: identical bytes. pytest 30 passed.

## 2026-12-19 — Run 82 (continuous): agent that lingers on an unfamiliar start page — look check fine; pauses cause alarms

* WORKER. Backlog item 5 (pre-registered in run 81). `record_dj.js --linger N` (with `--start random`: the first N actions
  are waits/scrolls on the start page; goals begin after). Smoke test 11 sessions (scratchpad): 3 idle steps, then goals;
  normal 0 failed steps. `START=random LINGER=3 bash agentsim/realapp3/record_seeds.sh 80`: 1 unlabelled trap session,
  server 0 errors of 390 saves, normal sessions 0 failed steps of 3,281.
* `PYTHONPATH=.:agentsim python agentsim/look_shift.py reports/agent-look-linger-dj "linger warm-up, linger test=..dj80=..dj80" "home-start warm-up (73), linger test=..dj73=..dj80" "... (74) ..." "control: 74 warm-up, 73 test" "reverse: linger warm-up, home-start test (73)=..dj80=..dj73"`:
  * linger/linger: 93% caught (89-97), dead clicks 83%, precision 62%, **2.06 false alarms (1.64-2.50)**; rule 4 off in 0.
  * home-start warm-up dj73 / dj74, linger test: 92% / 93%, dead clicks 83% / 83%, **1.28 / 1.36**; rule 4 off in 19 / 0
    of 209 sessions.
  * control 74 on 73: 95%, 0.14. Reverse (linger warm-up, home-start test): 95%, 0.42.
* Decision (pre-registered: limit if dead clicks >10 points or caught >5 points below linger/linger, or false alarms >2x):
  **not a limit** for the look check.
* New finding (alarm reasons in normal sessions, from the report): every lingering row has "screen unchanged" 46 and
  "same action repeated" 17 alarm steps; linger/linger adds "clicks did nothing" (~70 steps; warm-up on lingering
  sessions learns smaller typical click effects: cause UNVERIFIED). An agent pausing 3 steps on a static page looks like a
  hang to rules 1 and 3. Next item (diagnosis first): deliberate pauses vs hangs.
* Housekeeping: deleted `runs/agent_*_br` (old reader set). `runs/` ~3.1 GB. Server stopped.
* REVIEWER: re-ran the five `look_shift.py` rows into the scratchpad: identical bytes. pytest 30 passed.

## 2026-12-19 — Run 83 (continuous): hangs vs harmless pauses — diagnosis

* WORKER. Backlog item 5, diagnosis only (no rule changes). New `agentsim/pause_hang.py`: for every stuck label of a
  hang-type fault (request_hangs, slow_then_error, save_hangs, infinite_spinner): length, share of wait/scroll steps,
  share of key presses (Escape/reload), steps to first alarm and its rules, whether caught by any alarm that is not only
  rule 1/3; for normal test sessions, alarm steps by rule and the 3 actions before each "screen unchanged" alarm.
  `PYTHONPATH=.:agentsim python agentsim/pause_hang.py reports/agent-pause-hang "practice C=..crzf" "site2 hard=..s2hrzf" "Datasette 56=..realpg56" "... 57" "... 58" "TiddlyWiki 69=..tw69" "Django 73=..dj73" "... 74" "... 75" "Django 80 (lingering start)=..dj80"`:
  * Idle share in hang windows: 0.05-0.09 (Datasette), 0.13-0.16 (practice, TiddlyWiki, Django); Escape/reload share
    0.04-0.28. Median steps to first alarm 1-3.
  * Caught without rules 1/3: practice C 20/20, site2 hard 19/20, Datasette request_hangs 16/20, 18/20, 19/20 and
    slow_then_error 12/20, 17/20, 19/20; TiddlyWiki save_hangs 20/24; Django save_hangs 20/21, 24/24, 21/22, 24/24.
    First alarm by rules 1/3 only: Datasette 9-16 of 20 per fault and seed; Django 0-1; practice 0-1; TiddlyWiki 8.
  * Normal sessions: Django 80 alarm steps "clicks did nothing" 69, "screen unchanged" 46, "same action repeated" 17;
    the 3 actions before a "screen unchanged" alarm were all idle in 45 of 46. Other sets: 0-15 "screen unchanged"
    steps, mostly "some idle".
* Reading: in our recordings, harmless pauses are pure idling, while the agent mostly keeps acting during hangs. That
  difference comes from how the scripted agent was written; a real agent may just wait during a hang. So any "pause
  grace" fix must be tested against a patient agent: pre-registered next item (BACKLOG 5) with three gates.
* REVIEWER: re-ran `pause_hang.py` for Datasette 56 and Django 80 into the scratchpad: both sections identical.
  pytest 30 passed.

## 2026-12-20 — Run 84 (continuous): pause grace for rules 1 and 3 — rejected

* WORKER. Backlog item 5 (pre-registered in run 83). New `StuckDetector` setting `pause_grace` (off): a run of steps
  that are all waits/scrolls needs 5 steps (not 3) before "screen unchanged" or "same action repeated" fires. New
  `record_dj.js --patience P` (when stuck, wait/scroll with probability P). `fa_fix_score.py` variant `pause_grace`.
* Recording: `PATIENCE=0.6 bash agentsim/realapp3/record_seeds.sh 81`. The first attempt crashed after 60 sessions
  (Playwright "Not attached to an active page" during a screenshot, while scoring jobs ran in parallel); deleted and
  re-recorded alone: 240 sessions, 1 unlabelled trap session, server 0 errors of 452 saves.
* Gates (`PYTHONPATH=.:agentsim python agentsim/fa_fix_score.py OUT --only=default,pause_grace ...`):
  * (a) `reports/agent-pause-grace-dj80`: false alarms 2.06 -> 0.81 (limit 1.03), recall 93% -> 93%. PASS.
  * (b) `reports/agent-pause-grace-dj81`: save_hangs 100% -> 100%; all faults 92.4% -> 89.1% (-3.4 points, 95%
    -7 to -1; limit 2): blocking_modal 92 -> 83, bounce_back 96 -> 92, dead_clicks 75 -> 71. FAIL.
  * (c) `reports/agent-pause-grace-guard-real` and `-guard-sites`: all-fault recall change 0 on 12 sets, TiddlyWiki 70
    -0.85, C varied 48 -1.67 (83.3% -> 81.7%; limit 1). False alarms equal or lower everywhere. FAIL.
* Decision: **rejected**, stays off; documented as a limit (STUCK_DETECTOR, AGENT_STUCK_RESULTS). A patient agent that
  waits through a popup or a dead page is caught later or not at all once waiting gets more time.
* Also: default detector on the patient seed 81: 92% caught, 0.11 false alarms (vs 95% on seeds 73-75).
* Next (pre-registered, BACKLOG 5): `start_grace`, grace only for a pause at the very start of a session.
* Housekeeping: deleted `runs/agent_*_dj79` (random-start set, finished). `runs/` 3.1 GB. Server stopped.
* REVIEWER: re-ran `fa_fix_score.py` for Django 80 and 81 into the scratchpad: identical tables. pytest 30 passed.

## 2026-12-20 — Run 85 (continuous): start grace — adopted

* WORKER. Backlog item 5 (pre-registered in run 84). New `StuckDetector` setting `start_grace`: like `pause_grace`, but
  only while the session has had no action other than start/wait/scroll. `fa_fix_score.py` variant `start_grace`.
* Gates (`PYTHONPATH=.:agentsim python agentsim/fa_fix_score.py OUT --only=default,start_grace ...`):
  * (a) `reports/agent-start-grace-dj`, Django 80: false alarms 2.06 -> 0.81 (limit 1.03), recall 93.28% -> 93.28%. PASS.
  * (b) same report, patient Django 81: 92.44% -> 92.44%, save_hangs 100% -> 100%, false alarms 0.11 -> 0.11. PASS.
  * (c) `reports/agent-start-grace-guard-real` (Datasette 56-58, TiddlyWiki 69-71, Django 73-75) and `-guard-sites`
    (C, site2 hard, C varied 48, site2 harsh dynamic, site3 51): recall and false alarms identical on all 14. PASS.
* Decision (pre-registered): **adopted, on by default**. Caveat: only Django 80 has start pauses, so the gain rests on
  one scripted habit; mid-session pauses remain a limit. Unit test added (pause at start: no alarm; same pause after a
  click: alarm).
* REVIEWER: with the new default, re-ran Django 80 and 81 (`--only=default`) into the scratchpad: default rows equal the
  `start_grace` rows of the report (0.81 / 0.11). pytest 31 passed.
* Next (BACKLOG 5): patient agents on Datasette and TiddlyWiki (measurement only).

## 2026-12-20 — Run 86 (continuous): patient agents on Datasette and TiddlyWiki — not a limit

* WORKER. Backlog item 5 (measurement only; limit if all-fault recall > 3 points below the app's normal seeds).
  `--patience P` added to `record_real.js` (persistent style) and `record_tw.js`, same rule as `record_dj.js`; with P = 0
  no extra random draws, so old recordings are reproducible.
* Recordings (alone, one after the other; script in the scratchpad):
  `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg86 --clean 120 --trap 120 --seed 86 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1 --patience 0.6`
  (0 unlabelled trap sessions); wiki rebuilt, fresh server,
  `node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw87 --clean 120 --trap 120 --seed 87 --workers 8 --patience 0.6`
  (4 unlabelled trap sessions); `to_npz.py`, PNGs deleted.
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-patient-ds "Datasette seed 56=..realpg56" "... 57" "... 58" "Datasette seed 86 (patient agent)=..realpg86"`
  and `reports/agent-patient-tw` (TiddlyWiki 69, 70, 71, 87):
  * Datasette 86: 93.33% caught, precision 92%, 0.19 false alarms (seeds 56-58: 90.00 / 96.67 / 93.33%; mean 93.33).
  * TiddlyWiki 87: 100% caught, precision 88%, 0.50 (seeds 69-71: 96.58 / 96.58 / 94.78%).
  * With Django 81 (run 84, 92.44% vs 94.83-94.96%): no app more than 3 points below. **Not a limit.**
* Housekeeping: deleted `runs/agent_*_dj76`, `_dj77`, `_dj78` (look tests finished). `runs/` 3.1 GB. Servers stopped.
* REVIEWER: re-scored seeds 86 and 87 with `fa_fix_score.py --only=default` (a different script): 93% / 100%, 0.19 /
  0.50, the same; per fault in `reports/agent-patient-ds/fa_fix_score_seed86.md` (dead clicks 70%) and
  `reports/agent-patient-tw/fa_fix_score_seed87.md`.
* Next (BACKLOG 5): diagnosis of missed Datasette dead clicks.

## 2026-12-20 — Run 87 (continuous): why Datasette dead clicks are missed — no detector candidate

* WORKER. Backlog item 5 (diagnosis only). New `agentsim/dead_effect.py` (and two diagnostic attributes
  `last_effect`, `last_typ` in `StuckDetector.update`, no behaviour change): every click in dead-click stuck windows and in
  normal test sessions, its measured change vs the button's typical change.
  `PYTHONPATH=.:agentsim python agentsim/dead_effect.py reports/agent-dead-effect "Datasette 56=..realpg56" "Datasette 57=..realpg57" "Datasette 58=..realpg58" "Datasette 86 (patient)=..realpg86"`:
  * Clicks in missed windows 45: unknown button 11, ratio <0.25 19, 0.5-1 3, 1-2 8, >2 4; counted bad 42%. Caught
    windows 175 clicks, 61% bad. Normal 9,022 clicks, 2% bad.
  * Missed sessions 26: 4.6 stuck steps, 1.7 clicks, 0.7 bad; 13 with 1 click, 13 with 2+ clicks but <2 bad. Caught 54:
    7.7 steps, 3.2 clicks, 2.0 bad.
  * Missed-window buttons (clicks / not counted bad): crumb:data 11/11 (never clicked in warm-up: unknown), filter-apply
    7/3 (ratio 0.67), home 7/7 (ratio 1.0-1.65), link:data 5/1, row-link 5/0, next-page 4/4 (ratio 5.0-6.4).
  * By the recorder's code, the fault does not block links inside `<nav>` (home, crumb:data), so those clicks work.
  * Looser threshold check: clicks with ratio 0.5-0.75 on normal sessions: 122 (filter-apply 67, facet-value 34,
    row-link 13, facet:status 8) vs at most 3 in missed windows. Not worth a candidate.
* Reading: the misses are short windows with one dead click; no detector candidate found. Open question: next-page
  clicks under the fault changed the screen 5-6x typical; suspected recorder race (fault script re-added on load),
  UNVERIFIED. Next item (BACKLOG 5) checks it.
* REVIEWER: re-ran `dead_effect.py` (same four seeds) into the scratchpad: identical bytes. pytest 31 passed.

## 2026-12-20 — Run 88 (continuous): next-page clicks under dead buttons; scroll-aware click check — rejected

* WORKER. Backlog item 5 (recorder check). All 7 next-page clicks inside Datasette dead-click windows (seeds 56-58)
  logged `progressed: false` with an unchanged URL (read from `runs/agent_raw_realpg5*/ep_*/meta.json`). Frames of seed 57
  session 177 steps 5-7 (scratchpad image): the browser scrolled down to the "Next page" link. So the 5-6x screen change
  is the scroll, not a slipped click; no recorder bug.
* Pre-registered (committed before testing) `click_shift`: a click whose new screen is the old one shifted vertically
  (64x64 grey, overlap >= 32 rows, mean difference <= 4/255) counts as no effect for rule 2. New `pure_shift()`.
  Check on the example: the best shift needs >230 of 256 rows (no real overlap): the scroll is more than a screen.
* `PYTHONPATH=.:agentsim python agentsim/fa_fix_score.py reports/agent-click-shift-ds --only=default,click_shift "Datasette seed 56=..realpg56" "Datasette seed 57=..realpg57" "Datasette seed 58=..realpg58" "Datasette seed 86 (patient)=..realpg86"`:
  dead clicks 60/80/60/70% -> 60/80/70/70% (pooled 67.5 -> 70.0, needed +3), all faults seed 58 93.33 -> 95.00,
  false alarms unchanged. Gate (a) FAIL; (b), (c) not run. **Rejected**, stays off; limit written into STUCK_DETECTOR.
  Which clicks made seed 58's gain: UNVERIFIED.
* Next (BACKLOG 5): fourth real app, Wagtail CMS admin.
* REVIEWER: re-ran `fa_fix_score.py --only=default,click_shift` for seed 58 into the scratchpad: rows identical to the report. pytest 31 passed.

## 2026-12-20 — Run 89 (continuous): fourth real app, Wagtail CMS admin — slice 1

* WORKER. Backlog item 5, slice 1. `python3 -m venv runs/realapp4/venv && runs/realapp4/venv/bin/pip install "wagtail==7.*"`
  (wagtail 7.4.5, Django 6.1.4; no blocked host). New `agentsim/realapp4/make_site.py` (Home, 4 sections x 10 info pages
  with title, intro, rich-text body; 300 admin logins), `record_wt.js` (from `record_dj.js`; 512x512, Wagtail's narrow
  layout; goals: open a page via explorer, find it with the search box, save a draft of a changed intro, publish via
  "More actions" -> Publish, add a page under a section; faults dead_clicks, blocking_modal, save_error, save_hangs,
  bounce_back), `record_seeds.sh`.
* Smoke tests (16 sessions each, scratchpad): (1) crash "Page.captureScreenshot: Not attached to an active page" with
  8 workers: the same error as run 84's first Django 81 attempt, so a recorder bug, not CPU load (that run's guess was
  wrong). Fix: reconnect the CDP session, else `page.screenshot`. (2) normal saves failing: page names already existed
  in a reused database (smoke artefact; real seeds rebuild the site). (3) clicks "worked" but checks ran before Wagtail's
  slower page loads: checks re-tried for up to 2.5 s (clicks, keys), success messages awaited up to 3 s. Last smoke
  test: 0 failed normal steps of 292, all 8 trap sessions labelled, 0 server errors.
* `bash agentsim/realapp4/record_seeds.sh 90`: 240 sessions (~37 min), 1 unlabelled trap session, server 0 errors of
  742 saves; normal failed steps 5 of 4,313.
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-wt90 "Wagtail seed 90=runs/agent_npz_wt90:runs/agent_raw_wt90"`:
  **98% caught (96-100)**: blocking_modal 100, bounce_back 96, dead_clicks 96, save_error 100 (23 labelled), save_hangs
  100; **precision 55%**; **0.08 false alarms per 100 steps (0.00-0.17)**; median delay 1.
* Reading: one seed only. The low precision (other apps 81-98%) means many alarms in fault sessions fall outside the
  labels; cause UNVERIFIED (next slice). Seen in frames: explorer lists sort by "Updated", so other sessions' edits
  reorder them.
* REVIEWER: re-scored seed 90 with `fa_fix_score.py --only=default` (a different script): 98%, precision 55%, 0.08,
  the same. Housekeeping: deleted `runs/agent_*_s2hdrzf` (superseded by s2hd2rzf); `runs/` 3.2 GB. pytest 31 passed.

## 2026-12-20 — Run 90 (continuous): Wagtail low precision explained — drift plus recording order

* WORKER. Backlog item 5, slice 2(a). Seed 91 recorded alongside (`bash agentsim/realapp4/record_seeds.sh 91`):
  240 sessions, 3 unlabelled trap sessions, server 0 errors of 710 saves.
* New `agentsim/off_label.py`: alarm events in fault sessions that match no label, by place, rules and action.
  `PYTHONPATH=.:agentsim python agentsim/off_label.py reports/agent-off-label "Wagtail seed 90=..wt90" "Wagtail seed 91=..wt91" "Django seed 73=..dj73"`:
  * Wagtail 90: 237 events, 106 unmatched (after last label 63 + 1, before first label 42); first-step rule: rule 4
    "clicks did not lead anywhere expected" 103; action: click on a section link 102.
  * Wagtail 91: 254 events, 134 unmatched; rule 4 133, section click 133. Django 73: 116 events, 2 unmatched.
* Inline checks (scratchpad, not committed scripts; UNVERIFIED until a script reproduces them): seed 90 section clicks
  with a rule-4 alarm: normal sessions 0/201, 0/216, 0/199 (sessions 30-119 by 30), fault sessions 45/174, 59/155,
  77/187, 72/194. Hamming distance of the section screen to the nearest of 221 warm-up section destinations: median 4
  (sessions 20-119; share > dest_T 6: 0-11%), 12-14 from session 120 on (share 63-93%). With warm-up on the last 30 normal
  sessions instead: early normal sessions get 21 alarms of 422 clicks, fault sessions still 100/329 and 135/381.
  Frames: section lists grow (19 -> 40-49 pages) and fill with new "Note" draft pages at the top.
* Reading: Wagtail's lists change as sessions add pages (shared state, normal for a CMS); the recorder ran all fault
  sessions (120-239) after all normal ones, so rule 4's drift alarms fall in fault sessions and raise recall by chance.
  Seeds 90-91 recall (98%, 95%) is therefore inflated. Why the jump is sharp at session 120: UNVERIFIED.
* `fa_fix_score.py reports/agent-wt90-dest-online --only=default,dest_online "Wagtail seed 90=..wt90"`: dest_online
  (rejected in run 68) 94% caught (-8 to -1 points), precision 96%, 0.11 false alarms. Informative only.
* `real_summary.py reports/agent-real-summary-wt` (seeds 90, 91): 98% / 95% caught, precision 55% / 47%, false alarms
  0.08 / 0.83.
* Fix started: `record_wt.js --order interleave` (30 warm-up sessions first, then normal and fault sessions spread
  evenly; checked with a dry run of the ordering: 240 distinct jobs), `record_seeds.sh` passes `ORDER`.
* REVIEWER: re-ran `off_label.py` for seed 90 into the scratchpad: section identical. pytest 31 passed. Seed 92 (interleaved) recording started at the end of this run; results go in the next entry.

## 2026-12-20 — Run 91 (continuous): fair Wagtail seed 92; drift is time-based; dest_confirm — rejected

* Run 90's seed-92 recording (started at the end of that run) died after ~6 minutes (42 sessions, no log lines):
  processes do not survive the end of a run. New rule in RESEARCH_PLAN ("Nothing left running"). Deleted and
  re-recorded inside this run: `ORDER=interleave bash agentsim/realapp4/record_seeds.sh 92`: 240 sessions, 0 unlabelled
  trap sessions, server 0 errors of 744 saves (~38 min).
* WORKER. New `agentsim/dest_drift.py` (run 90's inline check as a script; counts successful section clicks only).
  `PYTHONPATH=.:agentsim python agentsim/dest_drift.py reports/agent-dest-drift "Wagtail seed 90=..wt90" "Wagtail seed 91=..wt91" "Wagtail seed 92 (interleaved)=..wt92"`:
  * Seed 90 (normal first): normal sessions median distance 4, 7-8% beyond dest_T, 0 alarms at the click; fault
    sessions 12-14, 71-92%, 34-57 alarms per 30 sessions. Seed 91: normal 3-4 (15-33%), fault 10-13 (84-89%).
  * Seed 92 (interleaved): normal 6-7 (40-55%, 11-29 alarms per 30 sessions), fault 6-7 (42-54%, 28-37). Same in both.
  * Inline checks (UNVERIFIED, not scripted): seed 90 fault sessions are far before the fault starts too (median 12
    before the first label vs 14 after) and for every fault type (median 12-13), seed 91 the same.
* Reading: the drift comes from the site changing over the recording; in seeds 90-91 only fault sessions were recorded
  late. Seeds 90-91 are not a fair test; seed 92 is.
* `real_summary.py reports/agent-real-summary-wt92 "Wagtail seed 92 (interleaved)=..wt92"`: **97% caught (93-99)**
  (blocking_modal 96, bounce_back 96, dead_clicks 92, save_error 100, save_hangs 100), **precision 71%**, **1.53 false
  alarms per 100 steps (1.11-1.97)**. `off_label.py reports/agent-off-label-wt92`: 173 events, 50 unmatched, all rule 4.
  `fa_fix_score.py reports/agent-wt92-dest-online --only=default,dest_online`: 96%, precision 95%, 0.14.
* Pre-registered (committed before testing) `dest_confirm`: an unknown destination is learned once a click from it
  within 3 steps lands on a known destination. `fa_fix_score.py --only=default,dest_confirm`:
  * (a) `reports/agent-dest-confirm-wt92`: false alarms 1.53 -> 0.03, recall 96.67 -> 95.83. PASS.
  * (b) `reports/agent-dest-confirm-guard-real` / `-guard-sites`: Datasette 90.00 -> 88.33, 96.67 -> 95.00, 93.33;
    TiddlyWiki 96.58, 96.58 -> 95.73, 94.78; Django 94.83, 94.96 -> 94.12, 94.83; C 97.50 -> 90.00; site2 hard 98.33 ->
    85.00; C varied 48 83.33 -> 71.67; site2 harsh dynamic 86.67 -> 84.17; site3 51 96.67. False alarms equal or lower.
    bounce_back: C 90 -> 60, site2 hard 95 -> 45, C varied 90 -> 65. FAIL.
  * **Rejected**. After a bounce-back the next click works, which "confirms" the wrong page (the run-68 failure).
    Documented as a limit in STUCK_DETECTOR (re-run the warm-up often, or switch rule 4 off, for such apps).
* Housekeeping: deleted `runs/agent_*_bw`, `_bz` (archived early experiments, regenerable). `runs/` 3.2G.
* REVIEWER: re-ran `real_summary.py` for seed 92 into the scratchpad: identical bytes. The dest_confirm and dest_drift
  numbers above are copied from the committed reports' json. pytest 31 passed.

## 2026-12-20 — Run 92 (continuous): Wagtail pooled (seeds 92-93) into the results summary

* WORKER. Backlog item 5. `ORDER=interleave bash agentsim/realapp4/record_seeds.sh 93` inside the run (~33 min): 240
  sessions, 0 unlabelled trap sessions; server 1 error of 734 saves: `ValidationError: slug 'note-93-105-0' is already
  in use` raised as a 500 on POST /admin/pages/add/pages/infopage/26/ (normal session 105 submitted the same new page
  twice; a real Wagtail race, not a test-setup bug).
* `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-real-summary-wt "Wagtail seed 92=..wt92" "Wagtail seed 93=..wt93"`:
  seed 92 97% / precision 71% / 1.53; seed 93 96% / 63% / 2.78. Pooled: **96% caught (93-98)**; blocking_modal 98,
  bounce_back 94, dead_clicks 90, save_error 100, save_hangs 100; **2.15 false alarms per 100 steps (1.82-2.51)**.
* `window_recall.py reports/agent-window-recall-wt "Wagtail=..wt92" "Wagtail=..wt93"`: stuck 5+ steps 98% of 235.
* `look_shift.py reports/agent-wt-rule4-off --set=destination=0` (each seed warm-up = test recording): rule 4 off 95%
  (91-98) / 95% (91-98) caught, precision 100 / 99%, false alarms 0.03 / 0.06. Seed 93 with rule 4 on (scratchpad
  `look_shift.py` run): alarm steps in normal sessions all rule 4 except 2 (section 112, page-link 61, intro 23, ...).
* Results table in AGENT_STUCK_RESULTS gets a Wagtail row and a "rule 4 off" row, with the drift explanation.
* REVIEWER: re-scored seed 93 with `fa_fix_score.py --only=default` into the scratchpad: 96%, precision 63%, 2.78 (same).
* Housekeeping: deleted `runs/agent_*_wt90` (unfair order; regenerable with `record_seeds.sh 90`). `runs/` 3.2G. pytest 31 passed.

## 2026-12-20 — Run 93 (continuous): rule 4 checks itself during warm-up — adopted

* WORKER. Backlog item 5, slice 1 (measurement). New `agentsim/miss_share.py`:
  `PYTHONPATH=.:agentsim python agentsim/miss_share.py reports/agent-miss-share "Wagtail 92=..wt92" "Wagtail 93=..wt93" "Wagtail 91 (normal first)=..wt91" "Datasette 56=..realpg56" ... "site3 51=..s3r51"` (17 recordings):
  share of known-button clicks landing on an unknown destination (steps where no other rule fires). Warm-up sessions
  16-30 scored by a detector warmed up on 1-15: Wagtail 92 13.9%, 93 17.0%, 91 5.7%; Datasette 1.1 / 1.8 / 0.3;
  TiddlyWiki 7.1 / 4.9 / 3.1; Django 0.0 x3; C 1.8, site2 hard 3.1, C varied 48 3.5, site2 harsh dynamic 5.0, site3 51
  0.9. Normal test sessions: Wagtail 18.7 / 24.0 / 12.1; others 0.0-7.3. Fault sessions 6.2-42.5; worst 10 sessions in
  a row 7.7-51.4% (faults raise it everywhere: a running window cannot separate drift from faults).
* Pre-registered (committed before testing) `dest_selfcheck`: in `warm_up`, learn from the first half, score the
  second half; share > 10% -> rule 4 off. `fa_fix_score.py --only=default,dest_selfcheck`:
  * (a) `reports/agent-dest-selfcheck-wt`: Wagtail 92 96.67 -> 95.00%, false alarms 1.528 -> 0.028; Wagtail 93 95.83 ->
    95.00%, 2.778 -> 0.056. PASS (limits -2 points, 0.50).
  * (b) `reports/agent-dest-selfcheck-guard-real` / `-guard-sites`: all 14 sets identical recall and false alarms. PASS.
  * (c) Wagtail 91: 94.87%, 0.833 both: the check does not fire (5.7%), as expected. Reported.
* Decision (pre-registered): **adopted, on by default**. Unit test: stable destinations keep rule 4; destinations that
  change half-way through warm-up switch it off. Caveat: the 10% line was set after looking at all 17 warm-up shares
  (warm-up data only, never test sessions); TiddlyWiki 69 sits at 7.1%.
* REVIEWER: with the new default, `fa_fix_score.py --only=default` on Wagtail 92 and Datasette 56 (scratchpad): rows
  equal the `dest_selfcheck` rows of the reports. Self-check shares printed from the detector match `miss_share.py`'s
  warm-up column (0.139, 0.170, 0.057, 0.011, 0.071, 0.000, 0.018). pytest (below).
* pytest first failed in `tests/test_stuck_cli.py` (CLI warm-up passes one-pass frame iterators and may have few sessions); fixed: frames are materialised and the check needs >= 2 sessions per half. Wagtail 92 re-scored after the fix: 95%, 0.03 (same). pytest 32 passed.

## 2026-12-20 — Run 94 (continuous): headline numbers re-scored; the self-check's line is noisy

* WORKER. Backlog item 5. `PYTHONPATH=.:agentsim python agentsim/real_summary.py reports/agent-headline-ds "Datasette seed 56=..realpg56" "... 57" "... 58"`,
  `-tw` (69-71), `-dj` (73-75), `-wt` ("Wagtail seed 92=..wt92" "Wagtail seed 93=..wt93"), all with the current default.
  Datasette, TiddlyWiki and Django pooled sections identical (diff) to `reports/agent-real-summary`, `-tw`, `-dj`.
  Wagtail 92-93: **95% caught (92-98)**, dead clicks 85% (75-94), **0.04 false alarms (0.00-0.10)**.
* `window_recall.py reports/agent-headline-window-{ds,tw,dj,wt}` (one app per call; the 11-recording call was killed for
  memory): stuck 5+ steps 97% / 98% / 98% / 97%. Results table now "Four real apps".
* Second item (backlog 5 after the first): new `agentsim/selfcheck_size.py`,
  `python agentsim/selfcheck_size.py reports/agent-selfcheck-size "Wagtail 92=..wt92" ... "site3 51=..s3r51"` (17
  recordings, warm-up N = 20 / 30 / 40): Wagtail 92 6.0 / 13.9 / 11.2%; Wagtail 93 11.2 / 17.0 / 15.8; Wagtail 91 9.0 /
  5.7 / 3.6; Datasette 0.0-7.3; TiddlyWiki 2.6-7.8; Django 0.0; practice 0.5-9.2 (C varied 48 9.2 at N = 20).
  Reading: the 10% line separates the apps only at N = 30 (the size it was set on); N = 20 fails, N = 40 has a 3.4-point
  gap. Limit written into STUCK_DETECTOR (use 30+ warm-up sessions). Next: average over several splits.
* REVIEWER: re-ran `real_summary.py` for Wagtail 92-93 (identical bytes) and `selfcheck_size.py` for TiddlyWiki 69 (7.1 / 7.1 / 5.6%, same) into the scratchpad. pytest 32 passed. `runs/` 3.2G.

## 2026-12-20 — Run 95 (continuous): averaged self-check — worse, not pursued

* WORKER. Backlog item 5 (measurement). `selfcheck_size.py` gains "avg" columns: clicks pooled over four splits of the
  first N warm-up sessions (learn first half / score second, reverse, learn even / score odd, reverse).
  `PYTHONPATH=.:agentsim python agentsim/selfcheck_size.py reports/agent-selfcheck-size "Wagtail 92=..wt92" ... "site3 51=..s3r51"`
  (17 recordings; ~25 min, run in the background inside this run; the plain columns equal run 94's):
  * avg N = 20 / 30 / 40: Wagtail 92 8.4 / 9.9 / 7.6%; Wagtail 93 10.3 / 11.6 / 9.5; Wagtail 91 9.1 / 7.7 / 7.4;
    Datasette 0.3-4.3; TiddlyWiki 3.1-7.9; Django 0.0; practice 1.0-6.0.
  * Gap between the lower fair Wagtail and the highest other recording: avg 1.3 / 2.0 / -0.2 points vs plain -3.2 / 6.8
    / 3.4.
* Reading: averaging is worse. The check sees drift because it learns on early sessions and judges late ones; odd/even
  splits mix early and late sessions and hide it. Not pursued. Next: first third vs last third (a wider time gap).
* REVIEWER: re-ran `selfcheck_size.py` for TiddlyWiki 70 into the scratchpad: row identical. pytest 32 passed.

## 2026-12-21 — Run 96 (continuous): thirds split closed; pretrained encoders unblocked via GitHub releases

* WORKER, part 1 (backlog item 5, last slice). `selfcheck_size.py --thirds` (learn on the first third of the first N
  warm-up sessions, score the last third), `PYTHONPATH=.:agentsim python agentsim/selfcheck_size.py --thirds
  reports/agent-selfcheck-size "Wagtail 92=..wt92" ... "site3 51=..s3r51"` → `selfcheck_thirds.md/json`:
  Wagtail 92/93 17.6/22.4% at N = 30, 15.5/26.8% at N = 40; but TiddlyWiki 69 14.7/10.7% and TiddlyWiki 70 8.0/10.0%.
  Gap at N = 30: 2.9 points (plain split: 6.8). **Line closed**; the run-93 check and its limit stay. Item 5 removed.
* WORKER, part 2 (backlog item 1). huggingface.co and download.pytorch.org still refused. timm's ImageNet weights are on
  GitHub releases (allowed): `mobilenetv3_large_100_ra-f55367f5.pth` (22 MB) and `resnet50_a1_0-14fe96d1.pth` (102 MB),
  Apache-2.0; sha256 prefixes match the file names. Ultralytics YOLO11n-cls also downloads but is AGPL: not used.
  `timm` 1.0.32 installed; new `agentsim/pretrained.py` (frozen encoder, `torch.load(weights_only=True)`, sha check);
  setup line added to RESEARCH_PLAN.
* First no-training check: new `agentsim/same_page.py`. 400 after-click screens (successful clicks, normal test
  sessions), every pair labelled same/different by the logged page address; AUC of similarity.
  `PYTHONPATH=.:agentsim python agentsim/same_page.py reports/agent-pretrained "wagtail92=runs/agent_npz_wt92:runs/agent_raw_wt92" "datasette56=runs/agent_npz_realpg56:runs/agent_raw_realpg56"`:
  * Wagtail 92: hash 0.745, MobileNetV3 0.831, ResNet50 0.835; pairs from sessions 60+ apart 0.788 / 0.884 / 0.888.
  * Datasette 56: 0.999 / 1.000 / 1.000 (too easy to tell apart).
  Reading: the photo-trained features separate Wagtail pages better than the 16x16 hash, including across the drift that
  made rule 4 false-alarm. Next (pre-registered in BACKLOG item 1): `dest_features` in rule 4.
* REVIEWER: re-ran `same_page.py` for Wagtail 92 into the scratchpad: row identical. Thirds numbers are from this run's
  committed script (not re-run separately: UNVERIFIED by a second run).

## 2026-12-21 — Run 97 (continuous): rule 4 on pretrained features — rejected by the pre-registered bar

* WORKER. Backlog item 1, slice 2. Pre-registered first (commit 367b646): setting `dest_features` (callable, default
  None) in `stuck_detector.py`: rule 4 learns and checks click destinations with frozen MobileNetV3 features (screens
  right after clicks only; 1 - cosine; same 95th-percentile threshold; run-93 self-check unchanged). `CachedFeatures`
  in `pretrained.py`; new `agentsim/dest_features_score.py` (cache in `runs/feat/`). MobileNetV3 chosen for speed (86
  vs 19 screens/s for ResNet50 here).
* `PYTHONPATH=.:agentsim python agentsim/dest_features_score.py reports/agent-dest-features "wt91=runs/agent_npz_wt91:runs/agent_raw_wt91"`
  (then wt92, wt93; ~5 min each):
  * Wagtail 91: caught 94.87 -> 94.87%, precision 47.2 -> 92.7%, false alarms 0.83 -> 0.33 (CI of difference -0.78..-0.22).
  * Wagtail 92: 95.00 -> 95.83%, 0.03 -> 0.06; median delay 3 -> 1; rule-4 buttons 0 -> 6 (self-check no longer trips).
  * Wagtail 93: 95.00 -> 95.83%, 0.06 -> 0.08; median delay 3 -> 2.
  Bar: false alarms must not rise on any of 91-93 and +1 point caught somewhere. Both fail: **not adopted**, not re-tuned.
  Guardrails not scored. Reading: the features drift less than the hash (rule 4 stays usable on Wagtail), but on the
  fair recordings the hash-based self-check already removed rule 4's false alarms, so little is left to gain.
* REVIEWER: re-ran wt92 into the scratchpad: both rows identical. pytest below.
* Next: slice 3 (frozen encoder + trained predictor, site A -> unseen site B).

## 2026-12-21 — Run 98 (continuous): frozen pretrained encoder + trained predictor across sites — no gain

* WORKER. Backlog item 1, slice 3, bars pre-registered in commit 4de1c35. New `agentsim/cross_site_pretrained.py`:
  frozen MobileNetV3 spatial map of the 256x256 screen (960x8x8), PCA to 64 channels fitted on site A training screens
  only; conv predictor (context 2) trained from scratch, 3,000 steps; everything else as `cross_site.py`.
  `PYTHONPATH=.:agentsim python agentsim/cross_site_pretrained.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site-pretrained`
  (9 min; encoding 3.7 min):
  * warm-up on B: screen only 5% all / 3% hard / 0.08 false alarms; + actions 8% / 10% / 0.50.
  * zero-shot: 87% / 87% / 7.08 (both).
  * prediction error site A 0.354 vs copy-last 0.634; site B 0.707 vs copy-last 0.465.
  Committed comparison rows (`reports/agent-cross-site`): screen-hash 70% / 67% / 0.75; tiny world model warm-up 25% /
  10% / 0.08. Bars: "step forward" needs Hard 3 > 10% with warm-up — **not met** (10%); "beats the heuristic" — **not
  met**. Reading: the predictor learned site A but is worse than "nothing changes" on site B; better features do not
  fix that. Next CPU-side test: the same with training on several sites (BACKLOG item 3 next slice).
* REVIEWER: re-ran the full script into the scratchpad: table and prediction errors identical. The comparison rows are
  the committed run-from-December numbers, not re-run this run (UNVERIFIED today).

## 2026-12-21 — Run 99 (continuous): pretrained world model trained on four sites — no gain

* WORKER. Backlog item 3 next slice (bars from run 98, commit 4de1c35). `cross_site_pretrained.py` gains `--extra`
  (every clean session of other sites joins training, predictor and PCA). `PYTHONPATH=.:agentsim python
  agentsim/cross_site_pretrained.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b
  reports/agent-cross-site-pretrained-multi --extra runs/agent_npz_c:runs/agent_raw_c --extra runs/agent_npz_d:runs/agent_raw_d --extra runs/agent_npz_e:runs/agent_raw_e`
  (270 training sessions, 12 min):
  * warm-up on B: screen only 8% all / 7% hard / 0.25 false alarms; + actions 10% / 10% / 0.33.
  * zero-shot: 92% / 93% / 6.33. Prediction error site B 0.722 vs copy-last 0.487.
  Bar (hard > 10% with warm-up): **not met**. Committed tiny-encoder rows with the same four sites
  (`reports/agent-cross-site-multi`): 23% / 13% and 33% / 23% — the pretrained features do worse.
* Next (pre-registered in BACKLOG item 1, slice 4): per-site feature normalisation from site B's warm-up sessions;
  if it fails, item 1 waits for V-JEPA 2 and the loop moves to item 2.
* REVIEWER: re-ran the full command into the scratchpad: table and prediction errors identical. Tiny-model comparison
  rows not re-run (UNVERIFIED today).

## 2026-12-21 — Run 100 (continuous): per-site feature standardisation — fails; item 1 waits for V-JEPA 2

* WORKER. Backlog item 1, slice 4 (pre-registered in commit b9cc551). `cross_site_pretrained.py --site-norm`: each
  PCA channel standardised per site (site A with its training screens' stats, site B with its 30 warm-up sessions').
  `PYTHONPATH=.:agentsim python agentsim/cross_site_pretrained.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site-pretrained-norm --site-norm`
  (8 min): warm-up on B screen only 7% all / 3% hard / 0.08; + actions 7% / 3% / 0.25; zero-shot 90% / 90% /
  7.33-7.83. Prediction error site B 1.040 vs copy-last 0.619. Bar (hard > 10%): **not met**.
* Conclusion runs 96-100: frozen ImageNet encoders (as rule-4 features, as world-model encoder, trained on 1 or 4
  sites, with per-site standardisation) never beat the tiny encoder or the screen hash across sites. Item 1 waits for
  V-JEPA 2. Next: item 2's "buttons without ids" slice (written in BACKLOG).
* REVIEWER: re-ran the command into the scratchpad: identical table and errors. pytest below.

## 2026-12-21 — Run 101 (continuous): click positions recorded; position-keyed rules miss the bar; seed 94 escapes the self-check

* WORKER. Backlog item 2, "buttons without ids". `record_wt.js` logs `xy` (element centre after scrolling it into
  view; stored on the page object so the 8 parallel sessions cannot mix) for clicks and typing. Smoke test (N=16):
  0 server errors, 307 of 328 clicks with a position. `ORDER=interleave bash agentsim/realapp4/record_seeds.sh 94`
  inside the run (~45 min): 240 sessions, 0 unlabelled trap sessions, 0 server 500s of 752 POSTs.
* Step 2, pre-registered in commit 8969444: new `agentsim/cell_keys.py` (click/type `sel` -> 64-px cell).
  `PYTHONPATH=.:agentsim python agentsim/cell_keys.py reports/agent-cell-keys "Wagtail 94=runs/agent_npz_wt94:runs/agent_raw_wt94"`:
  4,445 of 4,740 clicks have a position. By name 97.50% caught, precision 64.7%, 2.58 false alarms; by position
  94.17%, 85.1%, 0.97 (bounce_back 91.7 -> 83.3, blocking_modal 95.8 -> 91.7, save_hangs 100 -> 95.8). Caught -3.3
  points, bar -2: **misses the bar**. Not re-tuned.
* Finding: new `agentsim/fa_reasons.py`, `PYTHONPATH=.:agentsim python agentsim/fa_reasons.py reports/agent-fa-reasons "Wagtail 94=runs/agent_npz_wt94:runs/agent_raw_wt94" "Wagtail 92=runs/agent_npz_wt92:runs/agent_raw_wt92"`:
  Wagtail 94 self-check share 1.7% (rule 4 stays on), false alarms 2.58, rule 4 off 0.08; alarm reasons on normal
  sessions: rule 4 243, screen unchanged 3, repeat 1. Wagtail 92: 13.9%, rule 4 off, 0.03. The Wagtail headline
  (0.04) holds only for 92-93; caution added to AGENT_STUCK_RESULTS and STATUS. New BACKLOG item 0 (why).
  Possible confound: seed 94 is the first recording with the run-101 recorder change (UNVERIFIED whether it matters).
* REVIEWER: re-ran `cell_keys.py` into the scratchpad: rows identical. `fa_reasons.py` not re-run (UNVERIFIED by a
  second run; its default-row 2.58 matches `cell_keys.py`'s by-name row, computed separately).

## 2026-12-21 — Run 102 (continuous): why Wagtail 94 passes the self-check; two fixes rejected; written limit

* WORKER. BACKLOG item 0. New `agentsim/selfcheck_why.py`, `PYTHONPATH=.:agentsim python agentsim/selfcheck_why.py
  reports/agent-selfcheck-why "Wagtail 92=..wt92" "Wagtail 93=..wt93" "Wagtail 94=..wt94"`: self-check view (learn
  0-14, judge 15-29 with the half's own threshold) vs after warm-up (learn 0-29, judge 30-59): Wagtail 94 threshold 8
  vs 5 bits, unknown share 1.7% vs 18.9% (section 2/102 vs 105/207); Wagtail 92 7 vs 6 bits, 13.9 vs 16.8%; 93 6 vs
  5, 17.0 vs 22.7%. Also `dest_drift.py reports/agent-dest-drift-94` (Wagtail 94 section clicks beyond threshold
  51-75% in every bin after warm-up; its rows for 92 are empty because the default has rule 4 off there).
* Candidate 1 `selfcheck_full_T` (pre-registered 4ccb659), `fa_fix_score.py --only=default,selfcheck_full_T` into
  `reports/agent-selfcheck-fullT-{wt,ds,tw,dj,sites}`: Wagtail 94 97.50 -> 96.67% / 2.58 -> 0.08; 91 94.87 -> 94.02 /
  0.83 -> 0.22; 92/93 identical; Datasette, Django, C, C varied 48, site3 51, TiddlyWiki 71 identical; TiddlyWiki
  69/70 -0.85 caught; **site2 hard 98.33 -> 80.83, site2 harsh dynamic 86.67 -> 78.33**. Rejected.
* Candidate 2 `selfcheck_buttons` (pre-registered 35081f8; per-button drop, 10+ clicks, >10%):
  `reports/agent-selfcheck-buttons-*`: Wagtail 94 96.67% / 0.08; 91 94.02 / 0.22; 92 same; 93 95.00 -> 95.83;
  **site2 hard 98.33 -> 86.67**, site2 harsh dynamic 86.67 -> 82.50, Datasette 57 -0.83, TiddlyWiki 70 -0.85
  (TiddlyWiki 69/71 false alarms 0.50 -> 0.33, 0.44 -> 0.31). Rejected.
* Item 0 closed as a written limit (STUCK_DETECTOR rule-4 limits): turn rule 4 off for an app whose normal use shows
  many rule-4 alarms.
* REVIEWER: re-ran Wagtail 94 + site2 hard (candidate 1) and site2 hard (candidate 2) into the scratchpad: rows
  identical. `selfcheck_why.py` not re-run (UNVERIFIED by a second run).

## 2026-12-21 — Run 103 (continuous): click positions work as well as button names (Wagtail 94, Django 95)

* WORKER. BACKLOG item 2. New `agentsim/cell_lost.py`, `PYTHONPATH=.:agentsim python agentsim/cell_lost.py
  reports/agent-cell-lost "Wagtail 94=runs/agent_npz_wt94:runs/agent_raw_wt94"`: the 4 labels caught by name but missed
  by position (save_hangs 1, bounce_back 2, blocking_modal 1) all have stuck clicks without a position (cell None).
* Candidate `carry` (pre-registered 52d9288): such a click gets the cell where the same session last saw that element.
  `cell_keys.py reports/agent-cell-keys "Wagtail 94=..."`: by name 97.50% / precision 64.7% / 2.58 false alarms; by
  position 94.17% / 85.1% / 0.97; carry 97.50% / 85.5% / 0.97. **Passes** the bar (within 2 points, false alarms not
  +0.2).
* Second app (pre-registered 013e3bd): `record_dj.js` logs `xy`; `bash agentsim/realapp3/record_seeds.sh 95` inside
  the run (240 sessions, 0 server 500s of 454 POSTs, 2 trap sessions without a stuck label). `cell_keys.py
  reports/agent-cell-keys-dj "Django 95=runs/agent_npz_dj95:runs/agent_raw_dj95"`: 4,712 of 4,932 clicks with a
  position; by name 95.76% / 97.5% / 0.06; by position 94.07% / 97.7% / 0.06; carry 95.76% / 97.5% / 0.06. **Passes.**
  STUCK_DETECTOR input format now explains position cells.
* REVIEWER: re-ran `cell_keys.py` on both recordings and `cell_lost.py` into the scratchpad: identical.

## 2026-12-21 — Run 104 (continuous): housekeeping; click positions also work on Datasette

* Housekeeping: `runs/` 3.6 GB -> 3.1 GB: deleted `agent_*_tw87`, `dj80`, `dj81`, `realpg86` (one-off sets of runs
  82-86, no open item uses them; record commands in this log, runs 82-86).
* WORKER. BACKLOG item 2 (pre-registered in 5ea527f): `record_real.js` logs `xy` as `record_wt.js` does. First attempt
  failed at once: datasette took longer than the fixed 2.5 s to start (ERR_CONNECTION_REFUSED); the recorder now also
  polls the server for up to 20 s. `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out
  runs/agent_raw_realpg96 --clean 120 --trap 120 --seed 96 --workers 8 --style persistent --human-typing 1 --intent 1
  --goal-done 1` (25 min, 0 unlabelled trap sessions), `to_npz.py`, PNGs deleted.
* `PYTHONPATH=.:agentsim python agentsim/cell_keys.py reports/agent-cell-keys-ds "Datasette 96=runs/agent_npz_realpg96:runs/agent_raw_realpg96"`:
  5,449 of 5,696 clicks with a position; by name 95.83% / precision 85.5% / 0.56 false alarms; by position 95.83% /
  85.8% / 0.56; carry 95.83% / 85.7% / 0.56. **Passes.** Three apps now (Wagtail 94, Django 95, Datasette 96).
* REVIEWER: re-ran `cell_keys.py` into the scratchpad: identical. `runs/` 3.2 GB.

## 2026-12-21 — Run 105 (continuous): click positions work at 768x512 too

* Housekeeping: deleted `agent_*_wt91` (normal-first Wagtail order) before recording, and the `runs/feat` cache after.
* WORKER. BACKLOG item 2 (pre-registered in 474b118). `cell_keys.py` gains a row with cells of 1/8 of each screen side.
  `SIZE=768x512 bash agentsim/realapp3/record_seeds.sh 97` inside the run (240 sessions, 0 server 500s of 453 POSTs,
  2 trap sessions without a stuck label). `PYTHONPATH=.:agentsim python agentsim/cell_keys.py reports/agent-cell-keys-dj768 "Django 97 (768x512)=runs/agent_npz_dj97:runs/agent_raw_dj97"`:
  4,576 of 4,802 clicks with a position; by name, by position, carry 64 px, carry 1/8 cells: all 98.31% caught,
  0.03 false alarms (precision 100%). **Both pass.** STUCK_DETECTOR updated. The "buttons without ids" slice is done.
* REVIEWER: re-ran `cell_keys.py` into the scratchpad: identical.

## 2026-12-21 — Run 106 (continuous): fresh recordings — catch rates hold, false alarms vary; positions work on TiddlyWiki

* WORKER. BACKLOG item 4 (pre-registered in c495a1e). `record_tw.js` logs `xy` (clicks and typing, the editor iframe
  textarea included); new `agentsim/realapp2/record_seeds.sh`. `bash agentsim/realapp2/record_seeds.sh 98` (240
  sessions, 4 trap sessions without a stuck label; the script's final `pkill` also ended the script after all steps
  had finished — checked: 240 npz files, 0 PNGs left, server stopped; the pattern now matches only the server).
  Deleted `agent_*_dj97` first (its slice was done).
* `real_summary.py` into `reports/agent-fresh-{ds,tw,dj,wt}` on Datasette 96, TiddlyWiki 98, Django 95, Wagtail 94;
  new `agentsim/fresh_check.py reports/agent-fresh-check ds tw dj wt` applies the bar: caught headline -> fresh
  Datasette 93.3 -> 95.8%, TiddlyWiki 96.0 -> 96.6, Django 94.9 -> 95.8, Wagtail 95.0 -> 97.5 (all hold); false
  alarms 0.22 -> 0.56 (fails, bar 0.54), 0.54 -> 0.53, 0.12 -> 0.06, 0.04 -> 2.58 (fails, known). Written into
  AGENT_STUCK_RESULTS.
* `cell_keys.py reports/agent-cell-keys-tw "TiddlyWiki 98=..."`: 3,465 of 3,802 clicks with a position; by name
  96.55% / 0.53; by position 93.97% / 0.56; carry 95.69% / 0.56; 1/8 cells 95.69% / 0.56. Passes (-0.86 / +0.03).
* REVIEWER: re-ran `real_summary.py` for Datasette 96 (same: 96%, 0.56) and `cell_keys.py` for TiddlyWiki 98 (carry
  row same) into the scratchpad. Other fresh rows not re-run (UNVERIFIED by a second run).
* Next: where Datasette 96's extra false alarms come from.

## 2026-12-22 — Run 107 (continuous): Datasette's fresh-seed false alarms — rule 1 on do-nothing steps; seed 99 confirms higher

* WORKER. BACKLOG item 4, next slice (measurement). `PYTHONPATH=.:agentsim python agentsim/fa_reasons.py
  reports/agent-fa-reasons-ds "Datasette 56=..realpg56" "... 57" "... 58" "Datasette 96=..realpg96"`: false alarms
  0.14 / 0.39 / 0.14 / 0.56; rule 4 changes nothing (self-check share 0.3-1.8%); rule-1 alarm steps 4 / 15 / 5 / 23.
  New `agentsim/unchanged_fa.py reports/agent-unchanged-fa "Datasette 57=..." "Datasette 96=..."`: every rule-1
  false alarm follows normal do-nothing steps (Sort-by select before Apply, reload, same address, waits).
* Pre-registered (185e451): one more fresh seed. Deleted `agent_*_s3r50` (old site-3 seed, not a guardrail) first.
  `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg99 --clean 120 --trap 120
  --seed 99 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1` (0 unlabelled trap sessions),
  `real_summary.py reports/agent-fresh-ds99`: 95% caught (91-98), **0.69 false alarms** (0.44-0.95). Above 0.39:
  reported as higher than the headline (AGENT_STUCK_RESULTS, STATUS).
* Confound noted: seeds 96 and 99 were recorded after run 104's recorder change. Next (pre-registered in BACKLOG):
  `--no-xy` seed 100.
* REVIEWER: `fa_reasons.py reports/agent-fa-reasons-ds99` computes Datasette 99's false alarms separately: 0.69, same;
  `fa_reasons.py` re-run for Datasette 96 into the scratchpad: same row.

## 2026-12-22 — Run 108 (continuous): the run-104 position lookup in the recorder raises Datasette's false alarms

* WORKER. BACKLOG item 4 (pre-registered in run 107 and d61ee56). `record_real.js --xy 0` skips the position lookup.
  `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg100 --clean 120 --trap 120
  --seed 100 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1 --xy 0` (and seed 101), both
  inside the run, 0 unlabelled trap sessions. `real_summary.py reports/agent-fresh-ds100` / `-ds101`: 91% (85-96) /
  0.36 (0.17-0.58) and 88% (82-93) / 0.36 (0.19-0.56). `fa_reasons.py reports/agent-fa-reasons-ds100` / `-ds101`:
  rule-1 alarm steps 13 / 15 (+5 repeat on 101), false alarms 0.36 / 0.36 computed separately.
* New `agentsim/lookup_check.py reports/agent-lookup-check`: mean false alarms before run 104 (56-58) 0.22, with lookup
  (96, 99) 0.62, without (100, 101) 0.36 -> lookup named as the cause by the pre-registered rule. Catches also differ
  (90.0/96.7/93.3, 95.8/95.0, 90.8/87.5). Docs updated; name-vs-position results unaffected.
* Deleted `agent_*_realpg99` afterwards (`runs/` 3.4 GB).
* REVIEWER: false alarms of 100 and 101 computed twice (real_summary, fa_reasons): identical. `lookup_check.py` reads
  committed report files only.

## 2026-12-22 — Run 109 (continuous): Wagtail without the position lookup holds the headline

* WORKER. BACKLOG item 4 (pre-registered in ab3bec3). `--xy 0` added to `record_wt.js`, `record_dj.js`,
  `record_tw.js` (`XY=0` in their `record_seeds.sh`). Deleted `agent_*_realpg96`, `agent_*_dj95` first.
  `XY=0 ORDER=interleave bash agentsim/realapp4/record_seeds.sh 102`: the session's worker process restarted near the
  end and killed the recording: 236 of 240 sessions complete, 4 partial (233, 237, 238, 239; partial dirs deleted).
  Added `--only` to `record_wt.js`; restarted the server on the same site (not rebuilt) and ran
  `node agentsim/realapp4/record_wt.js --out runs/agent_raw_wt102 --clean 120 --trap 120 --seed 102 --workers 4 --order interleave --xy 0 --only 233,237,238,239`
  (0 server errors). First pass: 1 server 500 of 702 POSTs (add-page). `to_npz.py`, PNGs deleted.
* `real_summary.py reports/agent-fresh-wt102`: 94% caught (90-97), 0.08 false alarms (0.00-0.19) -> **holds** (bar:
  within 3 points of 95.0%, <= 0.18). `fa_reasons.py reports/agent-fa-reasons-wt102`: self-check share 15.7%, rule 4
  off, false alarms 0.08 (repeat 2, unchanged 2). Seed 94's escape (runs 101-102) is attributed to the lookup.
  Docs (AGENT_STUCK_RESULTS, STUCK_DETECTOR, STATUS) updated.
* REVIEWER: false alarms computed twice (real_summary, fa_reasons): 0.08 both. Caveat: 4 sessions recorded against a
  restarted server; not re-verified with a clean full recording (UNVERIFIED that it makes no difference).
