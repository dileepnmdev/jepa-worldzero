# Research backlog

Ordered: top item = next. Each run takes the top open item, then updates this list
(see `RESEARCH_PLAN.md`, step 5). `[x]` = done (date of log entry), `[~]` = partly done.

## Open

1. [ ] **Less repetitive stuck agent.** Re-record trap sessions where the stuck agent rarely
   repeats the same click (varies targets, types, scrolls, tries other buttons), as real AI agents
   often do. Also give clean sessions some Escape presses and Close clicks. Re-score baselines and
   world model on the new data. *Why: the action-repetition baseline is inflated by our scripted
   agent (step 3), so the current comparison is unfair to the world model.*
2. [ ] **"Never-seen-before screen" baseline.** Flag steps where some screen region looks unlike
   anything in clean training sessions (nearest-neighbour distance of 8×8 patches). *Why: the world
   model's wins may be plain novelty detection (step 4 doubt).*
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
7. [ ] **Held-out website.** Build a second small site with a different look and test the model
   trained on the first one. *Why: a real product must work on websites it has never seen.*

## Done

* [x] Steps 1–4 of the plan (2026-12-07): practice site, 210 recorded sessions, baselines, tiny
  world model. See `RESEARCH_LOG.md`.

## Ideas when the backlog is empty

* Stronger encoder features that run on CPU (e.g. a small pretrained image model, if installable
  from PyPI without sign-up), compared on the same split.
* Detection speed: how many steps after getting stuck does each detector fire?
* Combine world model + simple baselines and check whether the mix beats each alone.
* Real-agent style sessions: an agent that reads the page text and picks actions by simple rules.
* Robustness: different window sizes, dark mode, zoom levels.
