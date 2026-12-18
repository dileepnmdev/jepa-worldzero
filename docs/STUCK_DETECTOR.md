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
  Optional: `"intent": "<what the agent says it is trying to do>"` on each action (most AI agents write such a note before
  acting). If the normal sessions carry intents too, the detector also flags the same goal held for many steps (run 53).

`NORMAL_SESSIONS_DIR` holds session folders of the agent using the same website normally.

## What it checks (all four; an alarm when any fires)

1. The screen hasn't changed for 3 steps (ignoring spots that change all the time in normal use, like a clock; since
   run 45 small changes such as a counter going up count as a change).
2. A click changed much less of the screen than that button usually does (2 of the last 5 actions).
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
* **A real open-source web app** (Datasette, faults injected; runs 47-50): 99% caught at 0.08 false alarms with a
  predictable test agent; 92–94% at 0.22–0.56 with a less predictable one.
* **With the agent's intents** (real app, less predictable agent, run 53): 98% caught (dead buttons 60% -> 85%) at the
  same 0.25 false alarms per 100 steps. Two notes count as the same goal when they share most of their words, ignoring
  filler like "try again" (run 55). With messier, reworded notes (fresh test, run 55): 98% caught (dead buttons 75% -> 95%) at
  the same 0.31 false alarms; word-for-word matching gained nothing there. Notes paraphrased with different words (run 56): dead buttons 50% -> 75%, false alarms 0.31 -> 0.33.
  **Caveat (run 58):** real-app dead-button numbers are unreliable: the test agent often works around the fault by typing
  the goal address, while the session is still labelled stuck. Corrected labels (run 59, noisy intents): dead buttons
  60% with or without the agent's notes, all faults 90%, 0.14 false alarms per 100 steps. Clean notes (run 60, seed 57):
  dead buttons 75% -> 80% with notes, all faults 95% -> 97%, 0.39 false alarms either way. The notes input is harmless
  but has no proven benefit yet; run 53's bigger gain came from faulty test labels.
* **Speed:** about 5 seconds for 20 normal sessions plus 1,600 steps on one CPU core (run 45; 1 second before the
  sharper rule 1).

## Use it well

* **Give it ~20 normal sessions per website.** With 5 it's unreliable; with 10, 87–96%; with 20 it's stable (run 41).
* **Learn from sessions that finished their task.** If 30% of them were secretly stuck, it catches about 10 points fewer (run 42).

## Known weak spots

* **Busy pages** (random pictures, ads, lists that change on every visit): about 60–80% of hard cases. It misses most
  "sent back to the previous page" cases there (runs 34–38). A pretrained image model is the planned fix.
* **Dead buttons that the agent works around** (e.g. by typing the web address): 70–80% on the real app. Screens show real
  movement there; only the agent's goal would reveal it isn't getting anywhere (runs 48-50).
* **Only tested with scripted agents**, on our practice websites and one real app; not yet with real AI agents.
