# Autonomous research plan: stuck detector for computer-use AI agents

This file is the standing brief for unattended research runs. Every run reads it,
then reads `docs/RESEARCH_LOG.md`, does the **next** unfinished step, and appends
an honest log entry. The owner checks results on GitHub; nobody is watching live.

## Goal

Find out whether our JEPA world model detects **stuck computer-use agents** better
than simple heuristics, especially on the hard cases simple heuristics miss.

* Simple baselines to beat:
  1. **Screen-hash stagnation:** screenshot unchanged for N consecutive actions.
  2. **Action repetition:** same action (type + target) repeated ≥ 3 times, or A↔B oscillation.
* Hard cases where the world model should win (the reason this could be a product):
  * **Busy-but-stuck:** screen keeps changing (spinner, ad carousel, clock, animation) but
    nothing the agent does has any effect.
  * **Wrong effect:** the action does something, but not what it should
    (Submit shows a small error toast instead of the next page).
  * **Silent bounce:** page navigates away and back, so hashes and repetition look normal.

## Hard rules (never break these)

* Work only on the branch `claude/agent-research` of `dileepnmdev/jepa-worldzero`. Never push
  to or merge into `main`. Never force-push.
* Do not spend money, sign up for anything, contact anyone, open pull requests, publish,
  or change repository settings or visibility.
* Do not fabricate or round up results. Report failures plainly. Every number in the log
  must come from a script in the repository that the next run can re-run.
* Keep each run small enough to finish and push within about 90 minutes. Commit and push
  at the end of every run, even if the step is unfinished (say so in the log).
* CPU only. Chromium + Playwright are preinstalled (Node `require('playwright')` works;
  do not run `playwright install`).

## Steps (do the first one not marked done in the log)

1. **Practice website** (`agentsim/site/`): a small local web app (served by a tiny
   Python or Node server) with tasks such as "fill and submit a form", "find an item and
   add to cart", "navigate a multi-step wizard". Include *trap toggles* via URL params:
   `dead_button`, `blocking_modal`, `infinite_spinner`, `silent_fail_toast`,
   `bounce_back`, `busy_but_stuck` (animated banner + dead controls). Normal mode must
   look lively (some animation) so screen-hash is not trivially perfect.
2. **Scripted agent + recorder** (`agentsim/record.js` or `.py`): a scripted "agent" that
   attempts each task with small random variation (and occasional harmless detours),
   capturing a screenshot after every action plus a JSON log of actions
   (type, target, x, y, text). Output format must match our episode schema:
   frames (resize to 64×64 for the tiny encoder; keep 256×256 copies too), actions as
   integer tokens, labels as half-open frame intervals of stuck periods, saved as `.npz`.
   Record ≥ 150 clean episodes and ≥ 60 episodes with traps (balanced across trap types).
3. **Baselines** (`agentsim/baselines.py`): implement the two simple detectors above and
   score them with the existing `jepa_worldzero.eval.metrics` (recall per trap type,
   precision, false alarms per minute on clean episodes).
4. **World model on agent sessions:** train the existing tiny JEPA pipeline on clean agent
   episodes (map agent actions to a small token vocabulary; extend `N_ACTION_TOKENS` if
   needed without breaking the game pipeline or tests), calibrate on clean data, score
   traps. Compare against baselines in one table. Run `pytest` before pushing.
5. **Continuous research loop (never finishes):** steps 1–4 are done. From now on every run
   takes the top unfinished item in `docs/BACKLOG.md`, does it (or the next ~90-minute slice of
   it), and then updates the backlog:
   * mark the item done (with the log date) or note how far it got;
   * add follow-up items the results suggest, each with a one-line reason;
   * re-order so the item most likely to show whether the world model beats simple
     heuristics on the hard cases is at the top.
   Keep the backlog at 5–15 open items. If it ever runs low, add items from
   "Ideas when the backlog is empty" at the bottom of it.
