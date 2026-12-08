# Status (plain English)

*Updated by every research run. Last update: 2026-12-08, before the continuous loop started.*

**Best result so far:** looking only at the screen, our AI model spots 73% of the tricky
"stuck" cases vs 53% for a simple "screen stopped changing" check, with ~7× fewer false alarms.

**Weak spot:** it misses most "button does nothing" cases (30% vs 100%), because the page's
clock keeps the screen moving.

**Not a win yet:** two simple checks combined tie it on tricky cases and beat it overall, partly
because our robot agent repeats the same click when stuck (unrealistic).

**Next:** re-record with a more realistic stuck agent (backlog item 1).

**Problems for the owner:** none.
