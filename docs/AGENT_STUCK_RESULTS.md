# Can our world model tell when an AI agent is stuck? Results so far

*Plain-English summary of all experiments up to 2026-12-24 (plan steps 1–4 and continuous runs 1–137; sections added as runs went on).
Every number comes from a saved report in `reports/` that a script in `agentsim/` can recreate; the
details and commands are in `docs/RESEARCH_LOG.md`.*

## The question

AI agents that use websites by themselves often get stuck: a button does nothing, a popup blocks the
page, a page loads forever, an error appears, or the page jumps back. A product that spots this early
would save companies money. We wanted to know whether **our world model** (an AI that learns what a
screen normally does next) spots stuck agents **better than simple tricks** anyone could build in an
afternoon.

The simple tricks we compared against:
* **Screen check:** "the screen hasn't changed for 3 steps".
* **Repeat check:** "the agent keeps doing the same thing".
* **Memory check:** "this screen looks like nothing I saw during normal use" (added later as a fairness test).

The "hard cases" are the ones simple tricks were expected to miss: a page that keeps moving but
nothing works, a small error message instead of the next page, and a page that jumps away and back.

## How we tested

* A practice website with 6 kinds of trap, a robot agent that uses it, a screenshot after every action.
* Hundreds of recorded sessions: normal ones (to learn from and to count false alarms) and stuck ones
  (to count how many stuck moments each detector catches).
* We made the test harder step by step, each time removing a shortcut that made something look
  better than it really is.
* Each set has only 10 stuck sessions per trap type, so every percentage moves in steps of about 10 points.

## What happened, stage by stage

"Caught" = share of the hard stuck cases detected. "False alarms" = alarms per 100 normal steps
(1.0 means about one false alarm in every two to three normal sessions).

| Stage | Best simple trick | Our world model | Verdict |
|---|---|---|---|
| 1. First test (robot repeats the same click when stuck) | screen + repeat checks: 93% caught, 0.58 false alarms | 93% caught, 0.08 false alarms | Tie. The repeat check was flattered by the robot's unrealistic habit. |
| 2. More realistic robot (tries different things when stuck) | screen + repeat checks: 50% caught, 0.75 false alarms | **73% caught, 0.33 false alarms** | World model clearly ahead of the screen and repeat checks... |
| 2b. Same data, memory check added | **memory check: 87% caught, 0.50 false alarms** | 73% caught, 0.33 false alarms | ...but a simple memory check does even better. The traps simply looked new. |
| 3. Harmless popups, spinners and messages also appear in normal use | memory check: 90% caught, 0.75 false alarms | 17% caught, 0.25 false alarms | World model collapses. Memory check still works on this one website. |
| 4. Train on website A, test on a website B it has never seen | **screen check: 67% caught, 0.75 false alarms** | 7% caught after a warm-up (or alarms almost constantly without one) | Nothing that learned from website A works on B. Only the screen check, which learns nothing, still works. |
| 5. Train on 4 websites, test on the unseen one | screen check: 67% caught, 0.75 false alarms | 23% caught, 0.25 false alarms | Slightly better, still far behind. |

We also tried three no-training ideas (runs 5 and 7): "did the page react to the click?", and two
ways of making the screen check ignore clocks and moving banners. None beat the plain screen check
reliably: each either raised several times more false alarms or caught fewer stuck cases on the new
website.

## Later: a better simple rule (runs 9–11)

Since the world model could not be improved here, we looked for the best detector without one. A check
that learns, from a few normal sessions on a website, **how much each button normally changes the page**
and flags clicks that change much less, added to the plain screen check:

| Test on the unseen website B | Screen check alone | Screen check + per-button check |
|---|---|---|
| Original hard cases, 30 sessions per trap (run 10) | 73% caught, 0.86 false alarms | **86% caught**, 1.61 false alarms |
| Three new trap types it was never designed for (run 11) | 64% caught, 0.86 false alarms | **78% caught**, 1.61 false alarms |

