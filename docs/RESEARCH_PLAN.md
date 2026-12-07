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
5. **Improve or stop:** if the world model does not beat both baselines on the hard cases
   (busy_but_stuck, silent_fail_toast, bounce_back) by ≥ 15 points of recall at a
   comparable false-alarm rate, try at most 3 targeted improvements, logging each. If it
   still does not, write a clear "does not beat simple heuristics yet" conclusion.
6. **Summary:** write `docs/AGENT_STUCK_RESULTS.md` in plain, non-technical English:
   what was tested, the table, what works, what doesn't, recommended next decision.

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
```

Large generated data (`*.npz`, `*.mp4`, `runs/`) is git-ignored: regenerate it with the
scripts instead of committing it. Commit small result files (tables, json, a few PNGs).
