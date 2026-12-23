# Stuck detector for computer-use agents: one-page guide

Spots the moments when an AI agent that uses a website on its own is stuck: a button that does nothing, a popup in the way,
a page that loads forever, a small error message instead of the next page, a page that sends it back, or a page that keeps
moving while nothing works. It only needs the agent's screenshots and the actions it took. No training, no GPU, no internet.

## Try it

```
python agentsim/stuck_cli.py --warmup NORMAL_SESSIONS_DIR --session SESSION_DIR [--session ...]
```

Prints one line per step: `{"session": "...", "step": 12, "alarm": true, "reasons": ["clicks did nothing (last: #pay)"]}`.
`--no-destination` turns off rule 4 below. From Python: `agentsim/stuck_detector.py`, `StuckDetector()`, with `warm_up`,
`reset` and `update(screenshot, action)`.

## Input format

A session is a folder:
* screenshots, any size (256x256 or larger is best: rule 1 looks for small changes on a 256x256 copy), named so that sorting gives the order (`000.png`, `001.png`, ...);
* `actions.json`: a list with one entry per screenshot, the action that led to it. The first is `{"kind": "start"}`. Each is
  `{"kind": "click"|"type"|"select"|"scroll"|"key"|"navigate"|"wait", "sel": "<button or field id>", "val": <text, amount or url>}`.
  `sel` should name the same button the same way every time (a CSS selector, an accessibility label, ...).
  **No button names, only click positions?** (most computer-use agents report x, y): set `sel` to the 64x64-pixel cell of
  the click on a 512x512 screen, e.g. `"cell3,5"` for x 200-255, y 320-383. Tested in runs 101-103 on Wagtail and
  Django, Datasette (run 104), TiddlyWiki (run 106): as good as button names (Wagtail 97.5% caught either way; Django 95.8%; Datasette 95.8%; TiddlyWiki 95.7% vs 96.6%), as long as every click has
  a position. Clicks with no position lose catches (Wagtail 94.2%, Django 94.1%). `agentsim/cell_keys.py` shows the
  conversion. At 768x512 (Django, run 105) 64-px cells and cells of 1/8 of each side both matched button names (98.3%).
  Optional: `"intent": "<what the agent says it is trying to do>"` on each action (most AI agents write such a note before
  acting). If the normal sessions carry intents too, the detector also flags the same goal held for many steps (run 53).

`NORMAL_SESSIONS_DIR` holds session folders of the agent using the same website normally.

## What it checks (all four; an alarm when any fires)

1. The screen hasn't changed for 3 steps (ignoring spots that change all the time in normal use, like a clock; since
   run 45 small changes such as a counter going up count as a change).
   It waits 5 steps when the unchanged steps are actions that, in the normal sessions, usually change nothing (run 114).
   A reload or address-bar visit that lands back on the same screen counts as unchanged (run 118).
2. A click changed much less of the screen than that button usually does (2 of the last 5 actions). A button never
   clicked in the normal sessions is compared with a typical button (the median of the known ones; since run 112).
3. The same action repeated 3 times in 4 steps, or going back and forth between two.
4. The same button twice didn't lead to any screen it usually leads to (in the last 6 actions).

Rules 2 and 4 learn from the normal sessions what each button usually does.

Optional fifth check (only with intents): the agent states the same goal for K steps in a row (K learned from the normal
sessions). It catches agents that look busy but aren't getting anywhere, e.g. working around a dead button.

## How well it works (practice websites; details in `docs/AGENT_STUCK_RESULTS.md`)

* **Hard stuck cases caught:** 85–100% on calm websites, at 0.1–1.2 false alarms per 100 agent steps.
* **New website, new agent style, never seen before (run 40):** 87% caught, 0.42 false alarms.
* **Pages that change in place** (tables with pages, carts, lists you reorder; run 45): 97% caught (98% of hard cases) at
  0.42 false alarms per 100 steps on a new recording; before the run-45 change it was 4.56.
* **A real open-source web app** (Datasette, faults injected, less predictable test agent, honest labels; run 63,
  three fresh test sets pooled, `reports/agent-real-summary`): **93% of stuck sessions caught** (95% interval 91-96%) at
  **0.22 false alarms per 100 steps** (0.14-0.31). Server errors, hanging requests, slow failures and "sent back" pages:
  100%. Blocking popups: 93% (87-98%). Dead buttons: 67% (55-78%). Earlier real-app numbers (runs 47-57) used labels that
  kept counting a session as stuck after the agent had worked around a dead button; they are superseded.
* **A second real app, a very different one** (TiddlyWiki, notes app where the page never reloads; run 66): 97% of
  stuck sessions caught (93-99%), but more false alarms: 0.78 per 100 steps (0.47-1.11); on a second recording 96%
  caught but 5.86 false alarms per 100 steps (run 67); a third recording: 100% caught, 0.83 (run 68). Run 69 found these
  recordings were affected by a recorder bug (abandoned drafts piled up on the shared test server and changed every later
  screen). With the bug fixed, three recordings pooled (run 70): 96% caught (94-98%), 0.54 false alarms per 100 steps
  (0.40-0.69), dead clicks 88%.
  If a real app's look changes a lot over time, re-run the warm-up.
* **A third real app, Django admin** (forms and saves; runs 72-74): 95% caught (93-97%), 0.12 false alarms per 100
  steps (0.06-0.19). Same detector, own warm-up. Table of all three apps: `docs/AGENT_STUCK_RESULTS.md`.