With 30 sessions per trap, the gain is clearly real (95% range: +6 to +19 points on the original traps,
+7 to +20 on the new ones). The price is about twice as many false alarms: roughly one in every 1.6 normal
sessions instead of one in 2.9. A follow-up (run 12) found no setting that keeps most of the gain without the
extra false alarms: at the same false-alarm rate as the screen check, the best gain is about 4 points. So it
is a trade (catch more, accept more false alarms), not a free improvement. It needs a short warm-up of normal sessions on each website, and on these
practice sites it recognises a button by its id, which real websites would make harder.

## What works

* **The plain screen check** ("nothing changed for 3 steps") works on a website it has never seen, catching
  about two-thirds to three-quarters of the hard cases with few false alarms.
* **Screen check + per-button check** catches clearly more (86%, and 78% on new kinds of trap) at the cost of
  about twice the false alarms. It is the best detector found so far, and it is a set of simple rules, not AI.
* **The testing setup itself** works well. It caught two misleading results before we believed them
  (the robot's repeat habit, and traps that simply looked new), and every result reproduced exactly on re-runs.

## More tests of the simple rules (runs 13-19, 2026-12-09)

* **False alarms can't be removed for free.** Most come from the agent doing things that shouldn't change the
  screen (pressing Escape, waiting, scrolling). Teaching the rules to ignore those actions removed real stuck
  moments just as fast (`reports/agent-false-alarms`, `reports/agent-action-aware`).
* **The rules are fragile.** A bigger window doubled the screen check's false alarms. Zooming the page to 125%
  cut its catch rate on hard cases from 73% to 38% (`reports/agent-robustness`). The reason: the practice pages
  were short. A stuck agent's scrolling moved nothing and looked frozen, so the earlier tests flattered the screen check
  (`reports/agent-zoom-why`).
* **Results depend on the agent's habits.** We added a less scripted agent that reads the page. The
  "same action repeated" check went from useless with the old robot (11%) to the best rule (80%) with an agent that
  retries a lot, then down to 55% when it retries rarely (`reports/agent-reader`, `reports/agent-reader-retry`).
* **Best simple detector so far: all three rules together** (screen check OR per-button check OR repeated action),
  with fixed settings. It catches 5-13 points more hard cases than the two-rule version in every reader test at
  almost no extra false alarms; scores are 70-91% of hard cases (`reports/agent-combo3`).
* **Weak spot: "bounce back"** (the page quietly resets). After fixing its labels, the rules catch only 0-30% of it.

## Runs 20-26 (2026-12-09/10): the simple detector, packaged and checked on more sites

* **A ready-to-use simple detector**: `agentsim/stuck_detector.py`. You feed it each screenshot and action and it says
  "stuck" with a reason. It matches the research version exactly, alarms one step later on average, and takes about 0.5 ms
  per step (`reports/agent-stuck-detector`).
* **Standard test set** (reading agent, correct labels, three recordings) and two more websites. The three rules together
  catch **70-83%** of hard stuck cases on site B and **77-78%** on sites C and E
  (`reports/agent-standard-combo3`, `reports/agent-sites-ce-combo3`).
* **"Going round in circles" rule** (for pages that quietly reset): +5 to +13 points, but 2-28x the false alarms depending
  on the site. Not on by default (`reports/agent-standard-bounce`, `reports/agent-sites-ce-bounce`).
* **False alarms depend on website design**: nearly all come from the "button did nothing" rule. Big moving banners hide
  them; calm sites with small buttons cause them (`reports/agent-sites-fa`).
* **Self-tuning per site works so far**: each site picks how to measure a click's effect using only 30 normal sessions.
  On 4 test sets it always picked the option with the fewest false alarms and never lost catches. On one site that cut
  false alarms from 0.50 to 0.03 per 100 steps (`reports/agent-pick-mode`).

## Runs 27-40 (2026-12-10 to 12-16): "where does this button lead?" and the current best detector

* **New rule (runs 31-33):** remember, from normal use, which screen each button leads to. If the same button twice fails to
  land on any of its usual screens, raise an alarm. It's simple, needs ~30 normal sessions per site and no training.
* **Fewer false alarms (run 39):** counting misses per button instead of across buttons cut its false alarms to 0–0.14 per
  100 steps on its own, at almost the same catch rate. Confirmed on 7 recordings not used to choose it.
* **On by default (run 40):** on a brand-new recording (site C, a different agent style, new seed) the packaged detector with
  this rule caught **87%** of hard stuck cases vs **67%** without it (95% interval +10 to +30 points), with false alarms
  0.42 vs 0.39 per 100 steps. That met the decision rule written in advance, so `StuckDetector()` now uses it.
* **Where it fails:** on pages that change a lot on every visit (random pictures, ads, lists), it drops to ~60% of hard cases
  and misses most "sent back to the previous page" cases. Two hand-made fixes (runs 35-36) and a small learned model trained
  here from scratch (runs 37-38) did not help. A pretrained image model is the next thing to try, and it needs the owner (see
  `docs/STATUS.md`).

## Runs 41-50 (2026-12-16 to 12-17): making it usable, a third site, and a real app

* **How much normal use it needs (run 41, `reports/agent-warmup-size`):** with no normal sessions it catches only 25–67% of
  hard cases; with 10, 87–95%; with 20 it is stable (87–98%). Recommendation: about 20 normal sessions per website.
* **If some of those "normal" sessions were secretly stuck (run 42, `reports/agent-warmup-dirty`):** with 6 of 20 stuck, it
  catches 80–89% instead of 90–100%, with no extra false alarms. It degrades gently; no clean-up step was needed.
* **A command-line tool and a one-page guide (run 43):** `agentsim/stuck_cli.py`, `docs/STUCK_DETECTOR.md`. Same answers as
  the research code on 1,600 steps (`reports/agent-stuck-cli`).
* **A third practice site with different tasks (run 44, `reports/agent-site3`):** tables with pages and filters, a cart, a
  list you reorder. It still caught 98% of traps but raised **5.8 false alarms per 100 steps**: the "screen unchanged" check
  used a tiny copy of the screen, so small changes (a counter going up) looked like nothing happened.
* **Fix (run 45, `reports/agent-fine-change`):** that check now looks at a sharper copy and ignores spots that change all the
  time (a clock). On a fresh recording false alarms fell **4.56 -> 0.42** per 100 steps with hard cases unchanged (98%); on 4
  older recordings hard cases unchanged and false alarms down. Cost: on one older recording 87% -> 83% of all traps.
  **On by default.** Run 46 checked it on busy pages: hard cases within 2 points, false alarms down (0.64 -> 0.11 on the
  busiest).
* **A real web app (run 47, `reports/agent-real-app`):** Datasette, a widely used open-source data browser, run locally and
  broken the way real apps break (requests that never answer, server errors, slow-then-failing pages, buttons killed by a
  script error, a popup that won't close, redirects back). Unchanged, the detector caught **99%** at **0.08** false alarms
  per 100 steps, but with our predictable scripted agent.
* **A less predictable agent (runs 48-50, `reports/agent-real-app-persistent*`):** when stuck it tries other routes (typing the
  address, reloading, other menus) and normal sessions take similar detours. Over three fresh recordings: **92 / 94 / 94%**
  caught, **0.22 / 0.36 / 0.56** false alarms per 100 steps. Weak spot: dead buttons (70–80%): the agent works around them
  by typing addresses, which really does load pages, so screens alone can't tell it is not getting its task done.
* **Tried and rejected (each against a pass/fail rule written before a fresh recording):** a "going in circles" rule (run 49:
  no gain, more false alarms), counting dead clicks over the last few clicks (run 50: no change), and applying the sharper
  check only after clicks (run 46: gave back most of the false-alarm gain).

* **Optional intent input (runs 52-53, `docs/INTENT_SIGNAL.md`, `reports/agent-intent`):** if the agent also says what it is
  trying to do at each step, the detector flags the same goal held for many steps. On a fresh recording with the less
  predictable agent: **92% -> 98%** of stuck moments (dead buttons 60% -> 85%), false alarms unchanged (0.25 per 100 steps).
  Without intents nothing changes. Caveat: our test agent's notes are cleaner than a real agent's.
  Runs 54-55: with messy notes ("try again: ...", goal switches) word-for-word matching lost most of the gain; matching by
  shared words (adopted, pre-registered test on fresh seed 53) gives dead buttons 75% -> 95%, all faults 92% -> 98%, same
  0.31 false alarms. Run 56, notes paraphrased with different words: dead buttons 50% -> 75%, all 90% -> 96%, false
  alarms 0.31 -> 0.33; on a second paraphrase seed (run 57) only 55% -> 60%, same false alarms. The gain varies a lot
  between seeds (20 dead-button sessions each). Matching by letter groups added nothing (run 57, rejected).
  **Caveat (run 58):** on the real app, the persistent test agent reaches the goal by typing its address in 30 of 40
  dead-button sessions while still labelled stuck, so all real-app dead-button percentages (runs 47-57) are suspect.
  Run 59, corrected labels (seed 56, noisy notes): dead buttons 60% with or without notes; the notes' gain was mostly
  an artefact of the over-long labels. Run 60, clean notes, corrected labels (seed 57): dead buttons 75% -> 80%, all
  95% -> 97%, same false alarms: within the pre-registered +5 bar, so no shown benefit. Run 53's +25 is withdrawn.

### Current best detector (`agentsim/stuck_detector.py`, `StuckDetector()`)

Four rules OR'd, all set from ~20–30 normal sessions of the site: screen unchanged for 3 steps (since run 45 judged on a
sharper copy, ignoring always-moving spots); per-button click had less than half its usual effect (2 of the last 5 actions);
same action repeated / back-and-forth; same button twice did not lead to any of its usual screens (in the last 6 actions).
Practice sites: hard cases 87–100% at 0.03–1.1 false alarms per 100 steps; 75–87% on sites whose content changes on every
visit. Real app (Datasette), less predictable agent, honest labels (run 63, three fresh test sets pooled): 93% of all
stuck sessions (91-96%), dead buttons 67%, popups 93%, others 100%, at 0.22 false alarms per 100 steps.

## Runs 51-63 (2026-12-17 to 12-18): the agent's notes, and honest real-app labels

* Optional "intent" input (rule I1): looked like a big win on dead buttons (runs 53-56), but run 58 found the cause in our
  test data: the test agent often got around a dead button by typing the page address, and the session stayed labelled
  stuck. With that fixed (`record_real.js --goal-done 1`, run 59) the notes add 0-5 points: no proven benefit (runs 59-60).
* Two rule ideas for the real app tested with rules fixed in advance, both not adopted: letter-group note matching (run 57),
  address-bar destinations (run 62; no room to gain on the fresh test set).
* Honest real-app summary (run 63, `agentsim/real_summary.py`): 93% caught (91-96%), 0.22 false alarms per 100 steps.
* Small world model trained inside the real app (run 64): predicts the app's next screen well (half the error of "nothing
  changes") but as a detector catches 44-88% at 0.36-1.25 false alarms; the simple rules stay far ahead.
* Second real app, TiddlyWiki (runs 65-66): 97% caught (93-99%) at 0.78 false alarms per 100 steps; the extra false
  alarms come from a button that leads to a different note each time and from repeated Escape presses.
  Run 67: a second recording gave 96% at 5.86 false alarms per 100 steps: as notes pile up, screens drift away from what
  the warm-up saw, and rule 4 (usual destinations) fires; two pre-registered fixes did not help (rejected). A third
  recording (run 68): 100% caught at 0.83; learning destinations while running (rejected) hurt the practice sites.
  Run 69: the drift was a recorder bug, not the app: unsaved drafts from every session piled up on the shared test
  server. Fixed; a clean recording (seed 69) gives 97% caught at 0.50 false alarms per 100 steps, no drift. Runs 66-68
  numbers are superseded. Run 70, three clean recordings pooled (seeds 69-71): 96% caught (94-98%), 0.54 false alarms
  per 100 steps (0.40-0.69); dead clicks 88% (79-94%).
* By how long the agent was stuck (run 71): stuck 5+ steps, 97% caught on Datasette and 98% on TiddlyWiki; most misses
  are 1-2 step moments, except Datasette dead buttons (3+ steps: 69%), where the agent barely touches the dead button.
* Third real app, Django admin (runs 72-74, detector unchanged): three clean recordings pooled, 95% caught (93-97%) at
  0.12 false alarms per 100 steps (0.06-0.19); stuck 5+ steps 98% caught. (Run 72's first recording had a few real
  database errors in normal sessions, a test-setup bug, fixed and superseded.)

## Four real apps, same detector, no changes between them (runs 74, 94)

Each row: three recordings of 240 sessions (120 normal, 120 with a fault switched on part-way), our scripted agent,
honest labels (a stuck period ends when the agent reaches its goal any way or gives up). Warm-up = the first 30 normal
sessions of each recording. Ranges are 95% bootstrap intervals.

| Real app (kind) | Stuck sessions caught | Caught when stuck 5+ steps | False alarms per 100 normal steps | Weakest fault |
|---|---|---|---|---|
| Datasette (data browser, page loads) | 95% (92-97%) | 98% | 0.14 (0.07-0.21) | dead buttons 68% |
| TiddlyWiki (notes, single page) | 97% (95-98%) | 98% | 0.39 (0.28-0.51) | dead buttons 88% |
| Django admin (forms, saves) | 95% (93-97%) | 98% | 0.10 (0.05-0.17) | dead buttons 81% |
| Wagtail CMS admin (page tree, editor; two recordings) | 97% (94-99%) | 97% | 0.03 (0.00-0.07)* | dead buttons 85% |

\* **Caution (run 123):** Wagtail's false alarms are 0.03-0.08 on three of five recordings (seeds 92, 93, 102) but about
2.5 per 100 normal steps on the other two (seed 94: 2.58, seed 107: 2.47; `reports/agent-heldout-wt107`,
`reports/agent-fa-reasons-wt107`). In both, the warm-up self-check that should switch rule 4 off on Wagtail just misses
(1.7% and 9.6% against its 10% bar), and rule 4 then raises almost all the false alarms. Seed 107 was recorded without
the recorder change that run 109 blamed for seed 94, so that explanation was wrong or incomplete. **Update (run 128):** since run 128 rule 4 also learns while in use and stops
judging a button that keeps landing on unfamiliar pages (only from sessions with no alarm). Scored with one detector
over each recording's sessions in a fixed order (`reports/agent-gateonall-wt`, `-wt2`, default rows), Wagtail false
alarms are now 0.028 / 0.028 / 0.083 / 0.000 / 0.056 on seeds 92 / 93 / 102 / 107 / 109 (caught 95.8 / 97.5 / 94.1 /
95.8 / 94.2%). Seed 94 was deleted to save space before run 128 and was not re-scored.

Run 94 re-scored every row with all settings adopted so far (`reports/agent-headline-ds`, `-tw`, `-dj`, `-wt`;
stuck length in `agent-headline-window-*`): the first three rows are unchanged to the last digit. Wagtail's row uses
the warm-up self-check of run 93, which switches rule 4 off for that app; before it, Wagtail had 96% at 2.15 false
alarms. **Caution (run 101):** a third fair Wagtail recording (seed 94) did not trip the self-check (1.7% of
clicks on unknown places in warm-up), so rule 4 stayed on and false alarms were 2.58 per 100 normal steps (97.5%
caught); with rule 4 off, 0.08 (`reports/agent-fa-reasons`). The 0.04 above holds for seeds 92-93 only. **Fresh recordings (run 106,
`reports/agent-fresh-check`):** one new seed per app, same settings: caught Datasette 95.8%, TiddlyWiki 96.6%, Django
95.8%, Wagtail 97.5% (all at or above the table); false alarms Datasette 0.56 (table 0.22), TiddlyWiki 0.53 (0.54),
Django 0.06 (0.12), Wagtail 2.58 (0.04). Catch rates hold; false alarms vary more between recordings than the table's
intervals suggest (Datasette and Wagtail higher on the fresh seed). A second fresh Datasette seed (99, run 107):
95% caught, 0.69 false alarms — Datasette's false alarms on new recordings are higher than the table's 0.22, all from
rule 1 on normal steps that change nothing (Sort-by box before Apply, reloads, same address). **Run 108 found the
main cause in the recorder, not the detector:** since run 104 the recorders look up each clicked element's screen
position, which shifts the agent's timing. Two Datasette seeds recorded without that lookup (100, 101) give 0.36 and
0.36 false alarms (with it: 0.56, 0.69; the table's seeds: 0.14-0.39) and 91% / 88% caught (with it: 96% / 95%).
So the fresh-seed numbers above (all recorded with the lookup) are not like-for-like with the table. Wagtail without
the lookup (seed 102, run 109): 94% caught, 0.08 false alarms, the warm-up self-check works as on seeds 92-93 (run 109
read this as "the seed-94 problem came with the lookup"; seed 107, also without it, has the same problem: run 123). Django without the lookup (seed 103, run 110): 97% caught, 0.14 false alarms.
TiddlyWiki without the lookup (seed 104, run 111): 97% caught, 0.58 false alarms. **Summary of fresh recordings
without the lookup** (`reports/agent-fresh-check-nolookup`): TiddlyWiki, Django and Wagtail match the table; Datasette
catches fewer (89% vs 93%, mostly dead buttons: 45-55% vs 67%) with 0.36 false alarms (table 0.22).
**Run 112 change (`unknown_typ`, on by default):** buttons never clicked during warm-up are now judged by rule 2 against
a typical button. Datasette dead buttons 60.0 -> 65.0% pooled over seeds 56-58/100/101, Datasette 56-58 all faults
90.0/96.7/93.3 -> 92.5/96.7/94.2%, C varied +3.3; every other recording identical and no false-alarm change
(`reports/agent-unknown-typ-*`). The table above was re-scored with it in run 113: only the Datasette row changed
(93% -> 94% caught; blocking popups 93% -> 98%, dead buttons 67% -> 68%; false alarms the same).
**Run 114 change (`quiet_keys`, on by default):** when the screen stays the same only because the agent repeats steps
that normally change nothing (picking in a sort box before Apply, reloading, retyping the same address), the "screen
unchanged" check waits 5 steps instead of 3. Same catches on all 19 test recordings; false alarms down on 11 and
equal on the rest. The table's false-alarm column is re-scored with it (before: 0.22 / 0.54 / 0.12 / 0.04).
**How fast (run 116, `reports/agent-delay-{a,b}`):** on caught stuck periods the first alarm comes a median 1-3 steps
after the agent gets stuck (stuck periods last 6-12 steps). Slowest: blocking popups on Datasette and Wagtail (about
60% within 3 steps, 90% within 6).
**Run 118 change (`same_return`, on by default):** a reload or address-bar visit that comes back to the same screen
no longer counts as the screen changing (unless such reloads normally do that). Blocking popups flagged within 3 steps
on Datasette 61% -> 83%; caught up on 8 of 19 test recordings, down on none, false alarms identical on all. Table
re-scored: Datasette 94 -> 95%, TiddlyWiki 96 -> 97%, blocking popups now 98-100% on all four (the "5+ steps" column
is from run 113).
**Held-out check (run 119):** on a new Datasette recording used by no earlier run (seed 105), the detector with runs
112-118's changes caught 94% vs 92.5% without them, with 0.36 vs 0.47 false alarms per 100 normal steps
(`reports/agent-heldout-ds105`). Same on a new Django recording (seed 106): 93.3% vs 92.4% caught, false alarms 0.06
both (`reports/agent-heldout-dj106`). And on new Wagtail (seed 107) and TiddlyWiki (seed 108) recordings: 95.8% vs 95.0% and 98.3% vs 98.3% caught,
false alarms 2.47 vs 2.50 (see the Wagtail caution) and 0.33 vs 0.50 (`reports/agent-heldout-wt107`, `-tw108`).
**Run 122 change (`return_fallback`, on by default):** where the warm-up switches rule 4 off (Wagtail), run 118's
"reload came back to the same screen" check had no tolerance and accepted only identical screens; it now uses a
quarter of a normal reload's screen change. Wagtail 95% -> 97% caught (seed 93 95.0 -> 97.5%), bounce-backs flagged
within 3 steps 69% -> 74%; other apps unchanged except Datasette 56's false alarms 0.08 -> 0.11
(`reports/agent-retfb-*`). Older reports: `reports/agent-real-summary` (Datasette seeds 56-58), `agent-real-summary-tw` (69-71),
`agent-real-summary-dj` (73-75), `agent-real-summary-wt` (Wagtail 92-93, normal and fault sessions mixed in time); stuck-length split in `reports/agent-window-recall` and `agent-window-recall-dj`. What still gets through is
mostly a dead button the agent gives up on after 1-2 tries; on Datasette also dead buttons the agent hardly presses.
**Wagtail's false alarms** all come from rule 4: its page lists keep changing as pages are added, so the screens after
a click drift from what warm-up learned (runs 89-92). Two fixes that learn while running were rejected (runs 68, 91);
switching rule 4 off for such an app costs about 1 point of catches and removes nearly all false alarms. Since run 93
the detector does this by itself: during warm-up it checks whether clicks keep landing on new places (Wagtail 14-17%
of clicks, every other test 0-7%); above 10% rule 4 is switched off. The other three apps and the practice sites are
unchanged. Blind spot: lists that start changing only after warm-up (Wagtail recorded "normal sessions first": 5.7%,
rule 4 stays on, 0.83 false alarms).
These are simple rules, not the world model; see "Recommended decision".

**Limit found in run 75: the warm-up must match the app's look.** Warmed up on Django admin in light mode and tested in
dark mode, the detector still catches 97% but raises 6.92 false alarms per 100 steps instead of 0.11 (the reverse is
just as bad). All of them come from one rule, "the button did not lead where it usually leads", which remembers
destination screens as pictures. **Fixed in run 77** (rule fixed in advance, tested on all 14 earlier test sets): the
detector now checks the first 3 screens of each session; if they all look unlike anything in warm-up, that one rule
sits out the session. Light warm-up, dark use: 0.06 false alarms per 100 steps (was 6.92), 93% caught; nothing changed
on any earlier test. Browser zoom (run 78): learned at 100%, used at 125%: 0.33 false alarms per 100 steps instead of
0.06; **fixed in run 79** by also comparing the layout of the first 3 screens: 0.06, 93% caught, earlier tests unchanged.
Window size (run 80): learned at 512x512, used at 768x512: no change (97%, 0.06); the other way round 0.25 false alarms
instead of 0.08 (a different rule, small). Sessions starting on a random page (run 81): no change (91%, 0.08-0.19 vs 91%, 0.11), but our agent goes to the home
page first. An agent that first waits 3 steps on an unfamiliar page (run 82): the look check costs nothing (92-93%
caught), but the 3 idle steps themselves raise false alarms to 1.3-2.1 per 100 steps: on screen, an agent pausing on
purpose looks like an agent waiting for a page that never loads.

## Runs 126-137 (2026-12-23 to 12-24): a self-correcting rule 4, and the world model on real apps

* **Rule 4 learns during use (run 128, adopted).** After each normal-looking session it remembers where each button
  led; a button whose clicks keep landing somewhere unfamiliar is no longer judged. Wagtail's worst recording went
  from 2.47 to 0 false alarms per 100 normal steps; caught unchanged on all 22 recordings; it starts helping after
  about 2 normal sessions (run 129). Keeping rule 4 on for Wagtail with it was tried and rejected (faster alarms,
  but up to +0.36 false alarms; run 130).
* **The deciding world-model test is built (`agentsim/feat_world.py`, bar pre-registered in run 134).** A world model
  predicts the next screen's features from the current one and the action; a big surprise raises an alarm. With the
  two photo-trained image models we have (MobileNetV3, ResNet50), trained on TiddlyWiki and tested on Wagtail: 15%
  and 23% caught at 0.39 / 0.33 false alarms; the rules on the same sessions 96% at 0.03 (run 135). Even on its own
  app it catches under a third. Combined with the rules it adds no catches, only false alarms (run 136).
* **V-JEPA 2 is still untested:** huggingface.co is allowed since 2026-12-24, but the model file is served from
  `us.aws.cdn.hf.co`, which is not yet allowed. Its CPU cost is measured: ~0.8 s per screenshot (run 133).
* **Why misses happen:** hanging saves are flagged late because the first save click looks like progress (run 126);
  most missed dead buttons on Wagtail are clicked once and the agent leaves by itself within 1-5 steps (run 137).

## What doesn't work (yet)

* **Our small world model, trained from scratch, is not a product.** Its early win came from noticing
  "something new appeared on screen". That stops working once normal pages also show popups and messages,
  and it does not carry over to a new website at all: there, its guesses about the next screen are worse
  than "nothing will change".
* Training it on 4 hand-made websites instead of 1 barely helped.

## Limits of these results

* Scripted agents, not real AI agents. Since run 47 one test uses a real open-source app (Datasette), but still with our
  scripted agent and faults we injected.
* Small numbers: 10 stuck sessions per trap type.
* The practice websites share the same pages and buttons; real websites differ far more. Four real apps so far
  (runs 63-74), each with its own warm-up. A theme change after warm-up (dark mode) is handled since run 77; window
  size is handled (run 80, small effect the other way round); zoom since run 79.
* An agent that pauses (waits or scrolls 3+ times in a row) on a still page gets false alarms (1.3-2.1 per 100 steps,
  run 82). Giving pure waiting more time (run 84) halves them but misses more real problems when the agent waits
  patiently while stuck (all faults 92% -> 89%), so it is not used. Since run 85 only a pause at the very start
  of a session gets more time (0.81 instead of 2.06; nothing else changed).
* A test agent that mostly waits when stuck is caught about as often as the normal one on all three apps (run 86:
  Datasette 93%, TiddlyWiki 100%, Django 92%).

## Recommended decision

1. **Do not build a product on the current small model.** It does not beat the simple screen check.
2. **The one test that could change the answer** is a world model built on a *pretrained* vision model:
   one that has already seen huge amounts of images or video, such as V-JEPA 2. Such a model may understand
   screens in general and so work on websites it has never seen, which is exactly where ours fails.
   That test is blocked in this cloud environment (model downloads are not allowed). It needs the owner to
   either allow downloads from huggingface.co here (one approval, free) or run the Colab notebook
   `notebooks/colab_train_vjepa2.ipynb`.
3. **If the pretrained model also fails to beat the simple rules on an unseen website** (now: screen check +
   per-button check + repeated action), stop the world-model version of this product. A "stuck detector" could still be built
   from those simple rules, but it would be easy for others to copy, and the world-model effort should move to
   a different problem.
4. **If it succeeds**, the next steps are: more varied websites, real AI agents instead of the scripted
   robot, and larger test sets.
