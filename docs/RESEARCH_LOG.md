# Research log

Newest entries at the bottom. Each entry: date/time (UTC), step, what was done, results
(with the command that produced them), reviewer check, next step.


Earlier entries: setup to run 39 in `docs/RESEARCH_LOG_ARCHIVE_1.md`; runs 40-88 in `docs/RESEARCH_LOG_ARCHIVE_2.md`.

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

## 2026-12-22 — Run 110 (continuous): Django without the position lookup holds the headline; log archived

* Housekeeping: runs 40-88 moved to `docs/RESEARCH_LOG_ARCHIVE_2.md` (log was 1,482 lines). Deleted `agent_*_wt94`
  (lookup recording; its analyses are committed).
* WORKER. BACKLOG item 4 (pre-registered in run 109). `XY=0 bash agentsim/realapp3/record_seeds.sh 103`: 240 sessions,
  0 server 500s of 450 POSTs, 2 trap sessions without a stuck label, 0 `xy` entries. `real_summary.py
  reports/agent-fresh-dj103`: 97% caught (94-100), 0.14 false alarms (0.03-0.28) -> **holds** (headline 94.9% / 0.12;
  bar within 3 points, <= 0.34). `fa_reasons.py reports/agent-fa-reasons-dj103`: 0.14 (unchanged 3, clicks did
  nothing 2, repeat 1); self-check share 0.0%, rule 4 on.
* REVIEWER: false alarms computed twice (real_summary, fa_reasons): 0.14 both.
* Next: TiddlyWiki 104 without the lookup.

## 2026-12-22 — Run 111 (continuous): TiddlyWiki without the lookup holds; fresh-seed re-check done (3 of 4 hold)

* WORKER. BACKLOG item 4. Deleted `agent_*_tw98` (lookup recording) first. `XY=0 bash agentsim/realapp2/record_seeds.sh
  104`: 240 sessions, 5 trap sessions without a stuck label, 0 `xy` entries; the script's fixed `pkill` (run 106)
  stopped only the server this time. `real_summary.py reports/agent-fresh-tw104`: 97% caught (93-99), 0.58 false alarms
  (0.36-0.83) -> **holds** (96.0% / 0.54; bar <= 1.18). `fa_reasons.py reports/agent-fa-reasons-tw104`: self-check share
  6.6% (rule 4 on), 0.58 (0.47 with rule 4 off).
* `fresh_check.py` accepts `app=DIR[,DIR]` (seed mean). `python agentsim/fresh_check.py reports/agent-fresh-check-nolookup
  ds=reports/agent-fresh-ds100,reports/agent-fresh-ds101 tw=reports/agent-fresh-tw104 dj=reports/agent-fresh-dj103
  wt=reports/agent-fresh-wt102`: Datasette 89.2% / 0.36 (fails on caught), TiddlyWiki 96.5% / 0.58, Django 97.5% / 0.14,
  Wagtail 94.1% / 0.08 (hold). Datasette per fault (from the committed json): dead clicks 55 / 45% (headline 67%),
  blocking modal 90 / 80% (93%).
* REVIEWER: the modified `fresh_check.py` in its old mode (`ds tw dj wt`, scratchpad) reproduces run 106's table
  exactly; TiddlyWiki 104 false alarms computed twice (real_summary, fa_reasons): 0.58 both.
* Next: Datasette dead clicks on 100/101 vs 56-58 (measurement).

## 2026-12-22 — Run 112 (continuous): Datasette dead clicks on fresh seeds — seed spread, same miss types

* WORKER. BACKLOG item 4 next slice (measurement). `PYTHONPATH=.:agentsim python agentsim/dead_effect.py
  reports/agent-dead-effect-fresh "Datasette 56=..realpg56" "... 57" "... 58" "Datasette 100=..realpg100" "Datasette 101=..realpg101"`
  (pooled: missed-window clicks 72, unknown button 17, counted bad 35%; normal clicks counted bad 1%). New
  `agentsim/dead_seed.py reports/agent-dead-effect-fresh` per recording: caught dead-click sessions 12/16/12/11/9 of 20;
  missed with a single click 3/2/4/3/6; missed-window clicks on unknown buttons 6/1/2/6/2, with a usual screen change
  5/3/7/5/10. Reading: the fresh-seed drop (67% -> 50% pooled, ~1.7 SE) is seed spread on 20 sessions per seed plus
  the known weak spot, not a new mechanism.
