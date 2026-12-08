# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~08:15 UTC (continuous run 3).*

**Honest headline:** our current AI model is not good enough yet. When normal sessions also
show harmless popups, loading spinners and messages (as real websites do), it catches only
**17%** of the tricky stuck cases. Before, it caught 73%, but that was mostly from noticing
"something unusual appeared", which no longer tells stuck apart from normal.

**What still works:** a simple check that remembers what this one website normally looks like
catches 90%. It seems to notice that after the agent clicks the main button, the page does not
move on as it normally would. That is a real clue, but a memory of one website cannot work on
websites it has never seen, which is what a real product needs.

**What's next:** (1) the decisive test: train on one website, test on a different one;
(2) teach the model the "did the page react to the click as expected?" clue directly;
(3) try a stronger model, since the tiny one can no longer predict the busier pages well.

**Problems for the owner:** none. The loop is running normally. This is the research doing its
job: finding out early what does and doesn't work.
