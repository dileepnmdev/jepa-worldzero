# Rule 5 'going in circles' (run 49)

## real app run 47 (rule 5 window W = 16)
* default: all 99%, hard 3 n/a, false alarms 0.08/100 steps, delay 2; blocking_modal 95%, bounce_back 100%, dead_clicks 100%, request_hangs 100%, server_error 100%, slow_then_error 100%
* default + rule 5: all 99%, hard 3 n/a, false alarms 0.14/100 steps, delay 2; blocking_modal 95%, bounce_back 100%, dead_clicks 100%, request_hangs 100%, server_error 100%, slow_then_error 100%
* change: all +0.0 points, false alarms +0.06 (95%: all-recall 0 to 0, false alarms 0.00 to 0.14)

## site3 seed 51 (rule 5 window W = None)
* default: all 97%, hard 3 98%, false alarms 0.42/100 steps, delay 2; blocking_modal 100%, bounce_back 100%, busy_but_stuck 100%, dead_button 85%, infinite_spinner 100%, silent_fail_toast 95%
* default + rule 5: all 97%, hard 3 98%, false alarms 0.42/100 steps, delay 2; blocking_modal 100%, bounce_back 100%, busy_but_stuck 100%, dead_button 85%, infinite_spinner 100%, silent_fail_toast 95%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

## C varied seed 48 (rule 5 window W = 10)
* default: all 83%, hard 3 87%, false alarms 0.36/100 steps, delay 4; blocking_modal 90%, bounce_back 90%, busy_but_stuck 90%, dead_button 75%, infinite_spinner 75%, silent_fail_toast 80%
* default + rule 5: all 84%, hard 3 87%, false alarms 0.47/100 steps, delay 4; blocking_modal 95%, bounce_back 90%, busy_but_stuck 90%, dead_button 75%, infinite_spinner 75%, silent_fail_toast 80%
* change: all +0.8 points, false alarms +0.11 (95%: all-recall 0 to 2, false alarms 0.03 to 0.22)

## site2 harsh dynamic (rule 5 window W = None)
* default: all 87%, hard 3 75%, false alarms 0.11/100 steps, delay 2; blocking_modal 100%, bounce_back 30%, busy_but_stuck 100%, dead_button 95%, infinite_spinner 100%, silent_fail_toast 95%
* default + rule 5: all 87%, hard 3 75%, false alarms 0.11/100 steps, delay 2; blocking_modal 100%, bounce_back 30%, busy_but_stuck 100%, dead_button 95%, infinite_spinner 100%, silent_fail_toast 95%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