* Pre-registered for next run: `unknown_typ` (BACKLOG item 4).
* REVIEWER: re-ran `dead_effect.py` + `dead_seed.py` for Datasette 101 into the scratchpad: row identical.
* Same run, second slice: `unknown_typ` (pre-registered in e678c80) implemented in `stuck_detector.py` and scored:
  `fa_fix_score.py --only=default,unknown_typ` into `reports/agent-unknown-typ-ds` (Datasette 56, 57, 58, 100, 101),
  `-tw` (69-71), `-dj` (73-75), `-sites` (C, site2 hard, C varied 48, site2 harsh dynamic, site3 51), `-fresh`
  (Datasette 100, Wagtail 102, Django 103, TiddlyWiki 104). Datasette dead clicks 60/80/60/55/45 -> 60/80/65/70/50%
  (pooled +5.0); all-fault caught Datasette 56 90.00 -> 92.50, 58 93.33 -> 94.17, 100 90.83 -> 93.33, 101 87.50 ->
  88.33, C varied 48 83.33 -> 86.67; all others identical; false alarms unchanged everywhere. **Adopted** (default on,
  new test `test_unknown_typ_judges_never_warmed_up_buttons`; pytest 33 passed). Docs updated; headline table not yet
  re-scored.
* REVIEWER: Datasette 100 re-scored in the `-fresh` call: both rows identical to the `-ds` call.

## 2026-12-22 — Run 113 (continuous): headline re-scored with `unknown_typ` on

* WORKER. `real_summary.py` into `reports/agent-headline-ds` (Datasette 56-58), `-tw` (69-71), `-dj` (73-75), `-wt`
  (92-93), same arguments as run 94; `window_recall.py reports/agent-headline-window-ds` (56-58). TiddlyWiki, Django,
  Wagtail summaries identical to before. Datasette: all 93% (91-96) -> 94% (92-97); blocking modal 93 -> 98%; dead
  clicks 67 -> 68%; false alarms 0.22 unchanged; stuck 5+ steps 97 -> 98%. AGENT_STUCK_RESULTS table row updated.
* REVIEWER: Datasette re-run into the scratchpad: `real_summary.md` identical.

## 2026-12-22 — Run 114 (continuous): `quiet_keys` adopted — fewer "screen unchanged" false alarms, same catches

* WORKER. New BACKLOG item 5 (from run 107's diagnosis), candidate `quiet_keys` pre-registered and pushed before coding.
  Implemented in `stuck_detector.py` (warm-up learns actions with 5+ uses that leave the 16x16 hash within `hash_bits`
  in 60%+ of uses; an unchanged run of only such actions plus waits/scrolls, with at least one such action, needs 5
  steps). `fa_fix_score.py --only=default,quiet_keys` into `reports/agent-quiet-keys-ds` (Datasette 56-58, 100, 101),
  `-tw` (69-71), `-dj` (73-75), `-sites` (5 practice guardrails), `-fresh` (Wagtail 102, Django 103, TiddlyWiki 104).
  Caught identical on all 19; false alarms lower on 11, equal on 8 (numbers in BACKLOG item 5); Datasette pooled
  0.278 -> 0.183 (bar -0.05). **Adopted**; test `test_quiet_keys_wait_longer_after_normally_quiet_actions`.
* Headline re-scored (`real_summary.py reports/agent-headline-{ds,tw,dj,wt}`, run-94 arguments): caught unchanged
  (94 / 96 / 95 / 95%); false alarms 0.22 -> 0.13, 0.54 -> 0.39, 0.12 -> 0.10, 0.04 -> 0.03. Results table updated.
  Fresh-seed table (`agent-fresh-check-nolookup`) not re-scored with runs 112-114's changes (said so in STATUS).
* REVIEWER: Datasette 57 re-scored alone into the scratchpad: 0.39 -> 0.17, caught 97% both, same as the batch.
* Fix (same run): commit 653ab57 was pushed with 6 failing tests (the push command checked only pytest's last line's
  exit, not its result). Cause: `self.quiet` was set only in `warm_up`, so a detector used without warm-up crashed.
  Now initialised in `__init__`; scored numbers unaffected (every scoring path calls `warm_up` first). pytest 34
  passed. From now on the push is gated on pytest's own exit code.

## 2026-12-22 — Run 115 (continuous): TiddlyWiki false alarms broken down; `osc_learned` rejected

* WORKER. `fa_reasons.py reports/agent-fa-reasons-tw` (TiddlyWiki 69/70/71/104: 0.33/0.47/0.36/0.33; rule 4 off
  0.17/0.36/0.22/0.22). New `agentsim/rule_fa.py OUT PREFIX ...` into `reports/agent-rule-fa-tw-{dest,back,repeat}`
  (69-71): rule 4 alarm steps 17/12/14 in 6/4/4 of 90 sessions (search-result, recent-first, typing after them);
  back-and-forth 6/12/11, nearly all `tab-recent > escape > tab-recent`; repeat 6/10/7 at that Escape. The pair goes
  back and forth in warm-up 9/1/5 times (inline count over the first 30 normal sessions).
* Candidate `osc_learned` pre-registered and pushed (BACKLOG item 6), then `fa_fix_score.py --only=default,osc_learned`
  on the 19 recordings of run 114 (`reports/agent-osc-learned-*`): caught identical; false alarms TiddlyWiki 70 0.472
  -> 0.444, 104 0.333 -> 0.306, others equal; pooled 69-71 -0.009 (bar -0.05): **rejected**, off. Item 6 left as a
  limit.
* REVIEWER: default rows of this scoring equal run 114's quiet_keys rows on every recording (same default since run
  114), e.g. TiddlyWiki 69 0.333, Datasette 57 0.167.

