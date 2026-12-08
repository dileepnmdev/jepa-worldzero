# Research backlog

Ordered: top item = next. Each run takes the top open item, then updates this list
(see `RESEARCH_PLAN.md`, step 5). `[x]` = done (date of log entry), `[~]` = partly done.

## Open

1. [ ] **Harmless look-alikes in normal sessions.** Add a site option so normal (clean) sessions also show harmless
   popups that close, spinners that finish, success/info toasts, and moving carousels with working controls. Re-record
   (`--style varied`), re-score novelty, screen-hash, repetition and world model. *Why: novelty beats the world model
   (87% vs 73% on hard cases, 2026-12-08) only because traps look new; this removes that shortcut.*
2. [ ] **Held-out website (moved up).** Build a second small site with a different look and layout; train on site A,
   test on site B (both clean and traps). *Why: real agents visit unseen sites, where "new" is normal; this is the
   test that matters for a product.*
3. [ ] **Ignore clocks and animations.** Make "screen stopped changing" robust to small moving
   regions (per-region stagnation, or mask regions that always move in clean data). *Why: the world
   model catches only 30% of dead buttons vs 100% for screen-hash (step 4).*
4. [ ] **Bigger test set.** 30 trap sessions per type instead of 10, so results move in steps of
   ~3 points instead of 10. *Why: current numbers are too coarse to trust small differences.*
5. [ ] **Effect-of-action signal for web.** Retune the "unresponsive" signal for web sessions
   (compare predicted change after a click vs after wait), and report it alone. *Why: it fires on only
   15% of traps now; it is the signal that should catch busy-but-stuck and wrong-effect cases.*
6. [ ] **New trap types.** Add harder traps: a click that opens the wrong page, a form that clears
   itself, a page that loads forever with a progress bar that moves. *Why: test whether the world
   model generalises to traps it was not tuned on.*
7. [ ] **Repeat key results with a second recording seed.** *Why: one dataset of 10 sessions per trap; check
   the +23-point gap holds on fresh data before trusting it.*

## Done

* [x] Never-seen-before screen baseline (2026-12-08): `agentsim/novelty.py`. Beats the world model on
  the current site (87% vs 73% hard cases): the site is too easy.

* [x] Less repetitive stuck agent (2026-12-08): `--style varied`, v2 data in `runs/agent_*_v2`. Simple
  checks drop to 50% on hard cases; world model 73%.

* [x] Steps 1–4 of the plan (2026-12-07): practice site, 210 recorded sessions, baselines, tiny
  world model. See `RESEARCH_LOG.md`.

## Ideas when the backlog is empty

* Stronger encoder features that run on CPU (e.g. a small pretrained image model, if installable
  from PyPI without sign-up), compared on the same split.
* Detection speed: how many steps after getting stuck does each detector fire?
* Combine world model + simple baselines and check whether the mix beats each alone.
* Real-agent style sessions: an agent that reads the page text and picks actions by simple rules.
* Robustness: different window sizes, dark mode, zoom levels.