6. **Plain-English status:** at the end of every run, rewrite `docs/STATUS.md` (at most ~25
   lines, no jargon): current best result vs the simple baselines, what changed this run, what
   is next, and any problem the owner should know about. Every ~10 runs, also refresh
   `docs/AGENT_STUCK_RESULTS.md` (the longer write-up: what was tested, the table, what works,
   what doesn't, recommended decision).

## Keeping the loop healthy

* **Waiting mode (run 140):** while BACKLOG item 0 (V-JEPA 2) is blocked on its download host and no other item has
  a pre-registered next step, a run does only this: one `curl` of the model file URL (no other hosts tried), pytest,
  a one-line log entry, STATUS "This run" line, commit and push. No new experiments are invented to fill the time.
  As soon as the download works, the run follows item 0's plan (download, encode Wagtail 92 and TiddlyWiki 108 in
  `timeout 80m` slices, then the pre-registered `feat_world.py --feat=vjepa2` test). The owner can also add work to
  the backlog at any time, which ends waiting mode.

* **Never repeat a failure:** if the last two log entries failed on the same item for the same
  reason, move that item down the backlog with the reason, and do a different one.
* **Fair comparisons only:** a new world-model result counts only against baselines scored on
  the same data and split, with thresholds set on clean data (never tuned on test). Say so if not.
* **Missing data:** `runs/` is not in git and can disappear when the cloud machine is replaced.
  If it is missing, regenerate it with the commands in the log (step 2) before anything else.
* **Disk:** delete scratch outputs you no longer need; keep `runs/` under ~3 GB.
* **Tests:** run `pytest` before every push; never push code that breaks it. Gate the commit on pytest's own exit code
  (`python -m pytest -q > log; [ $? -eq 0 ] && git commit ...`), not on a pipe such as `| tail` (run 114 pushed red tests that way).
* **Nothing left running:** a process started in one run is stopped soon after that run ends (run 90's recording
  died after 6 minutes). Finish every recording and scoring job inside the run that starts it; never hand one to the
  next run.
* **Size:** if `docs/RESEARCH_LOG.md` passes ~1,500 lines, move older entries to
  `docs/log_archive/` and leave a one-paragraph summary at the top.

## Each run: worker, then reviewer

1. **Worker:** set up (see below), do the next step, run tests.
2. **Reviewer (same run, fresh eyes):** re-run the scripts that produced any new numbers,
   confirm the log entry matches the actual output, check that the hard rules held, and
   mark anything doubtful as `UNVERIFIED` in the log. Then commit and push.

## Setup for a fresh run

```bash
git clone --branch claude/agent-research https://github.com/dileepnmdev/jepa-worldzero
cd jepa-worldzero
python3 -m venv .venv && .venv/bin/pip install -q torch numpy pyyaml pytest matplotlib && .venv/bin/pip install -q -e .
.venv/bin/python -m pytest -q
# real-app test (run 47): Datasette from PyPI, served locally
.venv/bin/pip install -q datasette==0.65.7 && .venv/bin/python agentsim/realapp/make_db.py runs/realapp/data.db
# second real app (run 65+), only when a backlog item needs it:
mkdir -p runs/realapp2 && (cd runs/realapp2 && npm init -y >/dev/null && npm install tiddlywiki@5.4.1 && npx tiddlywiki wiki --init server) && .venv/bin/python agentsim/realapp2/make_wiki.py runs/realapp2/wiki
# third real app (run 72+), Django admin in its own venv; rebuild the site before every recording, then restart the server:
python3 -m venv runs/realapp3/venv && runs/realapp3/venv/bin/pip install -q "django==5.2.*" && runs/realapp3/venv/bin/python agentsim/realapp3/make_site.py runs/realapp3/site
# serve: runs/realapp3/venv/bin/python runs/realapp3/site/manage.py runserver 127.0.0.1:8970 --noreload
# fourth real app (run 89+), Wagtail CMS admin; agentsim/realapp4/record_seeds.sh rebuilds the site and serves it on 8980:
python3 -m venv runs/realapp4/venv && runs/realapp4/venv/bin/pip install -q "wagtail==7.*"
# pretrained image encoders (run 96+), timm ImageNet weights from GitHub releases (Apache-2.0; not committed):
.venv/bin/pip install -q "timm==1.0.*" && mkdir -p runs/pretrained && (cd runs/pretrained && curl -sSLO https://github.com/rwightman/pytorch-image-models/releases/download/v0.1-weights/mobilenetv3_large_100_ra-f55367f5.pth && curl -sSLO https://github.com/rwightman/pytorch-image-models/releases/download/v0.1-rsb-weights/resnet50_a1_0-14fe96d1.pth)
```

Large generated data (`*.npz`, `*.mp4`, `runs/`) is git-ignored: regenerate it with the
scripts instead of committing it. Commit small result files (tables, json, a few PNGs).
