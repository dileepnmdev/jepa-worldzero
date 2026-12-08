# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~04:10 UTC (continuous run 1).*

**Best result so far:** with a more realistic stuck robot agent (one that tries different
things instead of hammering one button), our AI model catches **73% of the tricky stuck
cases vs 50% for the simple checks**, with fewer false alarms. That passes the bar we set
(beat the simple checks by 15+ points on tricky cases).

**What changed this run:** re-recorded all 210 sessions with the more realistic agent. The
simple "same thing again" check fell apart (28% overall); our model barely changed.

**Weak spot:** it still misses many "page just stops responding" cases (dead button,
endless spinner), where the simple screen check is better. Overall the two are level.

**Biggest doubt:** our model might just be noticing "something new on screen" (an error
message or popup it has never seen). Next run tests a simple "new thing on screen" check
to find out whether the model really adds something.

**Problems for the owner:** none.