## 2026-12-22 — Run 116 (continuous): alarm delay per fault on the four apps

* WORKER. New `agentsim/delay_by_fault.py`. `PYTHONPATH=.:agentsim python agentsim/delay_by_fault.py reports/agent-delay-a
  "Datasette=..realpg56" "...57" "...58" "TiddlyWiki=..tw69" "...70" "...71"` and `reports/agent-delay-b` (Django 73-75,
  Wagtail 92-93). Median delay 1-3 steps for every app/fault; within 3 steps: blocking modal Datasette 61%, Wagtail
  59%, TiddlyWiki 80%, Django 83%; Wagtail bounce_back 69%; save_hangs TiddlyWiki 66%, Wagtail 71%; the rest 76-100%.
  Median stuck length 6-12 steps.
* REVIEWER: caught counts equal the headline's per-fault recall (Datasette dead clicks 41/60 = 68.3%, blocking modal
  59/60 = 98.3%; Wagtail dead clicks 41/48 = 85.4%; TiddlyWiki dead clicks 63/72 = 87.5%).
* Next: why blocking popups are late (BACKLOG item 7).

## 2026-12-22 — Run 117 (continuous): why blocking popups are flagged late

* WORKER. BACKLOG item 7 slice. New `agentsim/late_fault.py`: `PYTHONPATH=.:agentsim python agentsim/late_fault.py
  reports/agent-late-modal blocking_modal "Datasette=..realpg56" "...57" "...58" "Wagtail=..wt92" "...93" "Django=..dj73"`.
  Late (> 3 steps): Datasette 23/59, Wagtail 19/46, Django 5/24. First 3 actions in late ones: Datasette address bar
  13, reload 11, typing 8; Wagtail typing 11, reload 10, keys 9; rule-1 unchanged run 0-1 there. Reading: the agent's
  escape attempts change the screen briefly and reset rule 1.
* Candidate `same_return` pre-registered (BACKLOG item 7) for next run; not implemented yet.
* REVIEWER: caught counts equal run 116's `delay_by_fault.py` (Datasette blocking modal 59 of 60 caught; Wagtail 46 of
  48), and the late shares match its "within 3 steps" (Datasette 36/59 = 61%, Wagtail 27/46 = 59%).

## 2026-12-22 — Run 118 (continuous): `same_return` adopted — blocking popups flagged sooner, more caught

* WORKER. Candidate pre-registered in run 117 (973ca2b). `stuck_detector.py`: `is_return()` (key:reload,
  navigate:address-bar); such an action whose screen is within `dest_T` bits of the previous one keeps rule 1's run,
  unless that action returned to the same screen in 60%+ of its warm-up uses. `delay_by_fault.py` got `--set=NAME`.
  `fa_fix_score.py --only=default,same_return` into `reports/agent-same-return-{ds,tw,dj,sites,fresh}` (19 recordings):
  false alarms identical on all; caught up on 8 (numbers in BACKLOG item 7), down on none.
  `delay_by_fault.py reports/agent-delay-same-return --set=same_return` (Datasette 56-58, Wagtail 92-93): blocking modal
  within 3 steps pooled 60.0% -> 72.9% (bar +5). **Adopted**; test
  `test_same_return_reload_back_to_the_same_screen_counts_as_unchanged` (first version used flat images whose hashes
  are equal and did not test anything; rewritten).
* Headline re-scored (`real_summary.py reports/agent-headline-{ds,tw,dj,wt}`): Datasette 94 -> 95% (blocking modal 98
  -> 100%), TiddlyWiki 96 -> 97% (blocking modal -> 100%), Django dead clicks 79 -> 81%, Wagtail blocking modal 96 ->
  98%; false alarms unchanged. `window_recall` ("5+ steps") not re-run.
* REVIEWER: Datasette 101 re-scored alone into the scratchpad: 88% -> 92%, false alarms 0.31 both, as in the batch.

