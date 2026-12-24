# Research backlog

Ordered: top item = next. Each run takes the top open item, then updates this list
(see `RESEARCH_PLAN.md`, step 5). `[x]` = done (date of log entry), `[~]` = partly done.

## Open

0. [x] **Wagtail seed 94 escapes the self-check (found run 101; closed run 102).** Fair seed 94: self-check share 1.7% (seeds 92/93:
   13.9 / 17.0%), so rule 4 stays on: 2.58 false alarms per 100 normal steps, 243 of 247 alarm reasons from rule 4; rule 4
   off: 0.08 (`agentsim/fa_reasons.py`, `reports/agent-fa-reasons/`). Next run: find why (when does seed 94's drift
   start? `dest_drift.py` by session bin vs seed 92; did the run-101 recorder change matter?), measurement only; any
   fix pre-registered and checked on 91-94 and the 14 guardrails.
   **Measured (run 102, `agentsim/selfcheck_why.py`, `reports/agent-selfcheck-why/`):** the self-check learns on
   warm-up sessions 0-14 and judges 15-29 with *that half's own* threshold. On seed 94 the half's threshold is 8 bits
   (whole warm-up: 5), so only 1.7% of clicks look unknown; judged at 5 bits after warm-up, 18.9% do (seeds 92/93:
   13.9/17.0% in the check, 16.8/22.7% after). Mostly `section` clicks (94: 2/102 in the check, 105/207 after).
   **Candidate `selfcheck_full_T` (pre-registered run 102):** the self-check judges with the threshold learned on the
   whole warm-up. Scored with `fa_fix_score.py --only=default,selfcheck_full_T` on Wagtail 91-94 and the 14
   guardrails. Adopt if: Wagtail 94 false alarms <= 0.5; no recording's false alarms higher; each recording's caught
   within 1.5 points (Wagtail) / 1 point (guardrails) of the default.
   **Result: rejected** (`reports/agent-selfcheck-fullT-*`). Wagtail 94 2.58 -> 0.08 false alarms (97.50 -> 96.67%
   caught), Wagtail 91 0.83 -> 0.22 (94.87 -> 94.02), 92/93 identical; but it also switches rule 4 off on site2 hard
   (98.33 -> 80.83% caught) and site2 harsh dynamic (86.67 -> 78.33), TiddlyWiki 69/70 (-0.85 each). Rule 4 is what
   catches bounce_back there.
   **Candidate 2 `selfcheck_buttons` (pre-registered run 102, before testing):** same whole-warm-up threshold, but judged
   per button: only buttons with 10+ self-check clicks and >10% unknown destinations are dropped from rule 4; rule 4
   stays on for the rest. Same scoring and bars as candidate 1.
   **Result: rejected** (`reports/agent-selfcheck-buttons-*`): Wagtail 94 2.58 -> 0.08 (97.50 -> 96.67%), 91 0.83 ->
   0.22, 92/93 same false alarms (93 +0.83 caught); but site2 hard 98.33 -> 86.67%, site2 harsh dynamic 86.67 ->
   82.50, Datasette 57 -0.83, TiddlyWiki 70 -0.85. **Item 0 closed as a written limit** (STUCK_DETECTOR, rule 4):
   a warm-up drift check cannot tell Wagtail's changing lists from site2's pages where rule 4 is needed; advice: turn
   rule 4 off for an app whose normal use shows many rule-4 alarms. Not re-tried with other thresholds.

