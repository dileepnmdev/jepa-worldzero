# Hangs vs harmless pauses (run 83, diagnosis)

## practice C

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| infinite_spinner | 20 | 20 | 20 | 11.5 | 0.15 | 0.04 | 2 | 0 |

Normal test sessions, alarm steps by rule: clicks did not lead anywhere expected 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: 

## site2 hard

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| infinite_spinner | 20 | 20 | 19 | 11.3 | 0.13 | 0.08 | 2 | 1 |

Normal test sessions, alarm steps by rule: same action repeated 2, clicks did not lead anywhere expected 1, screen unchanged 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 1

## Datasette 56

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| request_hangs | 20 | 20 | 16 | 11.6 | 0.08 | 0.17 | 2 | 12 |
| slow_then_error | 20 | 20 | 12 | 11.2 | 0.09 | 0.16 | 3 | 14 |

Normal test sessions, alarm steps by rule: screen unchanged 4, same action repeated 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 3, no idle 1

## Datasette 57

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| request_hangs | 20 | 20 | 18 | 10.8 | 0.09 | 0.11 | 2 | 13 |
| slow_then_error | 20 | 20 | 17 | 11.2 | 0.07 | 0.14 | 3 | 15 |

Normal test sessions, alarm steps by rule: screen unchanged 15, going back and forth 2, same action repeated 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 11, no idle 4

## Datasette 58

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| request_hangs | 20 | 20 | 19 | 11.0 | 0.05 | 0.14 | 2 | 9 |
| slow_then_error | 20 | 20 | 19 | 11.1 | 0.06 | 0.14 | 3 | 16 |

Normal test sessions, alarm steps by rule: screen unchanged 5, going back and forth 2, same action repeated 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 4, no idle 1

## TiddlyWiki 69

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| save_hangs | 24 | 23 | 20 | 11.1 | 0.16 | 0.25 | 3 | 8 |

Normal test sessions, alarm steps by rule: clicks did not lead anywhere expected 17, screen unchanged 9, same action repeated 6, going back and forth 6, clicks did nothing 3

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 6, no idle 2, all 3 idle 1

## Django 73

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| save_hangs | 21 | 20 | 20 | 9.7 | 0.13 | 0.24 | 1 | 0 |

Normal test sessions, alarm steps by rule: clicks did nothing 1, same action repeated 1, screen unchanged 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 1

## Django 74

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| save_hangs | 24 | 24 | 24 | 10.9 | 0.13 | 0.25 | 1 | 0 |

Normal test sessions, alarm steps by rule: clicks did nothing 6, screen unchanged 2, same action repeated 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: some idle 1, all 3 idle 1

## Django 75

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| save_hangs | 22 | 22 | 21 | 11.2 | 0.13 | 0.28 | 1 | 1 |

Normal test sessions, alarm steps by rule: same action repeated 2, clicks did nothing 1

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: 

## Django 80 (lingering start)

| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | median steps to first alarm | first alarm only rules 1/3 |
|---|---|---|---|---|---|---|---|---|
| save_hangs | 24 | 24 | 24 | 10.7 | 0.15 | 0.20 | 1 | 0 |

Normal test sessions, alarm steps by rule: clicks did nothing 69, screen unchanged 46, same action repeated 17

'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: all 3 idle 45, some idle 1