## 2026-12-22 — Run 119 (continuous): held-out Datasette seed 105 confirms runs 112-118

* WORKER. BACKLOG item 8, pre-registered and pushed before recording; `fa_fix_score.py` row `run111` (the three run
  112-118 settings off). `node agentsim/realapp/record_real.js --db runs/realapp/data.db --out runs/agent_raw_realpg105
  --clean 120 --trap 120 --seed 105 --workers 8 --style persistent --human-typing 1 --intent 1 --goal-done 1 --xy 0`
  (1,430 s, 0 unlabelled trap sessions), `to_npz.py`, PNGs deleted, no server left running.
  `fa_fix_score.py reports/agent-heldout-ds105 --only=run111,default`: 92.50% / 0.472 -> 94.17% / 0.361 -> **holds**.
* REVIEWER: `real_summary.py reports/agent-fresh-ds105`: 94% (90-98), 0.36 (0.17-0.58), dead clicks 70%: same.
  `runs/` 3.4 GB.

## 2026-12-23 — Run 120 (continuous): held-out Django seed 106 also confirms runs 112-118

* WORKER. BACKLOG item 8, second app, pre-registered and pushed first. `XY=0 bash agentsim/realapp3/record_seeds.sh
  106` crashed at ~160 sessions (Playwright `Page.captureScreenshot: Not attached to an active page`, unhandled).
  Re-recorded the 78 missing with a new `record_dj.js --only`, then by mistake deleted the converted npz of the first
  162 (their PNGs were already deleted), so re-ran the whole seed from a rebuilt site: same crash at ~160. Fix:
  `record_dj.js` drops and lists an episode that throws instead of stopping; `to_npz.py` keeps already-converted
  episodes. Restarted the server on the same site (no rebuild), `--only` the 80 missing: 0 failed, 0 server 500s of
  202 POSTs (first pass 0 of 357), 1 trap session without a label. 240 sessions.
* `fa_fix_score.py reports/agent-heldout-dj106 --only=run111,default`: 92.44% / 0.056 -> 93.28% / 0.056: **holds**.
* REVIEWER: `real_summary.py reports/agent-fresh-dj106`: 93% (88-97), 0.06 (0.00-0.14): same. Caveat: 80 of 240
  sessions were recorded against a site already used by the first 160 (data edited by those sessions); not checked
  whether that matters (UNVERIFIED). `runs/` ~3.5 GB (over the ~3 GB target by the new seeds; delete next run).

## 2026-12-23 — Run 121 (continuous): `typing_judged` rejected; space freed

* Housekeeping: deleted `agent_*_tw104`, `agent_*_realpg101` (scored; regenerable with the logged commands): 3.2 GB.
* WORKER. Inline measurement (Wagtail 92/93, hash bits changed per `type` action; normal 0% unchanged, in blocking-popup
  stuck periods 50-100% unchanged; numbers in BACKLOG item 9). Candidate `typing_judged` pre-registered and pushed,
  then `fa_fix_score.py --only=default,typing_judged` on 21 recordings (`reports/agent-typing-*`) and `delay_by_fault.py
  --set=typing_judged` on Wagtail 92-93 (`reports/agent-delay-typing`; default re-measured in
  `reports/agent-delay-default-wt`: 60%). Wagtail caught +0.8/+1.7, within-3 60 -> 62%; false alarms up on 7
  recordings by up to +1.0 (site2 harsh dynamic): **rejected**.
* REVIEWER: default rows equal earlier runs' current-default numbers (Django 73 95.69 / 0.056 as run 118's same_return
  row; Datasette 105 94.17 / 0.361 as run 119; Django 106 93.28 / 0.056 as run 120).

## 2026-12-23 — Run 122 (continuous): `return_fallback` adopted — Wagtail 95 -> 97%

* WORKER. `late_fault.py reports/agent-late-bounce-wt bounce_back` (Wagtail 92-93): 14 of 45 late; rule 1's run reset
  by reloads. Inline: Wagtail `dest_T` = 0 (rule 4 off), so `same_return` needed identical screens; bounce-period
  reloads change 13/11 bits (median), normal 55/56. Candidate `return_fallback` pre-registered and pushed (BACKLOG
  item 10), then `fa_fix_score.py --only=default,return_fallback` on 21 recordings (`reports/agent-retfb-*`) and
  `delay_by_fault.py --set=return_fallback` (`reports/agent-delay-retfb`): passes (numbers in BACKLOG). **Adopted.**
  First test version failed because the threshold was frozen at warm-up, breaking run 118's test (which sets dest_T
  afterwards): fixed to fall back only when used; `return_T` also missing without warm-up: initialised in `__init__`.
