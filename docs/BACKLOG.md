# Research backlog

Ordered: top item = next. Each run takes the top open item, then updates this list
(see `RESEARCH_PLAN.md`, step 5). `[x]` = done (date of log entry), `[~]` = partly done.

## Open

1. [ ] **BLOCKED (needs owner): pretrained encoder on CPU.** Network blocks huggingface.co and download.pytorch.org
   (2026-12-08). Unblock: owner allows huggingface.co for this environment, or runs the Colab V-JEPA 2 notebook. Until then
   skip this item. Replace the tiny from-scratch encoder with a
   pretrained image model that already "knows" screens in general (try, in order: a small model installable from PyPI with
   weights downloadable without sign-up; check the network allows the download first). Freeze it, train only the predictor on
   site A, run `cross_site.py`-style tests on site B. *Why: the tiny model does not carry over to an unseen website at all
   (2026-12-08: prediction worse than "nothing changes" on site B; 7–10% of hard cases after warm-up). If no pretrained
   weights can be downloaded here, log it as blocked and say that the owner's Colab V-JEPA 2 run is the way forward.*
2. [ ] **Write the results summary** `docs/AGENT_STUCK_RESULTS.md` (plan step 6): plain English, everything tested so far
   (steps 1–4, runs 1–7), one table per stage, what works, what doesn't, and the recommended decision. *Why: due after ~10
   runs; the main path is blocked on the owner, so a clear write-up is the most useful thing for them now.*
3. [~] **"After an action" signal.** Done as a no-training rule (`agentsim/effect_rule.py`, 2026-12-08): no better than
   screen-hash at equal false alarms. Remaining: the "ignore moving areas" variant catches busy-but-stuck (90% on site A) but
   with ~3x the false alarms; try making it precise (e.g. compare against the same page's normal reaction to that button, or
   require the clicked element's area to stay unchanged). Also try the same idea inside a world model once a pretrained
   encoder is available.
4. [ ] **Bigger test set.** 30 trap sessions per type instead of 10, so results move in steps of
   ~3 points instead of 10. *Why: current numbers are too coarse to trust small differences.*
5. [~] **Many websites for training.** First slice done (2026-12-08): sites C, D, E (different layouts, same pages); training on
   4 sites barely helps on unseen site B (23% vs 7% of hard cases; screen-hash 67%). Remaining: sites with different page
   *structure and tasks* (not only CSS), and more of them. Worth doing mainly together with a pretrained encoder.
6. [ ] **New trap types.** Add harder traps: a click that opens the wrong page, a form that clears
   itself, a page that loads forever with a progress bar that moves. *Why: test whether the world
   model generalises to traps it was not tuned on.*
7. [ ] **Repeat key results with a second recording seed.** *Why: one dataset of 10 sessions per trap; check
   that any future win holds on fresh data before trusting it.*

## Done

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

## Ideas when the backlog is empty


* Stronger encoder features that run on CPU (e.g. a small pretrained image model, if installable
  from PyPI without sign-up), compared on the same split.
* Detection speed: how many steps after getting stuck does each detector fire?
* Combine world model + simple baselines and check whether the mix beats each alone.
* Real-agent style sessions: an agent that reads the page text and picks actions by simple rules.
* Robustness: different window sizes, dark mode, zoom levels.