* **Theme changes (dark mode) are handled since run 77** (setting `look_session`, on): if the first 3 screens of a session
  all look unlike the warm-up, rule 4 sits out that session (light warm-up, dark use: 0.06 false alarms per 100 steps
  instead of 6.92). Since run 79 it also compares the layout of those first screens, which handles browser zoom
  (125%: 0.06 instead of 0.33). A wider window than in warm-up was fine (run 80); a narrower one raised false alarms slightly (0.25 vs 0.08).
  For other big changes (redesign) still re-run the warm-up. Warm up on
  sessions that start where real sessions will start: a session starting on an unfamiliar page has rule 4 switched off.
* **Deliberate pauses look like hangs** (run 82): an agent that waits or scrolls 3 times in a row on a page that does
  not change gets flagged ("screen unchanged", "same action repeated"): 1.3-2.1 false alarms per 100 steps in a test
  where every session started with such a pause. A setting that gives pure waiting 5 steps instead of 3
  (`pause_grace`, off) cuts those to 0.81 but, with an agent that mostly waits when stuck, catches fewer real problems
  (92% -> 89%; run 84), so it stays off. Since run 85 a pause at the very start of a session (before the agent's
  first real action) gets 5 steps (`start_grace`, on): 2.06 -> 0.81 on that test, nothing else changed. Pauses later
  in a session can still raise false alarms.
* **Apps whose lists keep changing** (runs 89-91, Wagtail): when pages are added all the time, the screens after a
  click drift away from what warm-up learned, and "clicks did not lead anywhere expected" fires: 1.53 false alarms per
  100 steps on a fair Wagtail test. Learning new destinations while running removes them but then misses pages that
  bounce back (tested twice, runs 68 and 91). Since run 93 the warm-up checks itself (`dest_selfcheck`, on): it learns
  from the first half of the warm-up sessions and tests on the second half; if more than 10% of clicks land somewhere
  unknown, rule 4 is switched off (`det.destination` becomes False; `det.selfcheck_share` says why). Wagtail: 0.03-0.06
  false alarms instead of 1.53-2.78. If the content starts changing only after warm-up, the check cannot see it: re-run
  the warm-up from time to time. The check is noisy: it separated Wagtail from the other apps with 30 warm-up sessions,
  failed with 20 and had a small margin with 40 (run 94). Use at least 30 warm-up sessions. It can also miss outright: on Wagtail
  seed 94 (run 101) it saw 1.7% because the half-warm-up threshold came out looser than the full one, and rule 4
  stayed on with 2.58 false alarms per 100 steps; on seed 107 (run 123, normal recorder) it saw 9.6% against the 10%
  bar, with 2.47. So on Wagtail it misses in about 2 of 5 recordings.
  It cannot do better from the warm-up alone: Wagtail's `section` button looks like a normal button during warm-up
  (10-27% new destinations late in warm-up) and only drifts afterwards (47-61% unknown; run 124). **For an app whose
  pages change as the agent uses it (editors, CMSs, feeds), set `destination=False`.** The price: on Wagtail, with rule 4 off,
  problems are flagged later (hanging saves within 3 steps 71% vs 92% with it on; run 126).
  Since run 128 rule 4 also learns while in use: after each session that raised no alarm at all, it remembers whether
  each button's clicks landed somewhere familiar; a button whose last 20 remembered clicks were more than 30% unfamiliar
  is no longer judged by rule 4. This only works if one detector is used for many sessions in a row (the command-line
  tool does this). On the Wagtail recording where the warm-up check missed the drift, false alarms fell from 2.5 to 0. Two fixes (full-warm-up threshold; per-button drop, run 102) also
  switched rule 4 off on practice sites where it catches bounce-backs (up to -17.5 points). If you see many
  "clicks did not lead anywhere expected" alarms on normal use, turn rule 4 off for that app (`destination=False`).
* **Dead links below the fold** (run 88): clicking a dead link far down the page makes the browser scroll to it, so
  the screen changes a lot and the click does not count as "did nothing". On Datasette about 2 in 3 dead-button
  sessions are caught (68%); most misses are short (one dead click). A scroll-aware check did not help enough.
* **The agent's notes ("intent", optional):** harmless (no extra false alarms on any test set) but no proven benefit on
  honest labels (dead buttons 75% -> 80% on one fresh set, 60% -> 60% on another; runs 59-60).
* **Speed:** about 5 seconds for 20 normal sessions plus 1,600 steps on one CPU core (run 45; 1 second before the
  sharper rule 1).

## Use it well

* **Give it ~20 normal sessions per website.** With 5 it's unreliable; with 10, 87–96%; with 20 it's stable (run 41).
* **Learn from sessions that finished their task.** If 30% of them were secretly stuck, it catches about 10 points fewer (run 42).

## Known weak spots

* **Busy pages** (random pictures, ads, lists that change on every visit): about 60–80% of hard cases. It misses most
  "sent back to the previous page" cases there (runs 34–38). A pretrained image model is the planned fix.
* **Dead buttons on the real app:** 67%. The missed ones are short (about 5 steps before the agent finds another way) and
  7 of the 20 missed showed no failed click at all, only the agent wandering to other pages (run 63).
* **Only tested with scripted agents**, on our practice websites and one real app; not yet with real AI agents.