0. [ ] **V-JEPA 2 test — blocked on `us.aws.cdn.hf.co` (huggingface.co itself allowed 2026-12-24).** This session's environment ("jepa-worldzero")
   allows huggingface.co and its download hosts; checked: `facebook/vjepa2-vitl-fpc64-256` model page and config.json
   download fine. **Top priority for the next runs.** Plan, in ~90-minute slices: (1) download the smallest V-JEPA 2
   checkpoint into runs/pretrained/ (load with `weights_only=True` / safetensors; keep runs/ under ~3 GB, delete an
   old recording first if needed) and time one frame on CPU; (2) use its frozen features where item 1 slice 2 used
   MobileNet/ResNet (same pre-registration rules, scored on Wagtail and the guardrails); (3) the deciding test from
   AGENT_STUCK_RESULTS "Recommended decision": does a world model on V-JEPA 2 features beat the simple rules on an
   app it was not trained on? Pre-register the bar before scoring.
   **Run 132 (slice 1): blocked on one more host.** `pip install transformers` (5.27.1) worked; README says license
   MIT; `model.safetensors` is 1.30 GB. The weight download is refused by the network: huggingface.co redirects
   (302) every file download to `us.aws.cdn.hf.co` (checked with `curl -I .../resolve/main/model.safetensors`),
   which is not on the environment's list; with `HF_HUB_DISABLE_XET=1` the same host is used. Unattended runs may not
   change network settings, so this waits for the owner to add `us.aws.cdn.hf.co` to the "jepa-worldzero"
   environment's allowed domains. Plan when it works: keep the weights in `/home/user/hf-cache` (outside runs/, so
   runs/ stays near 3 GB; disk has ~48 GB free) and re-download if the folder is missing.
   **Run 133 (prep while blocked):** host still refused (one check). New `agentsim/vjepa2_feats.py`: `time` (CPU
   timing; `--random` = same architecture from config.json with random weights, timing/shapes only, never results)
   and `encode NPZ OUT` (one 1024-d vector per step from a 2-frame clip [previous, current], mean over tokens;
   loads safetensors only; resumable: skips episodes already encoded). `reports/agent-vjepa2/cpu_timing.json`
   (4 threads, random weights, 326M params): 0.81 s per 2-frame clip, 1.67 s for 4, 5.84 s for 16. A recording is
   ~9,600 steps -> ~2.2 h, so each recording takes two runs: run `encode` under `timeout 80m` per run (nothing left
   running), resume next run. First recordings to encode once weights arrive: Wagtail 92 and TiddlyWiki 108.
   **Deciding test, pre-registered run 134 (before any V-JEPA 2 numbers exist):** new `agentsim/feat_world.py`. World
   model = small MLP predicting the next step's feature vector from (this step's vector, action: kind one-hot + target
   hashed to 32 buckets), trained on 30 normal warm-up sessions; surprise = cosine distance between predicted and
   real vector; alarm when surprise > the 99th percentile of surprise on those warm-up sessions (fixed on warm-up
   only). Two settings: **same app** (train and threshold on the app's own warm-up) and **unseen app** (train on
   TiddlyWiki 108's warm-up, then only the threshold from the target app's warm-up; target Wagtail 92). Compared
   with the default StuckDetector on the same test sessions. **Beats the rules** if, on the unseen app, caught >=
   rules' caught and false alarms <= rules' false alarms. **Step forward** if, on the unseen app, caught >= rules -10
   points with false alarms <= 0.75. Otherwise the world-model version of this product stops, as the
   "Recommended decision" says. Plumbing check with `--feat=pixels` (16x16 grey screens) only proves the script runs;
   its numbers are not a result.
   **Run 134: script written and run end to end** (`reports/agent-feat-world-plumbing/`, `--feat=pixels`, NOT a
   result): unseen app (TiddlyWiki 108 -> Wagtail 92) world model 2% caught / 0.25 false alarms; same app (Wagtail 92)
   60% / 0.86; rules on the same sessions 95.8% / 0.028 (equal to earlier Wagtail 92 numbers, so the comparison
   path is right). Also fixed `vjepa2_feats.py encode` to read the 256x256 copies (`frames256`), and the feature file
   names match (`ep_NNNN.npy`). Waiting only for the weights (`us.aws.cdn.hf.co`, still refused this run).
   **Stand-in run, pre-registered run 135 (before scoring):** the same `feat_world.py` test with the photo-trained
   encoders already here (`--feat=mobilenetv3`, `--feat=resnet50`, pooled L2-normed features, `agentsim/pretrained.py`),
   TiddlyWiki 108 -> Wagtail 92 (unseen app) and Wagtail 92 -> Wagtail 92 (same app). Same bars as above. A pass would
   be a real result for those encoders; a fail says nothing about V-JEPA 2 (photo encoders already failed on
   practice sites in runs 98-100), it only gives the bar V-JEPA 2 must clear.
   **Result (run 135): both fail clearly** (`reports/agent-feat-world-{mobilenetv3,resnet50}/`; rules on the same
   Wagtail 92 sessions 95.8% caught / 0.028 false alarms / precision 100%):
   | encoder | unseen app (TiddlyWiki 108 -> Wagtail 92) | same app (Wagtail 92) |
   |---|---|---|
   | MobileNetV3 | 15.0% / 0.39 / precision 31% | 30.0% / 0.33 / 58% |
   | ResNet50 | 22.5% / 0.33 / 48% | 21.7% / 0.33 / 46% |
   Neither "beats the rules" nor "step forward" (needs >= 85.8% caught on the unseen app). Even on its own app the
   world model on photo features catches under a third. V-JEPA 2 would have to close a ~70-point gap.
   **Hybrid check, pre-registered run 136 (before scoring):** does the world model add catches the rules miss?
   `feat_world.py` adds rows `hybrid` (alarm if rules OR world model) and per-fault caught for rules, world model and
   hybrid. Same cached photo features, same two settings. **Counts as useful** if, on the unseen app, hybrid caught
   >= rules + 2 points with false alarms <= rules + 0.10. Per-fault numbers are reported, not tested.
   **Result (run 136): not useful** (`reports/agent-feat-world-{mobilenetv3,resnet50}/feat_world_TiddlyWiki_108_to_Wagtail_92.json`,
   unseen app): hybrid caught = rules caught (95.8%) for both encoders; false alarms 0.028 -> 0.417 (MobileNet) and
   0.361 (ResNet). Per fault (rules / world model): blocking modal 100 / 29 and 8, bounce back 96 / 8 and 8, dead
   clicks 83 / 4 and 4, save error 100 / 33 and 92, save hangs 100 / 0 and 0. The rules' misses (dead clicks 83%)
   are not caught by the world model either. Same-app hybrid not re-run (the same-app world model is weaker still).
   **Second pair, pre-registered run 139 (before scoring):** same test and bars, MobileNetV3, Datasette 56 -> Django 73
   (unseen app). Only confirms or contradicts run 135 for photo encoders.
   **Result (run 139): confirms the failure** (`reports/agent-feat-world-mobilenetv3/feat_world_Datasette_56_to_Django_73.json`):
   world model 28.4% caught / 1.86 false alarms; rules 95.7% / 0.056 (equal to Django 73's earlier numbers); hybrid
   95.7% / 1.92 (no extra catches). Per fault (rules / world model): blocking modal 100 / 38, bounce back 100 / 0,
   dead clicks 83 / 4, save error 100 / 100, save hangs 95 / 0. The world model only sees visible error messages.
18. [x] **Why Wagtail's dead buttons are missed (run 137, measurement).** `dead_miss.py reports/agent-dead-miss-wt`
   (Wagtail 92, 93, 109; default detector): missed 4 / 3 / 2 of 24 each. 7 of the 9 missed periods end with the agent
   leaving by the address bar after 1-5 steps, having clicked the dead button once (rule 2 needs 2 bad clicks in the
   last 5); the other 2 last 10-12 steps but hold only 2 clicks (0-1 judged as doing nothing) plus 2-5 waits or
   scrolls. Caught periods average 10 steps and 4.5-5.6 clicks. So most misses are short periods the agent fixed by
   itself. Not a candidate: flagging after one bad click is the opposite of what keeps false alarms low (`bad_clicks`
   = 2 since early runs); left as a known limit.
1. [~] **Pretrained encoder on CPU (unblocked in run 96, partly).** huggingface.co and download.pytorch.org are still
   refused, but timm's ImageNet weights are on GitHub releases, which the network allows: MobileNetV3-large
   (`mobilenetv3_large_100_ra-f55367f5.pth`, 22 MB, Apache-2.0) and ResNet50 (`resnet50_a1_0-14fe96d1.pth`, 102 MB)
   downloaded fine (Ultralytics' YOLO11n-cls also works but is AGPL: not used). These know photos, not screens; V-JEPA 2
   (owner's Colab or huggingface.co) is still the stronger test. Slice 1 (run 96): `timm` from PyPI, weights into
   `runs/pretrained/`, a loader script (`agentsim/pretrained.py`), and a first no-training check — **done**:
   `agentsim/same_page.py` (same page vs different page after a click, pair AUC; `reports/agent-pretrained/`):
   Wagtail 92 hash 0.745, MobileNetV3 0.831, ResNet50 0.835 (sessions 60+ apart: 0.788 / 0.884 / 0.888); Datasette 56
   all ~1.0 (too easy). **Next slice (2):** use the frozen features in rule 4 in place of the 16x16 hash for "which
   page did the click land on" (pre-registered here as `dest_features`, off by default), scored with `fa_fix_score.py`
   on Wagtail 91-93 and the 14 guardrails. Adopt only if Wagtail caught is not lower, Wagtail false alarms not higher,
   and all 14 guardrails within 1 point caught / 0.2 false alarms. Run 97 fixes the details before testing: encoder
   MobileNetV3 (86 vs 19 screens/s for ResNet50 on this CPU, same-page AUC 0.831 vs 0.835); features only for screens
   right after clicks; distance = 1 - cosine; threshold = same 95th percentile of leave-one-out warm-up distances; the
   warm-up self-check (run 93) runs unchanged on the features. Bars apply to each of Wagtail 91, 92, 93, and to be
   adopted it must also gain: caught up by 1+ point on at least one Wagtail recording with its false alarms not higher.
   Script: `agentsim/dest_features_score.py` (cached features in `runs/feat/`).
   **Result (run 97): rejected** (`reports/agent-dest-features/`): Wagtail 91 caught 94.87 = 94.87%, false alarms
   0.83 -> 0.33; Wagtail 92 95.00 -> 95.83%, 0.03 -> 0.06; Wagtail 93 95.00 -> 95.83%, 0.06 -> 0.08. False alarms rose
   on 92/93 and no +1 point gain. Side facts: with features the self-check keeps rule 4 on for 92/93 (the features drift
   less than the hash) and alarms come sooner (median delay 3 -> 1 and 3 -> 2). Not re-tuned. **Next slice (3):**
   frozen encoder + trained predictor on site A, tested on unseen site B (`cross_site.py`).
   Run 98 fixes slice 3 before testing: new `agentsim/cross_site_pretrained.py`, same data, splits, scorer, quantile
   0.995 and predictor settings as `cross_site.py` (conv predictor, context 2, 3,000 steps from scratch as the
   pipeline does for a frozen encoder). Encoder: frozen MobileNetV3 spatial map of the 256x256 screen (960 x 8 x 8),
   channels cut to 64 by PCA fitted on site A training screens only. Compared with the committed
   `reports/agent-cross-site` rows (screen-hash 70% all / 67% hard / 0.75 false alarms; tiny world model warm-up on B
   25% / 10% / 0.08, zero-shot 92% / 93% / 6.33). **Counts as a step forward** only if, with warm-up on B, Hard 3 is
   higher than the tiny model's 10% with false alarms <= 0.75; **counts as beating the heuristic** only if, with
   warm-up on B, both All and Hard 3 are >= the screen-hash's 70% / 67% with false alarms <= 0.75.
   **Result (run 98): neither** (`reports/agent-cross-site-pretrained/`). Warm-up on B: screen only 5% all / 3% hard /
   0.08 false alarms; + actions 8% / 10% / 0.50 (Hard 3 equal to the tiny model's 10%, not higher). Zero-shot 87% /
   87% / 7.08 (alarms everywhere, like the tiny model). Prediction error on site B 0.707 vs copy-last 0.465: the
   predictor trained on site A does worse than "nothing changes" on site B (tiny: 0.536 vs 0.407). Reading: swapping
   in a photo-trained encoder does not fix what fails across sites; the predictor itself does not transfer. Not
   re-tuned. Remaining for item 1: V-JEPA 2 (needs huggingface.co or the owner's Colab); a predictor trained on many
   sites (item 3) with these features is the next CPU-side test.
   Run 99: the many-sites test also failed (item 3). **Next slice (4), pre-registered here:** per-site feature
   normalisation — before scoring site B, subtract the mean and divide by the std of each PCA channel computed on site
   B's 30 warm-up sessions (normal use only; site A's own stats for training), rest unchanged, single-site training.
   Same bars as run 98 (warm-up on B: hard > 10% with false alarms <= 0.75 is a step forward; >= 70% all / 67% hard
   with <= 0.75 beats the heuristic). If it fails too, item 1 waits for V-JEPA 2 (huggingface.co or the owner's Colab)
   and the loop moves to item 2.
   **Result (run 100): fails** (`reports/agent-cross-site-pretrained-norm/`). Warm-up on B: screen only 7% all / 3%
   hard / 0.08; + actions 7% / 3% / 0.25. Prediction error site B 1.040 vs copy-last 0.619. **Item 1 now waits for
   V-JEPA 2** (huggingface.co or the owner's Colab); CPU-side pretrained-encoder slices are exhausted. **Slice 3:** frozen encoder + trained predictor on
   site A, tested on unseen site B as in `cross_site.py`; compare with the screen-hash and the tiny encoder.
2. [x] **(superseded by the shipped rules, runs 9-40) "After an action" signal.** No-training rules done (`effect_rule.py`, `effect_rule2.py`, 2026-12-08). Best so far:
   per-button click effect + screen-hash, 80% vs 67% of hard cases on unseen site B (warm-up on B), at ~1.4x the false alarms.
   Remaining: the same idea inside a world model once a pretrained encoder is available; identifying buttons without ids.
   **Next slice (from run 100, top item while item 1 waits):** buttons without ids. Real computer-use agents give
   click coordinates, not element names, but the detector keys rules 2 and 4 by `sel`. Step 1: add the clicked
   element's centre (x, y) to the Wagtail recorder's log (`record_wt.js`) and re-record one interleaved seed (94),
   finishing inside the run. Step 2 (pre-register before scoring): key rules 2 and 4 by a position cell instead of
   `sel`, compared with the `sel`-keyed default on that seed.
   Step 1 done in run 101 (`xy` = element centre after scrolling it into view, on clicks and typing; stored per page,
   so parallel sessions cannot mix). **Step 2 pre-registered (run 101):** new `agentsim/cell_keys.py` rewrites every
   click/type action's `sel` to its 64x64-px cell (`cell{x//64},{y//64}` on the 512x512 screen; no `xy` -> `sel`
   None), in warm-up and test alike; nothing else changes (default detector). Scored on Wagtail 94 like
   `fa_fix_score.py` (warm-up first 30 normal sessions). **Works without ids** if caught is within 2 points of the
   `sel`-keyed default and false alarms are at most +0.2 per 100 steps; otherwise report which rule lost what.
   **Result (run 101): misses the bar** (`reports/agent-cell-keys/`; 4,445 of 4,740 clicks have a position). Wagtail 94
   by name 97.50% caught, 2.58 false alarms; by position 94.17%, 0.97 (bounce_back 91.7 -> 83.3%, blocking_modal 95.8
   -> 91.7, save_hangs 100 -> 95.8). Caught -3.3 points (limit -2). Not re-tuned. Note the by-name false alarms (next).
   **Run 103 diagnosis** (`agentsim/cell_lost.py`, `reports/agent-cell-lost/`): the 4 labels caught by name and missed by
   position (save_hangs 1, bounce_back 2, blocking_modal 1) all have stuck clicks with **no position** (the recorder
   could not locate the element within 500 ms: hidden menu item, popup, page still loading), so their cell is None and
   rules 2/4 ignore them. A real agent always has coordinates. **Candidate `carry` (pre-registered run 103):** a click
   without `xy` gets the cell where the same session last saw that element (a retry at the same spot); no earlier
   sighting -> None. Same bar as step 2 (caught within 2 points of by-name, false alarms at most +0.2), on Wagtail 94.
   **Result: passes on Wagtail 94** (`reports/agent-cell-keys/`): by position with carry 97.50% caught (by name 97.50%),
   precision 85.5% (64.7%), false alarms 0.97 (2.58). **Second app, pre-registered run 103 before recording:**
   `record_dj.js` logs `xy` the same way; Django seed 95 (default settings) scored with `cell_keys.py`; same bar for the
   carry row. Passing on both apps -> write "works with click positions" into STUCK_DETECTOR.
   **Result: passes on Django 95** (`reports/agent-cell-keys-dj/`; 4,712 of 4,932 clicks with a position, 0 server
   errors, 2 unlabelled trap sessions as usual): by name 95.76% / 0.06; by position 94.07% / 0.06; carry 95.76% / 0.06.
   Written into STUCK_DETECTOR (input format). **Next slice:** other screen sizes (cell size relative to the screen) and
   a third app (Datasette or TiddlyWiki recorder) — pre-register before scoring.
   **Third app pre-registered (run 104, before recording):** `record_real.js` logs `xy` the same way; Datasette seed 96
   (`--style persistent --human-typing 1 --intent 1 --goal-done 1`, as seeds 57-58), `cell_keys.py`; same bar for the
   carry row (caught within 2 points of by-name, false alarms at most +0.2).
   **Result: passes on Datasette 96** (`reports/agent-cell-keys-ds/`; 5,449 of 5,696 clicks with a position): by name
   95.83% / 85.5% / 0.56; by position 95.83% / 85.8% / 0.56; carry 95.83% / 85.7% / 0.56. Three apps pass. **Next
   slice:** another screen size — Django at `SIZE=768x512` with `xy`, cells of 64 px vs cells scaled to 1/8 of each
   side (pre-register before scoring).
   **Pre-registered (run 105, before recording):** Django seed 97, `SIZE=768x512 bash agentsim/realapp3/record_seeds.sh
   97` (xy logged). `cell_keys.py` rows: by name; carry with 64x64-px cells; carry with cells of 1/8 of each side
   (96x64). Bar per carry row: caught within 2 points of by-name, false alarms at most +0.2. If 64 px passes, the
   STUCK_DETECTOR advice stays "64-px cells"; if only 1/8 passes, it becomes "1/8 of the screen"; if neither, say so.
   **Result: both pass** (`reports/agent-cell-keys-dj768/`; 4,576 of 4,802 clicks with a position, 0 server errors, 2
   unlabelled trap sessions): by name 98.31% / precision 100% / 0.03; by position 98.31% / 0.03; carry 64 px 98.31% /
   0.03; carry 1/8 cells 98.31% / 0.03. Advice stays "64-px cells" (other sizes fine at 768x512). **Item 2 slice
   "buttons without ids" done** (4 recordings, 3 apps, 2 screen sizes). Remaining idea for item 2: the same check on
   TiddlyWiki (its recorder has no `xy` yet) — low priority.
3. [x] **(closed: tried in runs 99-100 and 135-139, failed) Many websites for training.** First slice done (2026-12-08): sites C, D, E (different layouts, same pages); training on
   4 sites barely helps on unseen site B (23% vs 7% of hard cases; screen-hash 67%). Remaining: sites with different page
   *structure and tasks* (not only CSS), and more of them. Worth doing mainly together with a pretrained encoder.
   **Next slice (from run 98):** `cross_site_pretrained.py` with training on site A + C, D, E (as `cross_site.py
   --extra`), same bars as run 98; PCA still fitted on training screens only.
   **Result (run 99): no gain** (`reports/agent-cross-site-pretrained-multi/`, 270 training sessions). Warm-up on B:
   screen only 8% all / 7% hard / 0.25; + actions 10% / 10% / 0.33 (bar: hard > 10%, not met). Zero-shot 92% / 93% /
   6.33. Prediction error site B 0.722 vs copy-last 0.487. The tiny model with the same four sites
   (`reports/agent-cross-site-multi`) got 23% / 13% (screen only) and 33% / 23% (+ actions) with warm-up: the frozen
   pretrained features do worse than the tiny encoder here.
4. [x] **(done: every app now has 4-5 recordings) Repeat key results with a second recording seed.** Done for the per-button result (site B, seed 4, 2026-12-08). *Why: check
   that any future win holds on fresh data before trusting it.*
   **Slice pre-registered (run 106, before recording TiddlyWiki 98):** do the four-app headline numbers hold on fresh
   recordings? Fresh seeds, same settings as the headline seeds: Datasette 96, TiddlyWiki 98 (new, `record_tw.js` now
   logs `xy`; `bash agentsim/realapp2/record_seeds.sh 98`), Django 95, Wagtail 94 (all default 512x512).
   `real_summary.py` per app. **Holds** for an app if fresh caught is within 3 points of the headline and fresh false
   alarms are at most 2x headline + 0.1 per 100 steps. (Wagtail 94 is already known to fail on false alarms, run 101.)
   Also `cell_keys.py` on TiddlyWiki 98 with the item-2 bar (carry within 2 points / +0.2).
   **Result (run 106, `agentsim/fresh_check.py`, `reports/agent-fresh-check/`):** caught holds on all four (Datasette
   93.3 -> 95.8%, TiddlyWiki 96.0 -> 96.6, Django 94.9 -> 95.8, Wagtail 95.0 -> 97.5). False alarms hold for
   TiddlyWiki (0.54 -> 0.53) and Django (0.12 -> 0.06), **not** for Datasette (0.22 -> 0.56, bar 0.54) or Wagtail
   (0.04 -> 2.58, known). Written into AGENT_STUCK_RESULTS. TiddlyWiki 98 positions (`reports/agent-cell-keys-tw/`;
   3,465 of 3,802 clicks): by name 96.55% / 0.53; carry 95.69% / 0.56 (-0.86 / +0.03): **passes** — positions now
   tested on all four apps. **Next slice:** where Datasette 96's extra false alarms come from (`fa_reasons.py` on
   Datasette 56-58 vs 96), measurement only.
   **Run 107:** `fa_reasons.py reports/agent-fa-reasons-ds` (Datasette 56/57/58/96: 0.14 / 0.39 / 0.14 / 0.56, rule 4
   irrelevant, rule 1 "screen unchanged" 4 / 15 / 5 / 23 alarm steps) and new `agentsim/unchanged_fa.py
   reports/agent-unchanged-fa` (57 vs 96): every rule-1 false alarm follows normal steps that change nothing — picking
   in the "Sort by" box before Apply, reloads, typing the same address, waits. Same mechanism as seed 57, more often.
   **Pre-registered (run 107, before recording):** one more fresh Datasette seed (99, same command as 96). If its false
   alarms are <= 0.39 (the highest headline seed), 96 is read as seed-to-seed spread and the results page says
   "0.14-0.56 per recording"; if > 0.39, Datasette's false alarms are reported as higher than the headline.
   **Result: 0.69** (`reports/agent-fresh-ds99/`, 95% caught; `fa_reasons.py`: rule 1 21 alarm steps, intent 4,
   repeat 3). Above 0.39: Datasette false alarms reported as higher than the headline (AGENT_STUCK_RESULTS). Confound:
   both high seeds (96, 99) were recorded after run 104's recorder change (position lookup before each click/type,
   server-ready wait); seeds 56-58 before it. **Next slice (pre-registered run 107):** add `--no-xy` to
   `record_real.js` (skips the position lookup only) and record seed 100 with it; if its false alarms are <= 0.39 the
   lookup is the likely cause (then re-check Wagtail 94 / Django 95 / TiddlyWiki 98 the same way); if > 0.39 the
   recorder change is not the cause.
   **Run 108:** seed 100 with `--xy 0` (the flag is `--xy 0`, not `--no-xy`): 91% caught (85-96), **0.36 false alarms**
   (0.17-0.58), rule-1 alarm steps 13 (`reports/agent-fresh-ds100/`, `reports/agent-fa-reasons-ds100/`). Under 0.39, so by
   the rule above the lookup is the likely cause — but one seed each, intervals overlap. **Pre-registered (run 108, before
   recording):** seed 101 with `--xy 0`. Pooled false alarms of 100+101 vs 96+99 (the mean of the two per-seed values):
   if no-lookup <= 0.39 and lookup > 0.39, the lookup is named as the cause in the docs and the next step re-records
   one seed per other app without it; otherwise the docs say "cause unclear, seed-to-seed spread 0.14-0.69".
   **Result (run 108, `agentsim/lookup_check.py`, `reports/agent-lookup-check/`):** seed 101 `--xy 0`: 88% caught (82-93),
   0.36 false alarms (0.19-0.56). Means: without lookup 0.36, with lookup 0.62, before run 104 (56-58) 0.22 -> **lookup
   named as the cause** (by the pre-registered rule). It also raises catches (with 95.0-95.8%, without 87.5-90.8%,
   before 90.0-96.7%): the extra position lookup (up to ~1 s when an element is missing) changes the agent's timing.
   Name-vs-position comparisons (runs 101-106) stay valid (same recording both ways); fresh-seed false-alarm numbers of
   recordings made with the lookup (Datasette 96/99, Wagtail 94, Django 95, TiddlyWiki 98) are not comparable with the
   headline. **Next slice:** `--xy 0` for `record_wt.js`, `record_dj.js`, `record_tw.js`, then one fresh seed per app
   without the lookup (one per run), compared with the headline as in run 106 (same bar).
   **Run 109, pre-registered before recording:** `--xy 0` added to all three (and `XY=0` to their `record_seeds.sh`).
   Wagtail seed 102: `XY=0 ORDER=interleave bash agentsim/realapp4/record_seeds.sh 102`; `real_summary.py` and
   `fa_reasons.py`. Bar as run 106 vs the Wagtail headline (95.0%, 0.04): caught within 3 points, false alarms <= 0.18.
   Also reported: the self-check share (seeds 92/93 13.9/17.0%, lookup seed 94 1.7%).
   **Result (run 109): holds** (`reports/agent-fresh-wt102/`, `reports/agent-fa-reasons-wt102/`): 94% caught (90-97),
   0.08 false alarms (0.00-0.19); self-check share 15.7% -> rule 4 off, as on 92/93. So the seed-94 escape (runs
   101-102) was most likely the lookup too. Recording note: the session worker restarted near the end; 236 of 240
   sessions had finished; the other 4 (233, 237-239) were re-recorded with the new `--only` option against the same
   running site (not rebuilt), 0 server errors; the first pass had 1 server 500 of 702 POSTs (an add-page POST).
   **Next:** Django and TiddlyWiki without the lookup, one per run (`XY=0 bash agentsim/realapp3/record_seeds.sh 103`,
   then `realapp2 ... 104`), same bar.
   **Django 103 (run 110): holds** (`reports/agent-fresh-dj103/`, `reports/agent-fa-reasons-dj103/`): 97% caught (94-100),
   0.14 false alarms (0.03-0.28) vs headline 94.9% / 0.12 (bar: within 3 points, <= 0.34); 0 server errors, 2 trap
   sessions without a stuck label, no `xy` logged. **Next:** TiddlyWiki 104 (`XY=0 bash agentsim/realapp2/record_seeds.sh 104`).
   **TiddlyWiki 104 (run 111): holds** (`reports/agent-fresh-tw104/`): 97% caught (93-99), 0.58 false alarms (0.36-0.83)
   vs 96.0% / 0.54 (bar <= 1.18); 5 trap sessions without a stuck label. **All four without the lookup**
   (`fresh_check.py reports/agent-fresh-check-nolookup ...`): Datasette 89.2% / 0.36 (**fails on caught**, -4.1 points;
   dead clicks 55% and 45% vs 67%, blocking modal 90% and 80% vs 93%), TiddlyWiki 96.5% / 0.58, Django 97.5% / 0.14,
   Wagtail 94.1% / 0.08 (hold). This slice of item 4 is done. **Next slice:** why Datasette's dead clicks are caught
   less on 100/101 (run 87's `dead_effect.py` on 56-58 vs 100-101), measurement only.
   **Run 112 result** (`dead_effect.py reports/agent-dead-effect-fresh` + new `agentsim/dead_seed.py`): dead-click
   sessions caught 56 12/20, 57 16/20, 58 12/20, 100 11/20, 101 9/20. Same miss types as run 87 (single-click give-ups:
   3/2/4/3/6; clicks that change the screen as usual, e.g. `home`, `next-page`; never-warmed-up buttons, e.g.
   `crumb:data` 17 of 72 missed-window clicks pooled). Pooled 67% vs 50%, about 1.7 standard errors: not a new
   mechanism, read as seed spread plus the known weak spot. **Next candidate, pre-registered (run 112):** setting
   `unknown_typ` (off): a click on a button with no warm-up history is judged by rule 2 against the median typical
   effect of all known buttons (now it is never counted). Scored with `fa_fix_score.py --only=default,unknown_typ` on
   Datasette 56-58, 100, 101 and the 14 guardrails. Adopt if pooled Datasette dead clicks +5 points or more, no
   recording's caught down by more than 1 point, false alarms at most +0.2 on any.
   **Result (run 112): adopted** (`reports/agent-unknown-typ-{ds,tw,dj,sites}`, `-fresh`). Datasette dead clicks per seed
   60/80/60/55/45 -> 60/80/65/70/50% (pooled +5.0 points); all-fault caught Datasette 56 90.00 -> 92.50, 58 93.33 ->
   94.17, 100 90.83 -> 93.33, 101 87.50 -> 88.33, C varied 48 83.33 -> 86.67; every other recording identical
   (TiddlyWiki, Django, C, site2 x2, site3, Wagtail 102, Django 103, TiddlyWiki 104); false alarms unchanged on all.
   Default on; test added. **Next:** re-score the four-app headline with the new default (`real_summary.py`, as run 94).
   **Done (run 113):** headline re-scored into `reports/agent-headline-{ds,tw,dj,wt}` and `agent-headline-window-ds`:
   TiddlyWiki, Django, Wagtail byte-identical; Datasette 93 -> 94% (92-97), blocking modal 93 -> 98%, dead clicks 67 ->
   68%, false alarms 0.22 (same), stuck 5+ steps 97 -> 98%. Results table updated. Item 4's current slices are done.
5. [x] **Rule-1 false alarms after steps that normally change nothing (from run 107).** On Datasette every rule-1 false
   alarm follows normal steps such as picking in the "Sort by" box before Apply, reloads, or typing the same address.
   **Candidate `quiet_keys` (pre-registered run 114, before coding):** from the warm-up, learn the actions (kind +
   target, not wait/scroll) used 5+ times that leave the screen unchanged (16x16 hash within `hash_bits`) in 60%+ of
   their uses. An unchanged run made only of such actions and waits/scrolls, with at least one such action, needs 5
   steps for rule 1 instead of 3 (like run 84's start grace). Unlike the rejected `pause_grace`, waits alone never
   qualify. Scored with `fa_fix_score.py --only=default,quiet_keys` on Datasette 56-58, 100, 101, TiddlyWiki 69-71,
   Django 73-75, the 5 practice guardrails and the fresh Wagtail 102 / Django 103 / TiddlyWiki 104. **Adopt if** pooled
   Datasette false alarms fall by 0.05+ per 100 steps, no recording's false alarms rise, and every recording's caught
   stays within 1 point of the default (2 points on Django 73-75, whose save_hangs relies on rule 1). Otherwise
   rejected and written as a limit.
   **Result (run 114): adopted** (`reports/agent-quiet-keys-{ds,tw,dj,sites,fresh}`): caught identical on all 19
   recordings; false alarms Datasette 56 0.139 -> 0.083, 57 0.389 -> 0.167, 58 0.139 = , 100 0.361 -> 0.222, 101 0.361 ->
   0.306 (pooled 0.278 -> 0.183, -0.094); TiddlyWiki 69-71 0.50/0.67/0.44 -> 0.33/0.47/0.36; Django 73/74 0.083/0.194 ->
   0.056/0.167, 75 = ; Django 103 0.139 -> 0.056; TiddlyWiki 104 0.583 -> 0.333; site2 harsh dynamic 0.111 -> 0.056;
   others equal. Default on, test added; headline re-scored (false alarms Datasette 0.22 -> 0.13, TiddlyWiki 0.54 ->
   0.39, Django 0.12 -> 0.10, Wagtail 0.04 -> 0.03; caught unchanged). **Next:** TiddlyWiki is now the app with the most
   false alarms (0.39): `fa_reasons.py` on TiddlyWiki 69-71 to see what remains (measurement).
6. [x] **(known limit, run 115/132) TiddlyWiki's remaining false alarms (run 115).** `fa_reasons.py reports/agent-fa-reasons-tw` (69/70/71/104:
   0.33/0.47/0.36/0.33) and new `agentsim/rule_fa.py` (`reports/agent-rule-fa-tw-{dest,back,repeat}`): rule 4 alarm
   steps 17/12/14 sit in only 6/4/4 of 90 normal sessions, at clicks whose destination depends on content
   (`search-result`, `recent-first`); rule 3 "going back and forth" 6/12/11 steps, almost all `click:tab-recent >
   key:escape > click:tab-recent` (and "same action repeated" 6/10/7 at the matching Escape). That pair also goes back
   and forth in the warm-up of all three (9/1/5 times).
   **Candidate `osc_learned` (pre-registered run 115, before coding):** a pair of actions (kind + target) that goes back
   and forth (A B A B) in a warm-up session is exempt from rule 3's "going back and forth"; repeats and other pairs are
   unchanged (unlike run 67's rejected `repeat_learned`, which exempted single actions from the repeat check). Scored with
   `fa_fix_score.py --only=default,osc_learned` on the same 19 recordings as run 114. **Adopt if** pooled TiddlyWiki
   69-71 false alarms fall by 0.05+, no recording's false alarms rise, and every recording's caught stays within 1
   point of the default.
   **Result (run 115): rejected, stays off** (`reports/agent-osc-learned-{tw,ds,dj,sites,fresh}`): caught identical on
   all 19; false alarms TiddlyWiki 70 0.472 -> 0.444, TiddlyWiki 104 0.333 -> 0.306, all others equal; pooled 69-71
   0.389 -> 0.380 (-0.009, bar -0.05). Reason: the same Escape steps also raise "same action repeated", and rule 4 alarms
   overlap, so dropping one reason rarely removes the alarm. Not retried in another form (run 67's `repeat_learned`
   already failed for the repeat side). **Item 6 left open as a limit** (TiddlyWiki ~0.3-0.5 false alarms per 100 steps,
   mostly a normal open-Recent/Escape habit and content-dependent destinations). **Next:** item 1/3 stay blocked on a
   pretrained video model; next run picks a new measurement: detection delay per fault on the four apps
   (`window_recall.py`/`real_summary.py` median delay) to see where alarms are late.
7. [x] **(measured, runs 116-118, 126) How fast alarms come, per fault (run 116, measurement).** New `agentsim/delay_by_fault.py` (same delay as
   `common.evaluate`), `reports/agent-delay-a` (Datasette 56-58, TiddlyWiki 69-71), `-b` (Django 73-75, Wagtail 92-93).
   Median delay 1-3 steps everywhere (stuck periods last 6-12 steps). Slowest: blocking popups on Datasette and Wagtail
   (median 3, 90th pct 6; only 61% / 59% caught within 3 steps), Wagtail bounce_back (69% within 3, 90th pct 7),
   TiddlyWiki and Wagtail save_hangs (66% / 71%). Fastest: TiddlyWiki bounce_close (98%), Django saves (98-100%).
   **Next slice:** why blocking popups are late on Datasette/Wagtail — which rule fires first and what the agent does
   in the first 3 steps (measurement, `rule_fa.py`-style on trap sessions).
   **Run 117 measurement** (new `agentsim/late_fault.py`, `reports/agent-late-modal/`; Datasette 56-58, Wagtail 92-93,
   Django 73): blocking popups flagged after more than 3 steps: Datasette 23 of 59, Wagtail 19 of 46, Django 5 of 24.
   In late ones the agent's first 3 actions are mostly escape attempts that do change the screen: Datasette
   `navigate:address-bar` 13, `key:reload` 11, typing 8; Wagtail typing 11, `key:reload` 10, other keys 9 (rule 1's
   unchanged run is 0-1 at those steps). The first alarm then comes from rule 2 ("clicks did nothing") or rule 1 once
   the agent stops. So the delay is the agent reloading or retyping, and the page coming back with the popup.
   **Candidate `same_return` (pre-registered run 117, to test next run):** a reload or address-bar visit whose
   resulting screen is within `dest_T` of the screen before it (it came back to the same place) does not reset rule
   1's unchanged run, unless that action does so in 60%+ of its warm-up uses (then it is normal, as `quiet_keys`).
   Scored with `fa_fix_score.py --only=default,same_return` on the 19 recordings of run 114. **Adopt if** blocking-popup
   delay within 3 steps rises (Datasette 56-58 + Wagtail 92-93 pooled, `delay_by_fault.py`) by 5+ points, every
   recording's caught stays within 1 point, and no recording's false alarms rise by more than 0.05.
   **Result (run 118): adopted** (`reports/agent-same-return-{ds,tw,dj,sites,fresh}`, `reports/agent-delay-same-return`).
   Blocking popups within 3 steps: Datasette 56-58 61% -> 83% (50 of 60), Wagtail 92-93 59% -> 60% (28 of 47); pooled
   60.0% (63/105) -> 72.9% (78/107), +12.9 points. Caught: Datasette 56 92.50 -> 93.33, 100 93.33 -> 95.00, 101 88.33 ->
   91.67, Django 73 94.83 -> 95.69, TiddlyWiki 70 96.58 -> 98.29, 71 94.78 -> 95.65, 104 96.52 -> 97.39; the rest equal;
   none lower. False alarms identical on all 19. Default on; test added. Headline re-scored: Datasette 95%, TiddlyWiki
   97%, Django 95% (dead clicks 79 -> 81%), Wagtail 95%; false alarms unchanged. **Item 7 next slice:** Wagtail's
   blocking popups stayed slow (60% within 3): the agent types into the editor and presses other keys first
   (run 117) — measure whether rule 2 could judge typing (measurement).
8. [x] **Held-out check of runs 112-118's three changes (pre-registered run 119, before recording).** `unknown_typ`,
   `quiet_keys` and `same_return` were each chosen on recordings the detector had been scored on. New Datasette seed 105
   (never used), same command as seeds 100/101 (`--xy 0`), scored with `fa_fix_score.py` rows: run-111 settings (all
   three off) vs current defaults. **Holds if** current caught >= run-111 caught - 1 point and current false alarms <=
   run-111 false alarms + 0.05. Reported either way.
   **Result (run 119): holds** (`reports/agent-heldout-ds105/`, `reports/agent-fresh-ds105/`). Seed 105 recorded inside
   the run (240 sessions, 0 trap sessions without a label). Run-111 settings 92.50% caught / 0.472 false alarms;
   current defaults 94.17% / 0.361 (dead clicks 60 -> 70%, bounce_back 95% both). `real_summary.py` gives 94% (90-98) /
   0.36 (0.17-0.58) for the defaults. One recording, 20 sessions per fault: the direction is confirmed, the size is not.
   **Second app (pre-registered run 120, before recording):** new Django seed 106 (`XY=0 bash
   agentsim/realapp3/record_seeds.sh 106`, never used), same rows and same bar.
   **Result (run 120): holds** (`reports/agent-heldout-dj106/`, `reports/agent-fresh-dj106/`): run-111 settings 92.44% /
   0.056; current defaults 93.28% / 0.056 (blocking modal 96 -> 100%). Recording note: `record_dj.js` crashed twice at
   about 160 sessions (Playwright "Not attached to an active page" during a screenshot: one tab died and the unhandled
   error stopped the whole recorder). Fix: a failed episode is now dropped and listed instead (`record_dj.js`), and
   `--only` re-records chosen sessions; the 80 missing sessions were re-recorded against the same running site (not
   rebuilt; 0 server errors; no episode failed). `to_npz.py` now keeps episodes already converted. Also my own slip:
   after the first crash I deleted the converted npz files whose PNGs were already gone, so the first pass was lost
   and the seed re-recorded from a fresh site. Held-out check done on two apps.
9. [x] **Typing that does nothing (from item 7, run 121).** Measured inline on Wagtail 92/93 (16x16 hash bits changed
   by each `type` action): normal sessions intro 479/479, search 167/156, title 176/154 uses, 0% unchanged (medians
   49-70 bits); inside blocking-popup stuck periods 50-100% unchanged (intro 14/23 uses, median 1/0 bits). Rule 2
   judges clicks only. **Candidate `typing_judged` (pre-registered run 121, before coding):** rule 2 also judges `type`
   actions, against the typical effect of typing into that field learned in warm-up (3+ uses, same ratio 0.5; unknown
   fields not judged); counted in the same "2 of the last 5 actions". Scored with `fa_fix_score.py
   --only=default,typing_judged` on Wagtail 92, 93, 102, Datasette 56-58, 100, 105, TiddlyWiki 69-71, Django 73-75,
   103, 106 and the 5 practice guardrails (tw104 and realpg101 deleted this run for space). **Adopt if** Wagtail
   92+93 blocking-popup within-3-steps (`delay_by_fault.py --set=typing_judged`) rises by 5+ points or their caught
   rises, no recording's caught falls by more than 1 point, and no recording's false alarms rise by more than 0.05.
   **Result (run 121): rejected, stays off** (`reports/agent-typing-{wt,ds,tw,dj,sites}`, `reports/agent-delay-typing`
   vs `reports/agent-delay-default-wt`). Wagtail gains: caught 92 95.83 -> 96.67, 93 95.00 -> 96.67, false alarms the
   same; blocking popups within 3 steps 60% -> 62% (+2, bar +5). But false alarms rise far past +0.05 elsewhere:
   TiddlyWiki 69/70/71 0.333/0.472/0.361 -> 0.528/0.833/0.861, Datasette 57 0.167 -> 0.333, C varied 48 0.361 -> 0.806,
   site2 harsh dynamic 0.056 -> 1.056, C 0.028 -> 0.056. Django all identical. Reason: on these apps typing into some
   fields normally changes little (median effect is a poor yardstick there). Written as a limit: typing under a
   popup is a strong signal on Wagtail only; a per-field reliability check would be a new candidate, not a retry.
10. [x] **Wagtail bounce_back late (run 122).** `late_fault.py reports/agent-late-bounce-wt bounce_back` (Wagtail
   92-93): 14 of 45 caught periods flagged after 3+ steps, first alarm mostly rule 1; first actions typing and
   `key:reload` with rule 1's run at 0. Inline check: on Wagtail `dest_T` = 0 (rule 4 is off there, so run 118's
   `same_return` only accepts identical screens); reload/address-bar steps inside bounce periods change a median 13 / 11
   hash bits (22-23% within dest_T), normal ones 55 / 56 (3%).
   **Candidate `return_fallback` (pre-registered run 122, before coding):** when `dest_T` is 0, `same_return` uses
   instead 0.25 x the median hash change of reload/address-bar actions in the warm-up (needs 5+ uses; else unchanged).
   Scored with `fa_fix_score.py --only=default,return_fallback` on the 21 recordings of run 121 and
   `delay_by_fault.py --set=return_fallback` on Wagtail 92-93. **Adopt if** Wagtail bounce_back within 3 steps rises
   by 5+ points or Wagtail caught rises, no recording's caught falls by more than 1 point, and no recording's false
   alarms rise by more than 0.05.
   **Result (run 122): adopted** (`reports/agent-retfb-{wt,ds,tw,dj,sites}`, `reports/agent-delay-retfb` vs
   `reports/agent-delay-default-wt`): Wagtail bounce_back within 3 steps 31/45 (68.9%) -> 35/47 (74.5%), caught 45 -> 47
   of 48; blocking modal within 3 28/47 -> 30/48; Wagtail 93 caught 95.00 -> 97.50 (92, 102 equal); only other change
   Datasette 56 false alarms 0.083 -> 0.111 (+0.028); none caught lower. Default on; test
   `test_return_fallback_used_only_when_dest_T_is_zero` (and `return_T` initialised in `__init__`). Headline: Wagtail
   95 -> 97% (94-99), Datasette false alarms 0.13 -> 0.14.
   **Held-out check (pre-registered run 123, before recording):** new Wagtail seed 107 (`XY=0 ORDER=interleave bash
   agentsim/realapp4/record_seeds.sh 107`, never used), `fa_fix_score.py` rows run111 / run121 / default. **Holds if**
   default caught >= run121 caught - 1 point and default false alarms <= run121 + 0.05 (run111 reported for the whole
   set of runs 112-122).
   **Result (run 123): holds formally, but exposes a bigger problem.** Seed 107 (240 sessions, 0 server errors of 732
   POSTs, 0 unlabelled): run111 95.00% / 2.500; run121 95.83% / 2.472; default 95.83% / 2.472 (run 122's change makes
   no difference here). False alarms ~2.5: `fa_reasons.py reports/agent-fa-reasons-wt107`: self-check share 9.6% (bar
   10%), rule 4 on, all 227 alarm steps from rule 4, 0.00 with rule 4 off. `selfcheck_why.py
   reports/agent-selfcheck-why-wt107` (107 vs 102, 92): same mechanism as seed 94 (half-warm-up threshold 7 vs 5
   bits; `section` drifts: 19/99 unknown in the check, 126/207 after). Run 109's attribution of seed 94 to the lookup
   is withdrawn (docs corrected).
11. [x] **Wagtail rule-4 self-check misses on 2 of 5 recordings (run 123).** Earlier fixes rejected (run 102:
   full-warm-up threshold, per-button drop: both switched rule 4 off on practice sites where it catches bounce-backs).
   Not to be retried. **Next:** measurement only — compare per-button drift of `section` across the five Wagtail seeds
   and the guardrails, to find a signal that separates "drifting button" from "button whose destinations differ"
   before proposing anything.
   **Measured (run 124, new `agentsim/dest_trend.py`, `reports/agent-dest-trend-{wt,guard}`):** per button, the share of
   clicks in warm-up sessions 10-19 / 20-29 landing on a destination unseen in earlier warm-up sessions, vs the share
   unknown after warm-up (sessions 30-59). Wagtail `section`: 10-27% during warm-up on all four seeds (92, 93, 102,
   107), then 47 / 61 / 56 / 61% after. Guardrail buttons with similar warm-up novelty stay low after warm-up: site2
   harsh dynamic `#search` 50/35% -> 23%, TiddlyWiki `edit` 18/38% -> 2%, C `#item-red` 50/17% -> 23%. **So no
   warm-up-only signal separates them:** Wagtail's drift starts after the warm-up (the site's content keeps changing
   as the agent edits pages). Online learning (`dest_online`, run 68) was already rejected. **Item 11 closed as a
   limit**: STUCK_DETECTOR says to turn rule 4 off for apps whose pages change as they are used (Wagtail).
   Idea kept, not pre-registered: a cross-session per-button "unknown rate" gate during use (needs a scorer that
   keeps state across sessions in time order).
12. [x] **Held-out TiddlyWiki (pre-registered run 125, before recording).** New seed 108 (`XY=0 bash
   agentsim/realapp2/record_seeds.sh 108`, never used), `fa_fix_score.py` rows run111 (all of runs 112-122 off; this
   run also adds `return_fallback: False` to that row; runs 119-120's held-out numbers were scored before that and are
   left as they were) vs default. **Holds if** default caught >= run111 - 1 point and default false alarms <= run111 + 0.05.
   **Result (run 125): holds** (`reports/agent-heldout-tw108/`, `reports/agent-fresh-tw108/`). Seed 108: 240
   sessions, 2 trap sessions without a label. run111 98.31% / 0.500; default 98.31% / 0.333 (precision 82 -> 85%).
   Held-out checks now on all four apps: Datasette 105 (+1.7 points, -0.11 false alarms), Django 106 (+0.8, same),
   Wagtail 107 (+0.8, -0.03), TiddlyWiki 108 (same, -0.17). Recording note: the script printed "Terminated" at its
   final `pkill` and its wrapper's exit line was lost; all 240 sessions were converted and PNGs deleted (cause not
   found, UNVERIFIED).
13. [x] **Hanging saves flagged late (item 7 slice, run 126, measurement).** `late_fault.py reports/agent-late-savehang
   save_hangs` (TiddlyWiki 69-71, Wagtail 92-93): late (> 3 steps) TiddlyWiki 24 of 70, Wagtail 14 of 48. The first
   click on the hanging save (`confirm`, `save-draft`) is not counted as doing nothing (the page shows the save
   starting, which looks like progress); then reloads and Escape change the screen and reset rule 1. Only rule 4
   ("did not lead where it usually does") can flag that first click. Informative run with rule 4 forced on for
   Wagtail (`delay_by_fault.py --set=dest_selfcheck=false`, `reports/agent-delay-wt-rule4on`, new `=false` form):
   within 3 steps save_hangs 71 -> 92%, blocking modal 62 -> 81%, dead clicks 76 -> 93%, dead clicks caught 41 -> 43
   of 48 — but rule 4 on is what gives Wagtail ~1.5-2.5 false alarms (runs 90-94, 123). It would need rule 4 on for
   stable buttons (`save-draft`: 0-9% unknown after warm-up) and off for the drifting `section`, which the warm-up
   cannot tell apart (item 11). Not a candidate; written as the cost of the Wagtail setting.
14. [x] **A rule-4 gate that learns during use (run 127, from item 11's kept idea).** New scoring mode `STREAM=1` in
   `fa_fix_score.py`: after warm-up, all test sessions run through ONE detector in a fixed time order (normal and
   fault sessions alternating: normal 0, fault 0, normal 1, ...; the rest appended); `reset()` between sessions as now,
   but settings may keep memory across sessions. Sanity check: rows without such memory must equal the normal mode.
   **Candidate `dest_gate` (pre-registered run 127, before coding):** per rule-4 button, remember whether each of its
   last 20 judged clicks (across sessions) landed on an unknown destination; once 10+ are remembered and more than 30%
   were unknown, rule 4 stops judging that button (it is judged again if the share falls back). Rows: `dest_gate`
   (self-check as now) and `dest_gate_on` (gate + `dest_selfcheck=False`, i.e. rule 4 kept on and only drifting
   buttons dropped). Scored in stream mode on Wagtail 92, 93, 102, 107, Datasette 56-58, 105, TiddlyWiki 69-71, 108,
   Django 73-75, 106 and the 5 practice guardrails. **Adopt a row if** no recording's caught falls by more than 1
   point and no recording's false alarms rise by more than 0.05 versus the default, and Wagtail 107's false alarms
   fall to 0.5 or less; `dest_gate_on` additionally only if it beats `dest_gate` on Wagtail caught or delay.
   **Result (run 127): both rows rejected** (`reports/agent-gate-{wt,ds,tw,dj,sites}`, stream mode; first pass had a bug
   — the self-check's helper detector also ran the gate, which kept rule 4 on where it should be off; fixed and all
   rows re-run). Wagtail 107 2.472 -> 0.000 false alarms, caught equal; TiddlyWiki false alarms -0.03 to -0.11;
   Datasette and Django identical; stream-mode default rows equal the normal mode. But practice sites lose catches:
   site2 hard 98.33 -> 86.67, C varied 48 86.67 -> 83.33, C 97.50 -> 95.83, site3 96.67 -> 95.83 (bounce-back sessions
   feed the gate, as with run 68's `dest_online`). `dest_gate_on` also raises Wagtail 92 false alarms 0.028 -> 0.139.
   **Variant `gate_clean` (pre-registered run 127 after that result, before coding):** same gate, but a session's
   rule-4 outcomes are added to the gate only when the session ends, and only if it raised no alarm from any rule other
   than rule 4. Same scoring and bar (row `gate_clean`, self-check as now).
   **Result: rejected by the bar, narrowly** (`reports/agent-gateclean-{sites,sites2,wt,wt2,tw,ds}`, stream mode; 15 of
   the 21 recordings, the rest not run in time: Datasette 56/58, TiddlyWiki 70, Django 73-75). Wagtail 107 false alarms
   2.472 -> 0.000 (caught equal); TiddlyWiki 108 0.333 -> 0.306; site2 hard, C, site2 harsh dynamic, site3, Wagtail 92,
   93, 102, Datasette 57/105, Django 106, TiddlyWiki 69/71 identical; **C varied 48 caught 86.67 -> 85.00 (-1.67, two
   sessions; bar -1)**, false alarms 0.361 -> 0.333. Stays off. **Next slice (measurement, no tuning):** which two C
   varied 48 sessions are lost and why; then, if it is one identifiable mechanism, pre-register one fix and test it
   on a fresh recording as well as the 21.
   **Measured (run 128, new `agentsim/gate_lost.py`, `reports/agent-gate-lost/`):** the two lost C varied 48 periods
   (infinite_spinner 11-20, dead_button 20-29) are at clicks on `#submit` / `#add`, which the gate had switched off
   (20 remembered, 35% unknown), although after warm-up these buttons land on an unknown destination in 0% of normal
   clicks (run 124). Inline count of what fed the gate: C varied 48 normal sessions 1,761 clicks / 65 unknown (3.7%),
   fault sessions 576 / 90 (15.6%); Wagtail 107 normal 1,790 / 416 (23%), fault 171 / 49. So fault sessions whose
   only alarm was rule 4's (or none) still fed it. **Variant `gate_quiet` (pre-registered run 128, before coding):** as
   `gate_clean`, but a session feeds the gate only if it raised no alarm at all. Stream mode on all 21 recordings, same
   bar as item 14 (Wagtail 107 false alarms <= 0.5; no recording's caught -1+; no false alarms +0.05+).
   **Result on the 21 (run 128): passes** (`reports/agent-gatequiet-{wt,sites,ds,dj,tw}`): caught identical on all 21;
   false alarms equal on 18, lower on Wagtail 107 (2.472 -> 0.000), TiddlyWiki 108 (0.333 -> 0.306), C varied 48
   (0.361 -> 0.333). Because the variant was shaped after looking at C varied 48, **adoption waits for a fresh
   recording (pre-registered run 128):** new Wagtail seed 109 (`XY=0 ORDER=interleave bash
   agentsim/realapp4/record_seeds.sh 109`), stream mode, default vs gate_quiet: adopt if caught >= default - 1 point and
   false alarms <= default + 0.05 (and, if rule 4 stays on there, false alarms <= 0.5).
   **Fresh check (run 128): holds, gate adopted (`dest_gate`, `gate_clean`, `gate_quiet` now on by default).** Wagtail
   109 recorded (240 episodes, 1 server error in 746 saves), `reports/agent-gatequiet-wt109`: default and gate_quiet
   identical, 94% caught / 0.06 false alarms (the self-check switched rule 4 off on this seed, 26.8% unknown,
   `reports/agent-fa-reasons-wt109`, so the gate had nothing to do here; the 0.5 cap did not apply). Headline
   re-scored with the gate on (`real_summary.py`, four apps): files identical to before. Test
   `test_dest_gate_learns_only_from_quiet_sessions` added. **Caveat:** the gate only helps when one detector sees
   many sessions in a row (as `stuck_cli.py` does); its only measured win is Wagtail 107 (2.47 -> 0 false alarms).
15. [x] **How fast the rule-4 gate helps (run 129, measurement).** New `agentsim/gate_speed.py`
   (`reports/agent-gate-speed`, stream order): Wagtail 107 false alarms per block of 10 normal sessions, gate off
   1.25-3.50, gate on 0.00 in every block including sessions 1-10; TiddlyWiki 108 equal except sessions 61-70 (0.50 ->
   0.25). Session-by-session check (inline): the warm-up does not feed the gate (empty after `warm_up`); each quiet
   Wagtail session adds ~7 clicks on the drifting button, so the gate has its 10 after 2 normal sessions; without the
   gate the first false alarm came in the 4th normal session. Fault sessions did not feed it (memory unchanged after
   them). **Caveat:** in real use the gate is empty for the first one or two quiet sessions after warm-up.
16. [x] **With the gate, can rule 4 stay on everywhere? (run 130)** Run 126 showed rule 4 off (by the warm-up
   self-check) costs Wagtail speed (hanging saves within 3 steps 71% vs 92%); run 127's `dest_gate_on` (gate without
   the quiet-session rule) raised Wagtail 92 false alarms. **Candidate `gate_on_all` (pre-registered run 130, before
   scoring):** current defaults (gate with gate_clean + gate_quiet) plus `dest_selfcheck=False`. Stream mode
   (`fa_fix_score.py`, STREAM=1) on all 22 recordings (the 21 of item 14 + Wagtail 109). **Adopt if** no recording's
   caught falls by more than 1 point and no recording's false alarms rise by more than 0.05, and Wagtail (pooled over
   92, 93, 102, 107, 109) gains caught or median delay. Otherwise the gate stays as is and the CMS advice stays.
   **Result (run 130): rejected** (`reports/agent-gateonall-{wt,wt2,sites,ds,tw,dj}`, stream mode, 22 recordings).
   Identical on all 17 non-Wagtail recordings (the self-check already keeps rule 4 on there, so the row changes
   nothing). Wagtail median delay 3 -> 1-2 steps and caught 92 +0.8, 102 +1.7, 93 -0.8, but false alarms 92 0.028 ->
   0.389, 93 0.028 -> 0.306, 102 0.083 -> 0.333, 109 0.056 -> 0.083 (bar +0.05); 107 unchanged (0.000). The gate only
   drops a button after >30% unknown landings; on these seeds rule-4 false alarms come from buttons below that share.
   Not retried with a lower share (that would be tuning on the same data). CMS advice stays; item closed.
17. [x] **Fresh check of the gate where rule 4 is on (run 131).** Wagtail 109 (run 128) did not test the gate (rule 4
   was off there). **Pre-registered run 131, before recording:** new TiddlyWiki seed 110 (`XY=0 bash
   agentsim/realapp2/record_seeds.sh 110`), `STREAM=1 fa_fix_score.py --only=default,no_gate` (`no_gate` =
   `dest_gate=False`). The gate holds if default caught >= no_gate - 1 point and default false alarms <= no_gate +
   0.05; otherwise it is switched off again.
   **Result (run 131): holds, but the gate again did nothing** (`reports/agent-gate-tw110`). TiddlyWiki 110 (240
   episodes, 2 fault episodes without a stuck label dropped by the converter): default = no_gate, 98% caught, 0.67
   false alarms per 100 steps, median delay 2. No button on this seed lands somewhere unknown often enough to be
   gated. 0.67 is above TiddlyWiki's earlier 0.31-0.47 (one seed; not investigated this run, UNVERIFIED cause).
   Gate stays on: across 23 recordings it changed only Wagtail 107 (2.47 -> 0) and small false-alarm drops.
   **Cause of TiddlyWiki 110's 0.67 (run 132, measurement):** `fa_reasons.py reports/agent-fa-reasons-tw110` and
   `rule_fa.py reports/agent-rule-fa-tw110-*`: alarm steps going back and forth 29 (14 of 90 sessions; 21 at
   `click:tab-recent`), clicks did nothing 22, screen unchanged 19 (seed 108: 6 / 0 / 0). Inline count of the
   normal-use habit `tab-recent > escape > tab-recent` per 100 normal test steps: seeds 69/70/71/108 0.17-0.28,
   seed 110 0.64. So the same habit as item 6, done 2-4x as often by the scripted agent on this seed; not a new
   failure. Known limit (item 6), no change.

## Done

* [x] Self-check with a wider time gap (2026-12-21, run 96): `selfcheck_size.py --thirds`,
  `reports/agent-selfcheck-size/selfcheck_thirds.md`. Learn on the first third, judge the last third: Wagtail 92 / 93
  17.6 / 22.4% (N = 30), 15.5 / 26.8 (N = 40); but TiddlyWiki 69 14.7 / 10.7 and TiddlyWiki 70 8.0 / 10.0 rise too (its
  notes also change over time). Gap 2.9 points at N = 30 (current check 6.8): not wider at both sizes. **Line closed**;
  the current check and its limit stay.
* [x] Averaged self-check (2026-12-20, run 95): `selfcheck_size.py` "avg" columns (`reports/agent-selfcheck-size`):
  clicks pooled over four splits (first/second half both ways, odd/even both ways). Wagtail 92 / 93: 8.4 / 10.3% (N =
  20), 9.9 / 11.6 (30), 7.6 / 9.5 (40); highest other: 7.1 (TiddlyWiki 69), 7.9 (TiddlyWiki 70), 7.8 (TiddlyWiki 70).
  Gaps 1.3 / 2.0 / -0.2 points: **worse than the plain split** (-3.2 / 6.8 / 3.4). Odd/even splits mix early and late
  sessions, hiding the drift the check is meant to see. Not pursued.
* [x] Self-check line, firmness (2026-12-20, run 94): new `selfcheck_size.py`, `reports/agent-selfcheck-size`.
  Self-check share at warm-up N = 20 / 30 / 40: Wagtail 92 6.0 / 13.9 / 11.2%, Wagtail 93 11.2 / 17.0 / 15.8, Wagtail 91
  9.0 / 5.7 / 3.6; highest non-Wagtail 9.2 (C varied 48) / 7.1 (TiddlyWiki 69) / 7.8 (TiddlyWiki 70). With 20 sessions
  the 10% line would miss Wagtail 92; with 40 the gap is 3.4 points. Written into STUCK_DETECTOR as a limit (use 30+).
* [x] Headline numbers with all adopted settings (2026-12-20, run 94): `real_summary.py` into
  `reports/agent-headline-ds/-tw/-dj/-wt`, `window_recall.py` into `agent-headline-window-*` (one app per call: all 11
  recordings at once ran out of memory). Datasette, TiddlyWiki, Django pooled sections identical to the run 70-74
  reports. Wagtail 92-93: 95% caught (92-98), 0.04 false alarms (0.00-0.10), dead clicks 85%, stuck 5+ steps 97% of 235.
  Table in `AGENT_STUCK_RESULTS.md` now has four rows.
* [x] Warm-up self-check for rule 4 (2026-12-20, run 93, pre-registered): **adopted, on by default**
  (`dest_selfcheck`). `fa_fix_score.py --only=default,dest_selfcheck`: (a) Wagtail 92 96.67 -> 95.00%, 1.53 -> 0.03;
  Wagtail 93 95.83 -> 95.00%, 2.78 -> 0.06 (`reports/agent-dest-selfcheck-wt`). (b) all 14 guardrail sets identical
  (`-guard-real`, `-guard-sites`). (c) Wagtail 91 (normal first) unchanged 94.87%, 0.83: the check does not fire
  (share 5.7%), the known blind spot. Caveat: the 10% line was chosen after seeing all recordings' warm-up shares
  (warm-up data only); TiddlyWiki 69 is at 7.1%, close to it.
* [x] Destination-miss share, measurement (2026-12-20, run 93): new `miss_share.py`, `reports/agent-miss-share`
  (17 recordings). Share of known-button clicks landing on an unknown destination (no other rule firing): second half
  of warm-up scored by the first half: Wagtail 92 / 93 13.9 / 17.0%, Wagtail 91 5.7%, Datasette 0.3-1.8, TiddlyWiki
  3.1-7.1, Django 0.0, practice 0.9-5.0. Normal test sessions: Wagtail 18.7 / 24.0 / 12.1, others 0.0-7.3. Fault
  sessions 6.2-42.5 everywhere, so a running window (worst 10 sessions in a row: 7.7-51.4%) cannot tell drift from faults.
* [x] Wagtail in the results summary (2026-12-20, run 92): seed 93 recorded interleaved (0 unlabelled trap sessions;
  server 1 error of 734 saves: a real Wagtail race, the same new page submitted twice -> "slug already in use" raised
  as a 500, normal session 105). Pooled 92-93 (`reports/agent-real-summary-wt`): **96% caught (93-98), 2.15 false
  alarms (1.82-2.51)**, dead clicks 90%; stuck 5+ steps 98% of 235 (`reports/agent-window-recall-wt`). Seed 93 alone:
  96%, precision 63%, 2.78 false alarms, all rule 4. Rule 4 off (`reports/agent-wt-rule4-off`): 95% / 95% caught,
  0.03 / 0.06 false alarms. Row added to `AGENT_STUCK_RESULTS.md`.
* [x] Confirmed destination learning (2026-12-20, run 91, pre-registered): **rejected**, `dest_confirm` stays off.
  (a) PASS Wagtail 92: false alarms 1.53 -> 0.03, recall 96.67 -> 95.83 (`reports/agent-dest-confirm-wt92`). (b) FAIL
  (`reports/agent-dest-confirm-guard-real`, `-guard-sites`): C 97.5 -> 90.0, site2 hard 98.3 -> 85.0, C varied 48 83.3
  -> 71.7, site2 harsh dynamic 86.7 -> 84.2, Datasette 56 / 57 -1.67, TiddlyWiki 70 -0.85, Django 74 -0.84; bounce_back
  loses most (site2 hard 95 -> 45): after a bounce the next click works, which "confirms" the wrong page as a
  destination (the run-68 failure again). False alarms equal or lower everywhere. Documented as a limit.
* [x] Wagtail fair recording order (2026-12-20, run 91): new `dest_drift.py`, `reports/agent-dest-drift`. Seeds 90-91
  (normal sessions first): section-screen distance to warm-up median 3-4 in normal sessions, 10-14 in fault sessions,
  also before the fault starts and for every fault type (inline check). Seed 92 recorded with `ORDER=interleave` (0
  unlabelled trap sessions, server 0 errors of 744 saves): normal and fault sessions alike, median 6-7, 40-55% beyond
  dest_T. So the cause is the site changing over time, not the fault sessions. Fair result
  (`reports/agent-real-summary-wt92`): **97% caught (93-99), precision 71%, 1.53 false alarms (1.11-1.97)**; all 50
  unmatched alarm events in fault sessions are rule 4 (`reports/agent-off-label-wt92`). `dest_online` (informative,
  `reports/agent-wt92-dest-online`): 96%, 0.14.
* [x] Wagtail low precision, diagnosis (2026-12-20, run 90): new `off_label.py`, `reports/agent-off-label`. Seed 90:
  106 of 237 alarm events in fault sessions match no label (63 after the last label, 42 before the first); 103 of the
  106 are rule 4 at a section click. Seed 91: 134 of 254, 133 rule 4 at a section click. Django 73: 2 of 116. Section
  clicks with a rule-4 alarm (seed 90): 0 of 616 in normal sessions vs 104-149 per 60 fault sessions; distance of the
  section screen to the nearest warm-up destination: median 4 bits in sessions 20-119, 12-14 from session 120 on
  (dest_T 6). Cause: shared-state drift of section lists plus recording order. Why the jump is so sharp at session 120:
  UNVERIFIED. Seed 91 (same order): 95% caught, precision 47%, 0.83 false alarms (`reports/agent-real-summary-wt`).
* [x] Wagtail slice 1 (2026-12-20, run 89): wagtail 7.4.5 from PyPI in `runs/realapp4/venv`; page tree of 1 home,
  4 sections x 10 pages, 300 logins; recorder with five goals (open via explorer, search, save draft, publish via
  "More actions", add page) and the usual five faults. Smoke tests found and fixed: CDP screenshot detach (reconnect;
  the same error crashed run 84's first Django 81 attempt), slow saves and page loads (checks re-tried up to 2.5-3 s).
  Seed 90: 240 sessions, 1 unlabelled trap session, server 0 errors of 742 saves, normal failed steps 5 of 4,313.
  Default detector (`reports/agent-real-summary-wt90`): 98% caught (96-100), precision 55%, 0.08 false alarms (0.00-0.17).
* [x] Scroll-aware click check (2026-12-20, run 88): **rejected**, `click_shift` stays off. Gate (a) Datasette
  dead-click recall pooled over 56, 57, 58, 86: 67.5% -> 70.0% (+2.5, needed +3; only seed 58 changed, 60 -> 70%),
  false alarms unchanged (`reports/agent-click-shift-ds`); (b) and (c) not run since (a) failed. Reason (frames of seed
  57 session 177): the browser scrolls more than a full screen to reach the dead link, so old and new screens do not
  overlap and no shift can match. Which clicks gave seed 58's 2 extra sessions: UNVERIFIED. Documented as a limit.
* [x] Datasette next-page check (2026-12-20, run 88): not a recorder slip. All 7 next-page clicks in dead-click
  windows logged `progressed: false` and an unchanged URL; frames (seed 57, session 177, steps 5-7) show the browser
  scrolled down to the "Next page" link (then the agent used the address bar). The big screen change is the scroll. Real limit of rule 2.
* [x] Datasette dead clicks diagnosis (2026-12-20, run 87): new `dead_effect.py`, `reports/agent-dead-effect`
  (seeds 56-58, 86). Missed sessions (26): stuck 4.6 steps, 1.7 clicks, 13 have only 1 click (rule 2 needs 2). Of 45
  clicks in missed windows 19 were measured "did nothing"; the rest hit top-bar links that the fault does not block (home
  7, crumb:data 11, never clicked in warm-up so no typical change), filter-apply at 0.67 of typical (3), and next-page at
  5-6x typical (4, see item 5). A looser threshold (0.75) would mark 122 normal clicks bad to win at most 3 clicks:
  **no detector candidate found**. Most misses are short windows where the agent barely clicks a dead button.
* [x] Patient agents on Datasette and TiddlyWiki (2026-12-20, run 86): `--patience` added to `record_real.js` and
  `record_tw.js`; seeds 86 (Datasette) and 87 (TiddlyWiki) recorded with P = 0.6. Default detector
  (`reports/agent-patient-ds`, `reports/agent-patient-tw`): Datasette 86 93.3% caught, 0.19 false alarms (seeds 56-58:
  90.0 / 96.7 / 93.3%); TiddlyWiki 87 100% caught, 0.50 (seeds 69-71: 96.6 / 96.6 / 94.8%). Django 81 (run 84): 92.4% vs
  94.8-95.0%. None is more than 3 points below its app: **not a limit**.
* [x] Start grace (2026-12-20, run 85): **adopted, on by default** (`start_grace`). Waits/scrolls before a session's
  first other action need 5 steps before rules 1 and 3 fire. (a) Django 80 false alarms 2.06 -> 0.81, recall 93.3% ->
  93.3%; (b) patient Django 81 unchanged (92.4%, 0.11); (c) all 14 guardrail sets identical
  (`reports/agent-start-grace-dj`, `-guard-real`, `-guard-sites`). Caveat: only the lingering-start recording has such
  pauses, so the evidence is narrow; pauses later in a session still raise false alarms.
* [x] Pause grace for rules 1 and 3 (2026-12-20, run 84): **rejected, stays off** (`pause_grace`). (a) PASS Django 80
  false alarms 2.06 -> 0.81, recall unchanged (`reports/agent-pause-grace-dj80`). (b) FAIL on the patient seed 81
  (`--patience 0.6`, `reports/agent-pause-grace-dj81`): save_hangs 100% -> 100%, but all faults 92.4% -> 89.1% (-3.4,
  limit 2; blocking_modal 92 -> 83, bounce_back 96 -> 92, dead_clicks 75 -> 71). (c) FAIL: C varied 48 83.3% -> 81.7%
  (-1.7, limit 1); other 13 sets 0 except TiddlyWiki 70 -0.85; no false alarms gained (`reports/agent-pause-grace-guard-real`,
  `-guard-sites`). Documented as a limit.
* [x] Hangs vs harmless pauses, diagnosis (2026-12-19, run 83): `pause_hang.py reports/agent-pause-hang` (practice
  C, site2 hard, Datasette 56-58, TiddlyWiki 69, Django 73-75, 80). In hang windows our agent is idle (wait/scroll) in only
  5-16% of steps; it mostly retries, reloads or presses Escape. Rules 1/3 raise the first alarm in 9-16 of 20 Datasette
  hang labels, and 1-8 of 20 would be missed without them; on Django and the practice sites other rules catch every hang.
  In normal sessions, "screen unchanged" false alarms come right after 3 idle steps in 45 of 46 cases on Django 80, and
  mostly after some idle steps elsewhere. Caveat: a real agent may simply wait during a hang -> next item tests that.
* [x] Worst case for the look check: an agent that lingers on an unfamiliar first page (2026-12-19, run 82,
  pre-registered in run 81): `record_dj.js --start random --linger 3`, seed 80 (0 server errors of 390 saves, 0 failed
  normal steps), `look_shift.py reports/agent-look-linger-dj`. Home-start warm-up (dj73 / dj74) on lingering test: 92% /
  93% caught, dead clicks 83% / 83%, 1.28 / 1.36 false alarms; linger/linger: 93%, 83%, 2.06. **Not a limit** for the look
  check (it switched rule 4 off in only 19 / 0 of 209 sessions; no recall lost). New finding: the 3 idle steps
  themselves cause the false alarms in every row (rules 1 and 3) -> next item.
* [x] Sessions that start on different pages (2026-12-19, run 81, pre-registered in run 80): `record_dj.js --start
  random`, seed 79 (0 server errors of 449 saves, 0 failed normal steps), `look_shift.py reports/agent-look-start-dj`.
  Home-start warm-up (dj73 / dj74), random-start test: 91% / 92% caught, 0.08 / 0.19 false alarms per 100 steps;
  random/random: 91%, 0.11; dead clicks 67-71% vs 67%. **Not a limit.** Caveat: the look check never switched rule 4 off
  (0 of 208 sessions in every row) because the agent's first action is almost always "Home" -> next item tests an
  agent that lingers.
* [x] Window size after warm-up (2026-12-19, run 80, pre-registered in run 79): `record_dj.js --size 768x512`,
  seed 78 (0 server errors of 457 saves, 0 failed normal steps), `look_shift.py reports/agent-look-size-dj`. 512x512
  warm-up, 768x512 test: **97% caught, 0.06 false alarms per 100 steps**, identical to 768/768; the look check turned
  rule 4 off in 207 of 207 sessions. **Not a limit.** Reverse (768 warm-up, 512 test): 95%, 0.25 (vs 0.08 for 512/512);
  the extra alarms are rule 2 ("clicks did nothing": a button's usual amount of change is learned on squeezed frames)
  -> a minor limit in that direction, not fixed.
* [x] Look check that also notices layout (2026-12-19, run 79, pre-registered in run 78): setting `look_layout`,
  **adopted, on by default.** The session look check also compares the first 3 screens with warm-up sessions' first 3
  screens by 16x16 average hash (threshold = largest leave-one-session-out distance among warm-up first screens); rule 4 is
  off if all 3 are beyond the brightness OR all 3 beyond the layout threshold. (a) zoom-1 warm-up / zoom-1.25 test:
  **0.06 false alarms per 100 steps (was 0.33)**, 93% caught, rule 4 off in 208 of 208 sessions; dark-mode rows as run 77
  (0.06 / 0.08); same-look controls: rule 4 off in 0 sessions (`reports/agent-look-layout-dj`). (b) all 14 guardrail
  sets identical to the default (`reports/agent-look-layout-guard-real`, `-guard-sites`).
* [x] Zoom (2026-12-19, run 78, pre-registered): `record_dj.js --zoom 1.25` (CSS zoom on every page), seed 77,
  `look_shift.py reports/agent-look-zoom-dj`. Same zoom: 93% caught, 0.06 false alarms per 100 steps. Warm-up at zoom 1,
  test at 1.25: 93% caught, **0.33 (0.08-0.64)**: 5.5x, **a real limit** by the pre-registered rule (small in absolute
  terms). The look check switched rule 4 off in 200 of 208 sessions; all 21 remaining rule-4 alarm steps are in the other
  8 (zoom barely changes brightness). Reverse (zoom warm-up, zoom-1 test): 96%, 0.08, look check on in 205 of 206.
* [x] Look check once per session (2026-12-19, run 77, pre-registered in run 76): setting `look_session`,
  **adopted, on by default.** Rule 4 is off for a session whose first 3 screens are all further than `look_T` from every
  warm-up screen (grey-level histograms, as run 76). (a) light-73 warm-up / dark-76 test: **0.06 false alarms per 100
  steps** (was 6.92), caught 93% (was 97% with precision 36%); reverse dark-76 / light-73: 0.08 (was 7.11)
  (`reports/agent-look-session-dj`). (b) all 14 guardrail sets byte-identical to the default
  (`reports/agent-look-session-guard-real`, `-guard-sites`): it never switched on when the look had not changed.
* [x] Look-change guard for rule 4, per step (2026-12-19, run 76, pre-registered design pinned before testing):
  setting `look_guard` (off). **Rejected.** (a) passed: light-73 warm-up / dark-76 test 6.92 -> **0.06** false alarms
  per 100 steps, caught 97% -> 93% (`reports/agent-look-guard-dj`); same-look rows unchanged. (b) failed: guardrails
  (`reports/agent-look-guard-guard-real`, `-guard-sites`) lost recall: Datasette 56 90% -> 88% (popups 80% -> 65%),
  57 97% -> 95% (popups 100% -> 90%), practice C 98% -> 96%, site3 97% -> 96%; TiddlyWiki and Django identical. Cause:
  the injected popup darkens the whole screen, which the guard takes for a theme change, so rule 4 goes quiet exactly
  when a popup blocks the agent.
* [x] Does the warm-up have to match the app's look? (2026-12-19, run 75, pre-registered): Django dark mode
  (`record_dj.js --theme dark`, seed 76), `look_shift.py reports/agent-look-shift-dj`. Same look: 94% caught, 0.11 false
  alarms per 100 steps (dark/dark); 95%, 0.08-0.14 (light/light controls). Light warm-up, dark test: 97% caught but
  **6.92 false alarms (6.08-7.72)**, 63x; reverse 7.11. **A real limit** by the pre-registered rule: re-run the warm-up
  when the app's look changes. Cause: all extra alarms are rule 4 (usual destinations are remembered as pictures).
* [x] Django admin third seed and three-app table (2026-12-19, run 74): seed 75 (0 server errors of 451 saves, 0
  failed steps in normal sessions); seeds 73-75 pooled (`reports/agent-real-summary-dj`, now replacing the seed-72
  report): **95% caught (93-97%), 0.12 false alarms per 100 steps (0.06-0.19)**, dead clicks 79% (69-89%); stuck 5+
  steps 98% of 330. Three-app table added to `docs/AGENT_STUCK_RESULTS.md`. Recording loop saved as
  `agentsim/realapp3/record_seeds.sh`.
* [x] Django admin seeds 73-74 (2026-12-19, run 73): the 26 failing "Home" clicks of seed 72 were a recorder
  artefact: SQLite refused 6 of 485 saves ("database is locked") when sessions saved at once, so some normal sessions
  really hit an error page. Fixed with `transaction_mode: IMMEDIATE` in the test site; seeds 73 and 74: 0 server errors
  of 473 / 480 saves, 0 failed steps in normal sessions. Pooled (`reports/agent-real-summary-dj7374`): **95% caught
  (92-97%), 0.14 false alarms per 100 steps (0.06-0.22)**; dead clicks 77% (65-88%), everything else 98-100%; stuck 5+
  steps 99% of 221. Seed 72 superseded (data deleted, report kept).
* [x] Third real app, slice 1 (2026-12-19, run 72): Django's stock admin (django 5.2 from PyPI, own venv in
  `runs/realapp3`), a shop with 40 customers and 60 orders, one login per session. Goals: open a customer by search,
  filter orders by status, add an order, change an order's status. Faults: dead clicks, popup, save error (500), save
  hangs, bounce back. Seed 72 (`reports/agent-real-summary-dj`): **97% caught (94-100%), 0.08 false alarms per 100 steps
  (0.00-0.19)**, dead clicks 88%, everything else 100%; stuck 5+ steps: 100% of 109.
* [x] Short stuck windows (2026-12-18, run 71): `window_recall.py reports/agent-window-recall` (Datasette seeds
  56-58, TiddlyWiki 69-71). Stuck 5+ steps: **97% caught (Datasette), 98% (TiddlyWiki)**; 3+ steps: 94% / 98%.
  TiddlyWiki: 7 of 9 dead-click misses lasted 1-2 steps (3+ steps: 97% caught), so the short-window explanation holds.
  Datasette: it does not: dead clicks 3+ steps only 69% (5+ steps 82%); the missed ones show on average 0.7 failed
  clicks vs 2.2 in caught ones (agent mostly goes around via the address bar), i.e. little visible sign of being stuck.
* [x] Honest TiddlyWiki summary on clean recordings (2026-12-18, run 70): seeds 69-71 with the fixed recorder,
  `real_summary.py reports/agent-real-summary-tw`: **96% caught (94-98%), 0.54 false alarms per 100 steps (0.40-0.69)**;
  dead clicks 88% (79-94%), popups 96%, bounce 100%, save error 100%, save hangs 97%.
* [x] Why TiddlyWiki seed 67 had 7x the false alarms (2026-12-18, run 69): **recorder artefact, fixed.** The recorder
  passed note drafts ("Draft of ...") to the shared wiki server, so every abandoned edit stayed there and showed as a red
  chip in all later sessions (`drift_frames.py`: chips cover 1.9% of the screen in early sessions, 13.6% late in seed 67,
  9.5% in seed 68). Drafts are now answered inside each session. Fresh seed 69: 0.0% chips, rule-4 distance 10 / 11 / 13
  bits (seed 67: 46 / 63 / 71), 97% caught, 0.50 false alarms per 100 steps. Seeds 66-68 numbers are superseded.
* [x] Rule 4 keeps learning while it runs (2026-12-18, run 68, pre-registered): setting `dest_online` (off). **Rejected**:
  guardrails lost recall (practice site C 98% -> 90%, site2 hard 98% -> 88%, C varied seed 48 83% -> 72%, site2 harsh
  dynamic 87% -> 82%, Datasette 56/57/58 -2/-3/-1 points): clicks that bounce back change the screen without an alarm, so
  the wrong destination gets learned. Fresh TiddlyWiki seed 68: default 100% caught at 0.83 false alarms; dest_online 0.72
  (-13%, needed -50%). `reports/agent-dest-online-*`, `reports/agent-drift-tw68`.

* [x] Rule 4 and an app whose content changes over time (2026-12-18, run 68, measurement): `agentsim/drift_check.py`
  (`reports/agent-drift-tw`, `reports/agent-drift-datasette`). TiddlyWiki seed 67: distance of test-session click screens to
  the nearest learned destination grows 46 -> 63 -> 71 bits over thirds of the recording (threshold 39; share above it
  0.68 -> 1.0 -> 1.0). Rule 4 off: false alarms 5.86 -> 0.69, recall 96% -> 94%. Warm-up spread over the recording: 0.83,
  94%. Seed 66: distance 11 -> 12 -> 23, rule 4 off 0.78 -> 0.47. Datasette 57/58: distance 0 throughout, no drift.

* [x] Fewer false alarms on the second app (2026-12-18, run 67, pre-registered): settings `dest_consistent` and
  `repeat_learned` (both off), `agentsim/fa_fix_score.py`. **Both rejected.** Fresh TiddlyWiki seed 67 (`runs/*_tw67`, 8 of
  120 trap sessions unlabelled): default 96% caught, false alarms 5.86; dest_consistent identical (kept all 6 buttons);
  repeat_learned 5.97 (+0.03 to +0.22; it exempts Escape and wait). Guardrails (Datasette 56-58, five practice sites):
  identical for every variant. Seed 67's false alarms come from rule-4 drift, not from what run 66 diagnosed (see item 5).
  `reports/agent-fa-fix-tw67`, `reports/agent-fa-fix-guard-real`, `reports/agent-fa-fix-guard-sites`.

* [x] A second real app with a different structure (2026-12-18, runs 65-66): TiddlyWiki 5.4.1, single-page app.
  `agentsim/realapp2/make_wiki.py`, `agentsim/realapp2/record_tw.js` (4 goals, 5 faults, honest labels). Run 66 fixed the
  recorder (note body inside an iframe; StoryList replies need an Etag or the save queue stalls; visible-link checks;
  targets not already open; no "goal reached" under the popup). Seed 66 (`runs/*_tw66`): 117 of 120 trap sessions
  labelled; normal sessions 0.95 failed steps on average (49 of 120 with none). Shipped detector: **97% caught (93-99%)**,
  popups 92%, dead clicks 96%, save errors 96%, save hangs 100%, bounce_close 100%; **false alarms 0.78 per 100 steps
  (0.47-1.11)**, precision 49%. `reports/agent-tiddlywiki`.

* [x] Learned check inside one app (2026-12-18, run 64): `agentsim/inapp_world.py`, small world model (as cross_site.py)
  trained on 360 normal real-app sessions (seeds 48-51), thresholds from 30 warm-up sessions per test seed (56-58).
  It does learn the app (next-screen error 0.028 vs 0.061 for "nothing changes"; across websites it was worse than that),
  but as a detector it is far weaker than the shipped rules: all faults 44-88% (shipped 90-97%), dead clicks 15-50% (shipped
  60-80%), false alarms 0.36-1.25 per 100 steps (shipped 0.14-0.39). Since its own false alarms already exceed the +0.15
  bound, an OR with the shipped detector cannot pass; no adoption test run. `reports/agent-inapp-world`.

* [x] Real-app summary on honest labels (2026-12-18, run 63): `agentsim/real_summary.py` on seeds 56-58
  (`reports/agent-real-summary`). Pooled: all 93% (95%: 91-96%), dead clicks 67% (55-78%), popups 93% (87-98%), the
  other four faults 100%; false alarms 0.22 per 100 steps (0.14-0.31) on 270 normal sessions. Of 20 missed dead-click
  sessions, 7 had no failed click in the stuck window; missed windows average 4.8 steps (caught 7.1). Docs updated.

* [x] Address-bar destinations (2026-12-18, run 62): setting `nav_dest` (rule 4 also checks address-bar visits, per URL
  path; default off), `agentsim/nav_dest_score.py`. **Not adopted** (pre-registered rule not met): fresh seed 58 had no room
  to gain (popups 100% already; all faults 93% -> 93%, false alarms 0.14 -> 0.14). Guardrails passed: seed 56 popups 80% ->
  100% (seed seen in run 61's diagnosis), false alarms +0.03; seed 57 no change in recall, false alarms 0.39 -> 0.47;
  old seed 48 +3 sessions, 0 lost; five website test sets identical. Kept as an option, off.
  `reports/agent-nav-dest-guard`, `-sites`, `-sites2`, `-s58`.

* [x] Why popups get missed on the real app (2026-12-18, run 61, diagnosis): `dead_miss.py --fault=blocking_modal`
  (`reports/agent-popup-miss`). Seed 57: 0 of 20 missed; seed 56: 4 of 20. Missed sessions: ~10 steps, 4.2 address-bar
  visits, longest unchanged-screen run 2 (rule 1 needs 3), 0.5 low-effect clicks (rule 2 needs 2). Step traces: the agent
  alternates blocked clicks with address-bar visits and reloads, and each load changes the page behind the popup. Normal
  agents use the address bar too (99 of 1,200 warm-up steps, seed 56), so destinations per address can be learned.

* [x] Re-check run 53's intent result on corrected labels (2026-12-18, run 60): seed 57, normal-noise notes, `--goal-done 1`
  (`runs/*_realpg57`). Dead clicks: no notes 75%, exact 80%, word overlap 80% (+5, 1 session); all faults 95% -> 97% (95%
  interval 0 to 4 points, exact vs none); false alarms 0.39 -> 0.42 exact, 0.39 word overlap. Pre-registered verdict: within
  +5, so **no shown benefit of the intent rule on the real app**; kept (no false-alarm cost). Run 53's +25 is withdrawn
  (old labels). `reports/agent-intent-goaldone-s57`, `reports/agent-dead-miss-goaldone-s57`.

* [x] Fix the dead-button labels on the real app (2026-12-17, run 59): `record_real.js --goal-done 1` ends the stuck label
  when a stuck agent's address-bar visit to its goal URL loads the real goal page (same URL, no error page, no popup); the
  fault is then switched off and a new task starts. Seed 56 (`runs/*_realpg56`, noisy intents): only dead_clicks labels
  changed (mean length 10.6 -> 6.5 steps vs seed 53; 16 of 20 ended by the goal visit; other faults 0). Dead clicks: no
  intents 60%, exact 60%, first 3 words 65%, word overlap 60%; all faults 90%; false alarms 0.14. Missed sessions now have
  5.5-step stuck windows with 0.6 low-effect clicks on average: little evidence before the agent works around the fault.
  `reports/agent-intent-goaldone`, `reports/agent-dead-miss-goaldone`.

* [x] Why dead buttons get missed on the real app (2026-12-17, run 58, diagnosis): `agentsim/dead_miss.py`
  (`reports/agent-dead-miss`). Main cause is in the test data, not the detector: during the labelled stuck window the
  persistent agent reaches the goal URL through the address bar in 30 of 40 dead-click sessions (seeds 53 and 55); on seed 55,
  5 of 8 missed sessions did so within 3 steps of the fault. 7 "caught" sessions were flagged only after that point. Missed
  sessions otherwise show 1 low-effect click (rule 2 needs 2) and a held goal of 3-5 steps (K = 6). Word overlap's merge of
  "open the products page" / "open the orders page" causes 0 rule-I1 alarms on 90 normal sessions per seed.

* [x] Catch paraphrases that share few words (2026-12-17, run 57): candidate "word overlap OR character 3-gram Jaccard >= 0.4"
  (`intent_match="jaccard_tri"`), pre-registered. **Rejected:** fresh seed 55 (`runs/*_realpp55`): dead clicks 60% = word
  overlap 60% (needed +10), false alarms 0.42 = 0.42. Guardrails: seeds 51 and 53 identical, seed 54 false alarms 0.33 -> 0.36.
  Spot checks showed why: real paraphrases ("count orders per city" vs "group orders by city") share few letter groups too.
  Also on seed 55 word overlap itself gained only +5 over no intents (55% -> 60%), against +25 on seed 54.
  `reports/agent-intent-tri-s5{1,3,4,5}`.

* [x] Intents reworded with different words (2026-12-17, run 56, measurement only): `--intent-noise paraphrase` (high noise
  + with p = 0.3 a fixed different-words paraphrase table), seed 54 (`runs/*_realpp54`). Dead clicks: no intents 50%, exact
  50%, first 3 words 55%, word overlap **75%**; all faults 90 / 90 / 91 / 96%; false alarms 0.31 / 0.31 / 0.31 / 0.33. The
  pre-registered trigger (word overlap below default + 10) did not fire: word overlap holds up, with a smaller gain.
  `reports/agent-intent-paraphrase`.

* [x] Intent matching that survives rewording (2026-12-17, run 55): `intent_match="jaccard"` (filler words removed, word
  sets overlap >= 0.5), decision rule written in run 54. Fresh seed 53 (`runs/*_realpn53`): dead clicks exact 75% -> word
  overlap **95%** (rule: >= +10), all faults 92% -> 98%, false alarms 0.31 -> 0.31 (rule: <= +0.15). Seed 51: equal to exact
  (85%, 0.25). Seed 52: 70% -> 80%, 0.47 -> 0.47 (seen before the rule was chosen, so only a guardrail). **Adopted as the
  default.** First-3-words rejected (no gain on seed 53). `reports/agent-intent-overlap-s5{1,2,3}`.

* [x] How noisy can intents get? (2026-12-17, run 54): `record_real.js --intent-noise high` (60% reworded steps, stuck agent
  rewords its goal on half the retries, goal switch 0.3), seed 52 (`runs/*_realpn52`). Dead clicks: none 65%, exact I1 70%,
  first-3-words I1 75%; all faults 92 / 93 / 94%; false alarms 0.47 for all. On the clean seed 51 first-3-words equals exact
  (85%). So the intent gain depends on matching rewordings; exact matching is brittle. `reports/agent-intent-noisy`.

* [x] Optional intent input, rule I1 (2026-12-17, run 53): **ADOPTED as an optional input.** New recording with intents
  (seed 51, `runs/*_realpi51`): all faults 92% -> 98% (95%: +2 to +9 points), dead clicks 60% -> 85% (5 sessions gained,
  0 lost), false alarms 0.25 -> 0.25; with intents removed identical to the old detector. K = 8 from warm-up.
  `agentsim/intent_score.py`, `reports/agent-intent`. On by default; inactive without intents.

* [x] What screens can't tell us (2026-12-17, run 52): design note `docs/INTENT_SIGNAL.md` (optional per-step "intent" text,
  simplest rules, risks, a fair test that does not leak labels). Recorder support `record_real.js --intent 1` (intent from the
  agent's own plan, fixed noise: 30% reworded steps, stuck agent switches goal with p = 0.15/step; separate random stream).

* [x] Popup loss on the real app, artifact or real? (2026-12-17, run 51): `--human-typing 1` (typing clicks the field
  first, so the popup blocks it); popup sessions of seeds 48-50 re-recorded (`runs/*_realp4{8,9}h`, `*_realp50h`) and swapped
  in with `agentsim/realapp/combine.py`. Default detector popup catches 90/100/85% (was 80/100/85%), run-44 version 100% on
  all three. The typing artifact explains only a little; the loss is mostly real (reloads and typed addresses under the popup).
* [x] Results summary brought up to date (2026-12-17, run 51): `docs/AGENT_STUCK_RESULTS.md` runs 41-50, `docs/STUCK_DETECTOR.md`
  real-app numbers and the dead-button weak spot. Three numbers corrected against the reports while writing.

* [x] Dead buttons, rule 2 over the last N clicks (2026-12-17, run 50): **NEGATIVE.** N = 3 on the real app (off elsewhere).
  New persistent recording (seed 50): dead clicks 80% -> 80%, false alarms +0.00; no change on 4 old sets either. Why: in the
  missed sessions the agent makes only 1-2 dead clicks and gets around by typing addresses. Left as `clicks_only` (off).
  `agentsim/clicks_window.py`, `reports/agent-clicks-window`.

* [x] "Going in circles" rule 5 (2026-12-17, run 49): **NEGATIVE.** No new screen in the last W steps (W from warm-up:
  16 on the real app). New persistent recording (seed 49): recall +0 points, false alarms +0.11 (0.03 to 0.22); also +0.11 on
  `cwz48`. Why: normal sessions also go 4-13 steps without a new screen, and stuck agents reach new screens by typing
  addresses. Left in `stuck_detector.py` as `circles` (off). `agentsim/circles.py`, `reports/agent-circles`.

* [x] Less predictable agent on the real app (2026-12-17, run 48): `--style persistent` in `record_real.js` (stuck: other
  routes to the goal, 10% repeats; normal sessions take the same detours), `runs/*_realp48`. Default detector 99% -> 92% of
  stuck periods, false alarms 0.08 -> 0.22 per 100 steps; dead clicks 75%, popup 80% (run-44 version: 97%, 0.69).

* [x] Real web app with real faults (2026-12-16, run 47): Datasette 0.65.7 served locally (`agentsim/realapp`), faults via
  request interception / injected scripts, `record_real.js`, `real_score.py`, `runs/*_real47`. Default detector: 99% of stuck
  periods (95-100% per fault), 0.08 false alarms per 100 steps; with the scripted agent (see open item 5).

* [x] Sharper rule 1 on busy pages (2026-12-16, run 46): `fine_change.py` on harsh/mild dynamic site2 and two look-alike
  recordings: hard-case recall change -1.7 / 0 / 0 / 0 points (limit was -3), false alarms down or equal on all (harsh
  dynamic 0.64 -> 0.11). Kept as default. `lost_catches.py`: the few traps it loses are stuck periods where the agent
  scrolls or types under a popup, which the sharper copy counts as change. A clicks-only version (`fine_clicks_only`)
  wins 2 of 4 back on `cwz48` but gives up most of the false-alarm gain on busy pages (0.47 vs 0.11): not adopted.

* [x] Screen-unchanged false alarms on small in-place changes (2026-12-16, run 45): `fine_cells` rule-1 check, on by
  default. New site3 recording (seed 51): false alarms 4.56 -> 0.42 per 100 steps, hard cases 98% -> 98%; 4 older
  recordings: hard cases unchanged, false alarms down on all. `agentsim/fine_change.py`, `reports/agent-fine-change`.

* [x] Third practice website (2026-12-16, run 44): `agentsim/site3` "Field Office" (paged + filtered orders table, cart with
  quantity buttons and a checkout with fixable ZIP errors, list reordering), reader agent support in `record.js`,
  `check_site3.py`, recording `runs/*_s3r50`. Detector catches 98% of traps (100% of hard cases) but with 5.8 false alarms
  per 100 steps; cause found (`site3_fa.py`). See open item 5.

* [x] Command-line tool and guide (2026-12-16, run 43): `agentsim/stuck_cli.py`, `docs/STUCK_DETECTOR.md`,
  `tests/test_stuck_cli.py`, `agentsim/check_cli.py`, `reports/agent-stuck-cli`. Same alarms as `StuckDetector` on 1,600
  steps of `cwz48`; ~1 s for 20 warm-up sessions + 1,600 steps.

* [x] Warm-up with stuck sessions mixed in (2026-12-16, run 42): `agentsim/warmup_dirty.py`, `reports/agent-warmup-dirty`.
  20 warm-up sessions with 0/2/4/6 stuck ones: hard-case catch rate falls gently (90-100% -> 80-91% at 6 of 20), false
  alarms unchanged. The pre-written clean-up (drop sessions that raise >= 2 alarms) removes few stuck sessions and adds
  0-3 points; not adopted.

* [x] How much warm-up is needed (2026-12-16, run 41): `agentsim/warmup_size.py`, `agentsim/warmup_spread.py`,
  `reports/agent-warmup-size`. 0 sessions: 25-67% of hard cases; 5: 73-82% with unstable false alarms (up to 2 per 100
  steps); 10: 87-96%; 20: 87-98% and stable across which sessions are used. Recommend 20 normal sessions per site.

* [x] Destination rule on by default (2026-12-16, run 40): new recording `runs/agent_*_cwz48` (site C, varied agent,
  seed 48), `agentsim/default_dest.py`, `reports/agent-default-dest`. On vs off: 87% vs 67% hard cases (+10 to +30), false
  alarms 0.42 vs 0.39. Met the pre-set rule; `StuckDetector()` now defaults to `destination=True`.

* [x] Cut the destination rule's false alarms (2026-12-16, run 39): `agentsim/dest_fa.py` (5 pre-written variants),
  `agentsim/dest_fa_confirm.py` (check on 7 unused recordings), `reports/agent-dest-fa`, `reports/agent-dest-fa-confirm`,
  `reports/agent-dest-online-v2`. "2 misses on the same button" (V2) cuts the rule's false alarms to 0.00-0.14 per 100
  steps alone; with the three rules pooled on unused recordings 1.37 -> 1.04 false alarms at 96% -> 96% hard recall. Now the
  packaged detector's default for `destination=True` (`dest_same_button`).

* [x] Learned destination model, slice 2 (2026-12-16, run 38, NEGATIVE; parked until item 1 is unblocked):
  `agentsim/dest_learned2.py`, `reports/agent-dest-learned2`. On held-out normal sessions the best of 3 pre-written settings
  picks the right next screen 26% of the time vs 22% for "nothing changes" (chance 1.6%); on the harsh test site it catches
  8% of hard cases. A from-scratch encoder trained on 160 sessions does not learn useful screen features; needs item 1.

* [~] Tiny learned destination model, first slice (2026-12-11, run 37, NEGATIVE): `agentsim/dest_learned.py`,
  `runs/agent_*_s2hd2train` (200 extra normal sessions, seed 47), `reports/agent-dest-learned`. 18% of hard cases alone vs
  62% for the plain rule; adding it to the three rules only adds false alarms.

* [x] Shift-tolerant destination rule (2026-12-11, run 36, NEGATIVE): `agentsim/dest_shift.py`, `reports/agent-dest-shift`.
  No gain on hard cases anywhere (harsh site 55% alone vs plain 62%); more false alarms on static sites (+0.3 to +0.9 per
  100 steps on B zoom r40, C). Hand-made destination rules stop here.

* [x] Destination rule on stable bits only (2026-12-10, run 35, NEGATIVE): `agentsim/dest_stable.py`,
  `reports/agent-dest-stable`. Worse than the plain rule on 7 of 8 recordings (e.g. harsh site alone 57% vs 62%, E 40% vs 100%);
  likely because the parts that stay the same are the header and menus, which a wrong page shares with the right one.
  Do not retry this variant.

* [x] Harsher changing content (2026-12-10): site2 `?dynamic=2` (random coloured hero 60-200 px, 0-8 activity lines,
  ad box of random size/side over the page), `runs/agent_*_s2hd2rzf`, `reports/agent-dest-rule-dynamic2`,
  `reports/agent-dest-online-dynamic2`, `reports/agent-site2-dynamic2`. Destination rule alone 62% hard (bounce_back 15%),
  T 42 bits; three rules 72% / 0.64 FA; both 78% / 0.81.

* [x] Destination rule in the packaged detector (2026-12-10): `StuckDetector(destination=True)`, unit test,
  `agentsim/check_dest_online.py`, `reports/agent-dest-online`. Matches `dest_rule.py` on 7 recordings (same destinations and T,
  0 online alarms not flagged offline).

* [x] Destination rule with changing content (2026-12-10): site2 `?dynamic=1`, `record.js --dynamic 1`, `runs/agent_*_s2hdrzf`,
  `reports/agent-dest-rule-dynamic`, `reports/agent-site2-dynamic`. Threshold 3 -> 20 bits; destination rule alone 98% -> 88% of
  hard cases (bounce_back 95% -> 75%) at 0.03 false alarms; three rules + destination 90% / 0.22 vs three rules 67% / 0.19.

* [x] Destination rule (2026-12-10): `agentsim/dest_rule.py`, `reports/agent-dest-rule`. Alone: 97-100% of hard cases
  (bounce_back 95-100%) at 0.19-0.83 false alarms on 6 recordings; added to the three rules: +8 to +39 points (CI), +0.1 to
  +1.1 false alarms. Relies on pages looking the same every visit (threshold 1-3 bits); to be stress-tested.

* [x] Harder tasks on site2 (2026-12-10): `site2 ?hard=1` / `record.js --hard 1`, `runs/agent_*_s2hrzf`,
  `reports/agent-site2-hard`, `reports/agent-site2-hard-combo3`, `reports/agent-why-easy-hard`. Packaged detector 97% -> 72% of
  hard cases, false alarms 0.00 -> 0.25; bounce_back 95% -> 30%. Confirms run 29's explanation.

* [x] Why site2 is easy (2026-12-10): `agentsim/why_easy.py`, `reports/agent-why-easy`. No screen shortcut (stuck screens
  unchanged 35% vs 34% on B); the difference is the repetition rule (bounce_back 95% vs 50% on B) and per-button on spinner/toast
  (95% vs 70-75%): single-button pages make stuck behaviour repetitive.

* [x] Second site structure (2026-12-10): `agentsim/site2/` (search + open document + save; settings with select + save;
  dashboard with tabs + export), `record.js --site site2`, `runs/agent_*_s2rzf`, `reports/agent-site2`,
  `reports/agent-site2-combo3`. Packaged detector: 97% of hard cases, 0.00 false alarms (suspiciously easy, see open item).

* [x] Automatic effect mode in the packaged detector (2026-12-10): `stuck_detector.py` (`StuckDetector(mode=None)` picks
  all/masked/new in `warm_up`), 2 new tests, `check_stuck_detector.py` on 5 recordings: identical to `pick_mode.py`'s
  choice everywhere; brzf 0.50 -> 0.06 false alarms and 70% -> 75% hard cases; brz40f 0.50 -> 0.03.

* [x] Per-site effect mode from normal sessions only (2026-12-10): `agentsim/pick_mode.py`, `reports/agent-pick-mode`. Chosen
  mode = lowest-false-alarm mode on all 4 test sets, no recall lost; B zoom 0.50 -> 0.03. Summary doc updated with runs 20-26.

* [x] Ignore always-moving areas (2026-12-10): `agentsim/moving_areas.py`, `reports/agent-moving-areas`. No mode wins everywhere:
  "masked" cuts B's false alarms 0.50 -> 0.03 at equal recall but raises C's to 2.83; "new" raises false alarms on all sites.

* [x] Why false alarms differ by site (2026-12-10): `agentsim/sites_fa.py`, `reports/agent-sites-fa`. Almost all false alarms
  come from the per-button rule; their rate follows how often a normal click looks weak (C 0.2%, B 7.0%, E 8.4%). Site C's
  animated banner makes every click look effective; site E has buttons with small typical effects (`#next1` 11% of the screen).

* [x] Packaged detector (2026-12-09): `agentsim/stuck_detector.py` (online, step by step), `tests/test_stuck_detector.py`,
  `agentsim/check_stuck_detector.py`, `reports/agent-stuck-detector`. Same recall and false alarms as the offline three-rule
  detector on brzf and brf; alarms one step later (median); ~0.5 ms per step on CPU.

* [x] Reader tests on sites C and E (2026-12-09): `runs/agent_*_crzf`, `erzf`; `reports/agent-sites-ce-combo3`,
  `reports/agent-sites-ce-bounce`. Three rules: 77-78% of hard cases, +3 to +7 over two rules, no extra false alarms. Bounce
  rule: +4 to +7 points, bounce_back only 50-55%, and on site C false alarms go from 0.06 to 1.67.

* [x] Standard reader test set with correct labels (2026-12-09): `runs/agent_*_brf` (512x512), `brz40f` (zoom, retry 0.4), `brzf`
  (zoom, retry 0.25); `reports/agent-standard-combo3`, `reports/agent-standard-bounce`. Three rules: 70-83% of hard cases at
  0.50-0.81 false alarms (+5 to +15 over per-button + screen-hash, no extra false alarms). Bounce rule adds +12 to +13 points
  at 1.8-3.5x the false alarms.

* [x] Bounce-back rule (2026-12-09): `agentsim/bounce_rule.py`, `reports/agent-bounce-rule/`. "Screen returns to one from 2-4
  steps ago after a click, twice in 10 steps", chosen on scripted site A. Added to the three rules on the reader set: bounce_back
  40% -> 70%, hard cases 70% -> 82%, false alarms 0.50 -> 0.92. On the scripted 512x512 set false alarms nearly double for +3
  points. A trade-off, not free.

* [x] Reader with fixed labels + all three rules combined (2026-12-09): `runs/agent_*_brzf`, `agentsim/combo3.py`,
  `reports/agent-combo3`, `reports/agent-reader-fixed`. Three-rule OR: +5 to +13 points of hard cases over per-button +
  screen-hash at ~no extra false alarms on every reader recording; brzf: 70% at 0.50. bounce_back 0-30% with correct labels.

* [x] Agent habits (2026-12-09): `record.js --retry`, `reports/agent-reader-retry/`. As the reader retries less (40% → 25% → 10%),
  action repetition drops (82% → 61% → 55% of hard cases); per-button + screen-hash stays at 69–78%. Unlabelled reader
  sessions are all wizard bounce_back (page reload counted as progress); fixed behind `--label-reload 1`.

* [x] Less scripted agent (2026-12-09): `record.js --style reader`, `agentsim/reader_test.py`, `reports/agent-reader/`.
  Reader agent: per-button + screen-hash 82% of hard cases at 0.56 false alarms (512x512); action repetition 80% at 0.00.

* [x] Why zoom breaks screen-hash (2026-12-09): `agentsim/zoom_why.py`, `reports/agent-zoom-why/`. At 125% zoom stuck steps count
  as 'unchanged' 37% of the time vs 55% at 512x512; scroll steps 33% vs 68%. Pages fit the 512x512 window, so scrolling while
  stuck did nothing there; zoomed pages are taller, so it moves the screen. The 512x512 test flattered screen-hash.

* [x] Robustness to window size and zoom (2026-12-09): `agentsim/robustness.py`, `reports/agent-robustness/`, new recordings
  `runs/agent_*_bw` (800x600) and `runs/agent_*_bz` (125% zoom). Rules change a lot: 800x600 doubles false alarms; 125% zoom halves
  screen-hash's catches; per-button + screen-hash holds up better (77% of hard cases at zoom).

* [x] Action-aware rules (2026-12-09): `agentsim/action_aware.py`, `reports/agent-action-aware/`. Ignoring Escape/Close/wait/
  scroll/select/typing steps, or per-page button statistics, does not cut false alarms for free: the setting chosen on site A
  gave 70% vs 73% of hard cases at 1.22 vs 0.86 false alarms on B; all variants sit on the same trade-off line.

* [x] What causes the false alarms (2026-12-09): `agentsim/false_alarms.py`, `reports/agent-false-alarms/`. Screen-hash: 31
  false alarms in 90 normal sessions, about half after Escape/Close with nothing open, the rest mostly waiting/scrolling/typing
  without a visible change. Per-button extras: 33, mostly `#back`/`#pay` clicks with a smaller change than usual.

* [x] Fewer false alarms (2026-12-09): `agentsim/fewer_alarms.py`. Setting chosen on site A gives +4 points at 1.17 vs 0.86 false
  alarms on B; at equal false alarms no setting gains more than 4 points. The per-button gain is a trade-off, not free.

* [x] Results summary updated with runs 8–11 (2026-12-08).

* [x] Held-out trap types (2026-12-08): wrong_page, form_clears, progress_forever on site B. Per-button + screen-hash 78% vs
  64% (gain +7 to +20 points, 95%); same false-alarm cost.

* [x] Bigger test set on site B (2026-12-08): 30 per trap. Per-button + screen-hash 86% vs 73% of hard cases (gain +6 to +19
  points, 95%), false alarms 1.61 vs 0.86 per 100 steps.

* [x] Results summary `docs/AGENT_STUCK_RESULTS.md` (2026-12-08). Refresh it every ~10 runs or after any big result.

* [x] Screen-hash that ignores always-moving areas (2026-12-08): `agentsim/masked_hash.py`. No reliable improvement
  (more false alarms or fewer catches on the unseen site; very sensitive to settings).

* [x] Held-out website (2026-12-08): site B, `cross_site.py`. Nothing learned carries over; screen-hash 67% on hard
  cases is best; tiny world model 7–10% after warm-up.
* [x] Harmless look-alikes in normal sessions (2026-12-08): `--look 1`, v3 data. World model collapses to 17% on
  hard cases; novelty still 90% (likely "the page did not move on after a main click").

* [x] Never-seen-before screen baseline (2026-12-08): `agentsim/novelty.py`. Beats the world model on
  the current site (87% vs 73% hard cases): the site is too easy.

* [x] Less repetitive stuck agent (2026-12-08): `--style varied`, v2 data in `runs/agent_*_v2`. Simple
  checks drop to 50% on hard cases; world model 73%.

* [x] Steps 1–4 of the plan (2026-12-07): practice site, 210 recorded sessions, baselines, tiny
  world model. See `RESEARCH_LOG.md`.

## Housekeeping

* `runs/` is 3.2 GB after run 121 (deleted `agent_*_tw104`, `agent_*_realpg101`); 3.2 GB after run 111 (deleted `agent_*_tw98`; TiddlyWiki 104 recorded); 3.3 GB after run 110 (deleted `agent_*_wt94`, Django 103 recorded); 3.4 GB after run 108 (deleted `agent_*_realpg99`; Datasette 100/101 recorded); was 3.3 GB after recording TiddlyWiki 98 (limit ~3 GB; run 106 deleted `agent_*_dj97` after its slice; run 105 deleted the `runs/feat` cache). Delete a set before the next recording. Run 104 deleted `agent_*_tw87`, `dj80`, `dj81`, `realpg86` (one-off patient /
  lingering-start sets of runs 82-86; commands in the log) and `agent_*_s2hd2train` if present; earlier runs deleted
  `agent_*_br`, `brz`, `brf`, `brzf`, `dj72`, `brz10/25/40f`, `realpi51`, `realp48/49/50`, `tw67`, `tw68`. Before the
  next big recording delete a dataset no open item uses (run 105 deleted `agent_*_wt91`, normal-first Wagtail order; re-record with `bash agentsim/realapp4/record_seeds.sh 91`).

## Ideas when the backlog is empty


* Stronger encoder features that run on CPU (e.g. a small pretrained image model, if installable
  from PyPI without sign-up), compared on the same split.
* Detection speed: how many steps after getting stuck does each detector fire?
* Combine world model + simple baselines and check whether the mix beats each alone.
* Real-agent style sessions: an agent that reads the page text and picks actions by simple rules.
* Robustness: different window sizes, dark mode, zoom levels.
