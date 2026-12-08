# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~05:20 UTC (continuous run 2).*

**Honest headline:** our AI model's win is not proven yet. A very simple check, "have I
seen this screen before?", catches **87%** of the tricky stuck cases on our practice site,
more than our model (73%), with a similar number of false alarms.

**Why:** every trap on the practice site shows something that never appears in normal use
(an error message, a popup, a carousel). So "new screen = stuck" works here. It would not
work in real life: a real AI agent visits websites it has never seen, so almost every
screen is "new" and that simple check would cry wolf constantly.

**What this changes:** the test was too easy. Next runs make it fair: normal sessions will
also show harmless popups, spinners that finish and friendly messages, and the model will be
tested on a second website it has never seen. That is the test that decides whether our
model is worth building a product on.

**Problems for the owner:** none. The research loop is running normally.