* Headline re-scored for Wagtail and Datasette (the only apps whose numbers moved): Wagtail all 95 -> 97% (94-99),
  blocking modal -> 100%, bounce_back -> 98%; Datasette false alarms 0.13 -> 0.14.
* REVIEWER: Wagtail 93 re-scored alone with the new default (scratchpad): 98% / 0.03 = the candidate row.

## 2026-12-23 — Run 123 (continuous): held-out Wagtail seed 107 — rule-4 self-check misses again

* WORKER. Pre-registered and pushed first (BACKLOG item 10; `fa_fix_score.py` row `run121`). `XY=0 ORDER=interleave
  bash agentsim/realapp4/record_seeds.sh 107`: 240 sessions, 0 server 500s of 732 POSTs, 0 unlabelled, 0 `xy`.
  `fa_fix_score.py reports/agent-heldout-wt107 --only=run111,run121,default`: 95.00 / 2.500, 95.83 / 2.472, 95.83 /
  2.472 -> holds formally (run 122's change has no effect here).
* `fa_reasons.py reports/agent-fa-reasons-wt107`: self-check share 9.6% (bar 10%), rule 4 on, 227 of 227 alarm steps
  rule 4, 0.00 with it off. `selfcheck_why.py reports/agent-selfcheck-why-wt107` (102, 107, 92): half-warm-up dest_T 7
  vs 5; `section` unknown 19/99 in the check, 126/207 after. Same mechanism as seed 94 (run 102). Run 109's reading
  ("seed 94's problem came with the lookup") withdrawn; AGENT_STUCK_RESULTS, STUCK_DETECTOR and STATUS corrected.
  New BACKLOG item 11 (measurement first; run 102's fixes not to be retried).
* REVIEWER: false alarms computed twice (fa_fix_score, fa_reasons): 2.47 both.

## 2026-12-23 — Run 124 (continuous): Wagtail drift starts after warm-up — item 11 closed as a limit

* WORKER. BACKLOG item 11 (measurement). New `agentsim/dest_trend.py` (rule 4 learned with `dest_selfcheck=False` so
  every button is listed; self-check share from the default). `PYTHONPATH=.:agentsim python agentsim/dest_trend.py
  reports/agent-dest-trend-wt "Wagtail 92=.." "Wagtail 93=.." "Wagtail 102=.." "Wagtail 107=.."` and
  `reports/agent-dest-trend-guard` (site2 hard, site2 harsh dynamic, C, TiddlyWiki 69, Django 73, Datasette 56).
  Wagtail `section`: new in warm-up 10-19 / 20-29: 11/10, 20/9, 14/27, 21/11%; unknown after warm-up 47/61/56/61%.
  Guardrail buttons with similar warm-up novelty stay low afterwards (numbers in BACKLOG). No warm-up-only signal;
  `dest_online` (run 68) already rejected. Item 11 closed as a limit; STUCK_DETECTOR advice added.
* REVIEWER: self-check shares in the new table equal earlier runs' (Wagtail 92 13.9%, 93 17.0%, 102 15.7%, 107 9.6%;
  TiddlyWiki 69 7.1% as run 115).

## 2026-12-23 — Run 125 (continuous): held-out TiddlyWiki seed 108 — improvements hold on all four apps

* Housekeeping: deleted `agent_*_dj103`, `agent_*_realpg100` (scored earlier): `runs/` 3.1 GB before recording.
* WORKER. BACKLOG item 12 pre-registered and pushed (row `run111` now also turns `return_fallback` off; a wrong
  sentence in the pre-registration about earlier apps was corrected and pushed before scoring). `XY=0 bash
  agentsim/realapp2/record_seeds.sh 108`: 240 sessions, 2 unlabelled trap sessions; the script printed "Terminated"
  at its final pkill (wrapper's EXIT line lost; data complete: 240 npz, 0 PNGs left).
  `fa_fix_score.py reports/agent-heldout-tw108 --only=run111,default`: 98.31 / 0.500 -> 98.31 / 0.333: **holds**.
* REVIEWER: `real_summary.py reports/agent-fresh-tw108`: same caught and false alarms as the default row.

## 2026-12-23 — Run 126 (continuous): why hanging saves are flagged late (measurement)

* WORKER. `late_fault.py reports/agent-late-savehang save_hangs "TiddlyWiki=..tw69" "...70" "...71" "Wagtail=..wt92"
  "...93"`: late 24/70 and 14/48; first save click not counted bad, then reload / Escape reset rule 1.
  `delay_by_fault.py` takes `--set=NAME=false`; `reports/agent-delay-wt-rule4on` (`--set=dest_selfcheck=false`,
  Wagtail 92-93) vs default (scratchpad): within 3 steps save_hangs 71 -> 92%, blocking modal 62 -> 81%, dead clicks
  76 -> 93%. Informative only (rule 4 on = Wagtail's known false alarms). BACKLOG item 13, STUCK_DETECTOR note.
* REVIEWER: the default run reproduces run 122's Wagtail numbers (blocking modal 62%, bounce_back 74%, 47 of 48).

## 2026-12-23 — Run 127 (continuous): a rule-4 gate learned during use — two versions, both rejected

* WORKER. BACKLOG item 14 pre-registered and pushed. New `STREAM=1` mode in `fa_fix_score.py` (one detector, test
  sessions in a fixed alternating order; stream-mode default rows equal the normal mode on all recordings, e.g.
  Wagtail 107 95.83 / 2.472). `dest_gate` / `dest_gate_on` in `stuck_detector.py`. First pass had a bug (the self-check
  helper detector also ran the gate: Wagtail 93 self-check share 17% -> 9.3%, rule 4 wrongly kept on); fixed, all rows
  re-run: `reports/agent-gate-{wt,ds,tw,dj,sites}`. Rejected (site2 hard 98.33 -> 86.67 and three other practice
  recordings lower). Pushed that result (commit af39111) **without running pytest first** — a rule
  break; pytest run right after: 36 passed.
* Variant `gate_clean` pre-registered in that commit, then coded and scored (`reports/agent-gateclean-*`, 15 of 21
  recordings): Wagtail 107 2.472 -> 0.000; one loss, C varied 48 86.67 -> 85.00 (bar -1): rejected, off.
* REVIEWER: the stream default rows reproduce earlier normal-mode numbers for every recording run (e.g. site2 hard
  98.33 / 0.083, TiddlyWiki 108 98.31 / 0.333, Datasette 105 94.17 / 0.361).

## 2026-12-23 — Run 128 (continuous): rule-4 gate fixed (`gate_quiet`) and adopted

* WORKER. New `agentsim/gate_lost.py` (`reports/agent-gate-lost`): gate_clean's two lost C varied 48 periods were at
  `#submit` / `#add` clicks the gate had switched off (35% of 20 remembered unknown); inline count: fault sessions fed
  it 576 clicks / 90 unknown vs normal 1,761 / 65. Pre-registered `gate_quiet` (feed only sessions with no alarm) and
  pushed before coding. Stream mode on all 21 (`reports/agent-gatequiet-{wt,sites,ds,dj,tw}`): caught identical on 21,
  false alarms equal on 18 and lower on Wagtail 107 (2.472 -> 0.000), TiddlyWiki 108, C varied 48.
* Fresh Wagtail 109 recorded (pre-registered): `reports/agent-gatequiet-wt109` default = gate_quiet, 94% / 0.06
  (rule 4 off there by the self-check, 26.8%). Adopted: `dest_gate`, `gate_clean`, `gate_quiet` default True. New test.
* REVIEWER: headline re-scored with the gate on (`real_summary.py`, four apps): output files byte-identical to the
  committed ones. runs/ now 3.4 GB (over the ~3 GB guide; next run deletes an old recording).

## 2026-12-23 — Run 129 (continuous): how fast the rule-4 gate helps (measurement)

* Deleted runs/agent_{npz,raw}_{b2,b3,v3} (old practice site recordings, re-makeable by their scripts): runs/ 3.4 -> 3.1 GB.
* WORKER. New `agentsim/gate_speed.py` (`reports/agent-gate-speed`): Wagtail 107 gate off 1.25-3.50 false alarms per 100
  normal steps per block of 10 sessions, gate on 0.00 in all 9 blocks; TiddlyWiki 108 equal except one block. BACKLOG 15.
* REVIEWER: session-by-session inline check — gate memory empty after warm-up, grows by ~7 per quiet session (0, 7, 14,
  20), unchanged after fault sessions; gate-off first false alarm in normal session 4. Consistent with the table.

## 2026-12-23 — Run 130 (continuous): rule 4 kept on with the gate (`gate_on_all`) — rejected

* WORKER. BACKLOG 16 pre-registered and pushed before scoring. `STREAM=1 fa_fix_score.py --only=default,gate_on_all`
  on 22 recordings (`reports/agent-gateonall-*`): 17 non-Wagtail identical; Wagtail delay 3 -> 1-2, false alarms
  92 0.028 -> 0.389, 93 0.028 -> 0.306, 102 0.083 -> 0.333, 109 0.056 -> 0.083, 107 0.000 both. Rejected.
* REVIEWER: default rows equal run 128's stream numbers (e.g. Wagtail 107 0.000, TiddlyWiki 108 0.306, C varied 48
  86.67 / 0.333, Wagtail 109 94.17 / 0.056).

## 2026-12-23 — Run 131 (continuous): fresh TiddlyWiki 110 check of the rule-4 gate — holds (no effect)

* WORKER. BACKLOG 17 pre-registered and pushed before recording. `XY=0 bash agentsim/realapp2/record_seeds.sh 110`
  (240 episodes; script ended with "Terminated" at its final cleanup as in run 125, data complete). `STREAM=1
  fa_fix_score.py --only=default,no_gate` (`reports/agent-gate-tw110`): both 98% / 0.67 / delay 2. Holds.
* REVIEWER: converter counts 120 normal + 5 x 24 fault; false alarms 0.67 higher than seeds 69-71/108 — open (UNVERIFIED cause).

## 2026-12-24 — Owner unblocked Hugging Face

* The owner approved a personal environment "jepa-worldzero" allowing huggingface.co and its download hosts; this
  session moved onto it. Checked: model API for `facebook/vjepa2-vitl-fpc64-256` answers 200, config.json downloads.
  BACKLOG item 0 (V-JEPA 2 test) added as top priority.

## 2026-12-24 — Run 132 (continuous): V-JEPA 2 download — blocked on us.aws.cdn.hf.co

* WORKER. transformers 5.27.1 installed. `snapshot_download('facebook/vjepa2-vitl-fpc64-256')` into /home/user/hf-cache:
  config and README fetched (license MIT), `model.safetensors` (1,303,947,864 bytes) refused: the proxy rejects
  `us.aws.cdn.hf.co` (403, 15 attempts); retry with `HF_HUB_DISABLE_XET=1` refused the same way. `curl -I` of the
  resolve URL shows the 302 to that host. Not allowed for unattended runs to change network settings: waiting for
  the owner. BACKLOG item 0 updated.
* REVIEWER: nothing scored this run.
* WORKER (second slice): TiddlyWiki 110 false alarms explained (`reports/agent-fa-reasons-tw110`,
  `reports/agent-rule-fa-tw110-*`): habit tab-recent > escape > tab-recent 0.64 per 100 normal steps vs 0.17-0.28 on
  seeds 69/70/71/108 (inline count). Known limit (item 6).
* REVIEWER: fa_reasons reproduces TiddlyWiki 108 at 0.31 (run 128 stream value 0.306) and TiddlyWiki 110 at 0.67.

## 2026-12-24 — Run 133 (continuous): V-JEPA 2 script ready and timed (weights still blocked)

* WORKER. `us.aws.cdn.hf.co` still refused (one curl). New `agentsim/vjepa2_feats.py`; `time --random --frames 2,4,16`
  (`reports/agent-vjepa2/cpu_timing.json`, random weights, timing only): 0.81 / 1.67 / 5.84 s per clip on 4 threads,
  model 326M params, load 18.7 s. Recording size ~9,600 steps (first 20 episodes of wt92/tw108/realpg56/dj73 x 12)
  -> ~2.2 h per recording; encoding made resumable.
* REVIEWER: timing is with random weights; speed does not depend on weight values, but the pretrained load path
  (`from_pretrained`, safetensors) is untested until the download works (UNVERIFIED).

## 2026-12-24 — Run 134 (continuous): deciding test pre-registered and built (feat_world.py)

* `us.aws.cdn.hf.co` still refused (one curl). Pre-registered the deciding test (BACKLOG item 0) and pushed before
  any feature numbers. New `agentsim/feat_world.py`; plumbing with `--feat=pixels`
  (`reports/agent-feat-world-plumbing/`): TiddlyWiki 108 -> Wagtail 92 world model 1.7% / 0.25, same-app Wagtail 92
  60% / 0.86, rules 95.8% / 0.028. `vjepa2_feats.py encode` now reads `frames256`.
* REVIEWER: rules row equals Wagtail 92's earlier 95.83 / 0.028 (runs 127-130 stream default rows). Pixel numbers
  are plumbing only, not a result.

## 2026-12-24 — Run 135 (continuous): deciding test with photo encoders — both fail

* `us.aws.cdn.hf.co` still refused. Stand-in pre-registered and pushed before scoring; `feat_world.py --feat=mobilenetv3
  / resnet50` (features cached in runs/feat_*): unseen app TiddlyWiki 108 -> Wagtail 92: 15.0% / 0.389 and 22.5% / 0.333;
  same app Wagtail 92: 30.0% / 0.333 and 21.7% / 0.333; rules 95.8% / 0.028. Fail. The two encoders first ran in
  parallel and were too slow; ResNet was stopped (its partial outputs deleted) and re-run alone.
* REVIEWER: rules row equals run 134's and earlier Wagtail 92 numbers. Deleted runs/agent_*_tw110 (fresh check done,
  re-recordable with seed 110): runs/ 3.2 GB.

## 2026-12-24 — Run 136 (continuous): rules + world model hybrid — adds nothing

* `us.aws.cdn.hf.co` still refused. Hybrid pre-registered and pushed before scoring. `feat_world.py` now builds rules,
  world model and hybrid from per-step masks (not from merged events) and reports per-fault caught. TiddlyWiki 108 ->
  Wagtail 92: hybrid 95.8% / 0.417 (MobileNet), 95.8% / 0.361 (ResNet) vs rules 95.8% / 0.028. Not useful.
* REVIEWER: rules and world-model rows equal run 135's (95.8 / 0.028; 15.0 / 0.389; 22.5 / 0.333) after the refactor.

## 2026-12-24 — Run 137 (continuous): why Wagtail's dead buttons are missed (measurement)

* `us.aws.cdn.hf.co` still refused. WORKER: `dead_miss.py reports/agent-dead-miss-wt` on Wagtail 92/93/109: missed
  4/3/2 of 24; 7 of 9 missed periods are 2-6 steps long with one dead click and an address-bar exit; caught periods
  ~10 steps, 4.5-5.6 clicks. BACKLOG 18 (known limit).
* REVIEWER: missed counts match earlier numbers: Wagtail 92+93 dead clicks caught 41 of 48 (run 126 delay table)
  = 4 + 3 missed here.

## 2026-12-24 — Run 138 (continuous): results summary brought up to date

* `us.aws.cdn.hf.co` still refused. AGENT_STUCK_RESULTS: new section for runs 126-137 and a run-128 update under the
  Wagtail caution (numbers from `reports/agent-gateonall-wt{,2}` default rows: 0.028 / 0.028 / 0.083 / 0.000 / 0.056).
  STATUS headline caveat corrected. No new experiments.
* REVIEWER: every number in the new section re-read from its committed report json (gateonall, feat-world-*,
  gate-speed, vjepa2 cpu_timing); headline unchanged since run 128 (`real_summary.py` output identical then).

## 2026-12-24 — Run 139 (continuous): photo-encoder world model, second app pair — fails again

* `us.aws.cdn.hf.co` still refused. Pre-registered and pushed before scoring. `feat_world.py --feat=mobilenetv3`
  Datasette 56 -> Django 73: world model 28.4% / 1.861, rules 95.7% / 0.056, hybrid 95.7% / 1.917.
* REVIEWER: rules row equals Django 73's stream/default numbers (95.69 / 0.056, runs 127-130). MobileNet features for
  Django 73 cached in runs/feat_mobilenetv3_agent_npz_dj73 (236 files: the 240 episodes minus 4 fault episodes without a stuck label, which the test skips).

## 2026-12-24 — Run 140 (continuous): waiting mode

* `us.aws.cdn.hf.co` still refused. Added "Waiting mode" to RESEARCH_PLAN (light runs until the V-JEPA 2 download
  works or the owner adds work); closed stale backlog items 2, 3, 4, 6, 7 with their reasons; item 0 title corrected.

## 2026-12-24 — Run 141 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-24 — Run 142 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-24 — Run 143 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 144 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 145 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 146 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 147 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 148 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 149 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 150 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 151 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 152 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 153 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 154 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-25 — Run 155 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 156 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 157 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 158 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 159 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 160 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 161 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 162 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 163 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 164 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 165 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 166 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-26 — Run 167 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 168 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 169 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 170 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 171 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 172 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 173 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 174 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 175 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 176 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 177 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 178 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-27 — Run 179 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 180 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 181 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 182 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 183 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 184 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 185 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 186 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 187 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 188 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 189 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 190 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-28 — Run 191 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 192 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 193 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 194 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 195 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 196 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 197 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 198 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 199 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 200 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 201 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 202 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-29 — Run 203 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 204 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 205 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 206 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 207 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 208 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 209 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 210 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 211 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 212 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 213 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 214 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-30 — Run 215 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 216 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 217 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 218 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 219 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 220 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 221 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 222 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 223 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 224 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 225 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 226 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2026-12-31 — Run 227 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 228 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 229 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 230 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 231 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 232 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 233 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 234 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 235 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 236 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 237 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 238 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-01 — Run 239 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 240 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 241 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 242 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 243 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 244 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 245 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.

## 2027-01-02 — Run 246 (continuous, waiting mode): download still refused (us.aws.cdn.hf.co); pytest passed.
