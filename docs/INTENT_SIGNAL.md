# What screens can't tell us: an optional "intent" input (design note, run 52)

*No code and no new numbers here. It plans a test; the test's pass/fail rule is in `docs/BACKLOG.md`.*

## The problem

The detector only sees screenshots and actions. Its remaining misses on the real app (runs 48-51) have one thing in common:
**the screen keeps changing, but the agent isn't getting closer to its goal.**

* **Dead buttons it works around (70-80% caught):** the button that matters is dead, so the agent types web addresses,
  reloads or uses other menus. Those pages really load, so to the detector the agent looks like it's making progress.
* **A popup it keeps fighting (85-100% caught):** reloads and typed addresses under the popup change the screen a little
  each time.

Screens alone can't separate "busy and getting somewhere" from "busy and going nowhere". Knowing the goal can.

## What real AI agents already give us

Computer-use agents usually produce, at each step, a short piece of text before the action: what they're about to do
and why ("Apply the filter status = Late"). Most agent frameworks log it. So an optional input per step is realistic:

```
{"kind": "click", "sel": "#apply", "intent": "apply the filter status = Late"}
```

It must stay **optional**: the detector has to keep working on screenshots and actions alone.

## What the intent could add (simplest first)

1. **Same intent, no progress.** The agent states the same sub-goal (after light normalising: lower case, numbers and
   quotes kept) for K steps in a row, whatever the screen does. Catches "works around the dead button" because the
   sub-goal ("apply the filter") never changes while it tries other routes. K is set from normal sessions only, like
   the other rules.
2. **Intent keeps being restated after detours.** The agent returns to an earlier sub-goal 2-3 times within a short
   window (a sub-goal it apparently didn't finish).
3. **Later, and the link to the world-model idea:** turn the stated sub-goal into a target ("a table filtered to Late")
   and measure whether each screen gets closer to it. That needs a model that understands screens and goals, which is
   where a pretrained JEPA-style world model could earn its place: "distance to the goal" is exactly what such
   a model is for. Not testable until the pretrained encoder is available (backlog item 1).

## Risks

* **Agents' words are unreliable.** They sometimes claim progress they didn't make, or rephrase the same sub-goal.
  Rule 1 must tolerate rephrasing (normalisation, or "similar enough" text) and still not fire during long multi-step
  sub-goals.
* **Formats differ** between agent products; the input should be plain text, nothing structured.
* **Privacy:** intents can contain user data (names, addresses). The detector only needs to compare intents with each
  other, so it can work on hashes of the normalised text and never store the text.

## How to test it fairly (the main danger: leaking the answer)

In our recorder the same code decides both the agent's plan and whether a fault is on. If the intent were written from
the fault state, the test would be rigged. Rules for the test, fixed before recording:

* The intent is **only what the agent itself believes**: its current plan step (e.g. "apply the filter"), written by
  the agent code, which never reads the fault state. Labels still come only from the fault, as now.
* **Realistic noise, decided in advance:** normal sessions sometimes keep the same intent over several steps (multi-step
  sub-goals such as "fill in the filter" over select + type + apply), and sometimes rephrase it; stuck agents sometimes
  give up on a sub-goal and state a new one. Concretely: 30% of plan steps get a rephrased wording; a stuck agent switches
  to a new goal with probability 0.15 per step.
* **Rule 1 settings from warm-up only:** K = smallest of 4/6/8 with no alarm on the warm-up sessions.
* **Compare on a fresh recording** (new seed) against the current detector, using the pass/fail rule in the backlog, and
  report a second number with all intents removed (must equal today's detector exactly) as a sanity check.
* **Honesty caveat to keep in every write-up:** even with noise, a scripted agent's intents are cleaner than a real
  agent's. A good result here shows the idea *can* work, not that it works with real agents.

## What it would mean for the product

If it works: the detector gets an optional `intent` field. Screen-only stays the default. With intents, it also covers
"busy but going nowhere", the hardest case for any screen-only method and probably the one customers care about most
(the agent burns time and money while looking active).
