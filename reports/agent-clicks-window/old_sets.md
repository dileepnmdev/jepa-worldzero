# Rule 2 over the last N clicks (run 50)

## real app run 47 (clicks window N = 3)
* default: all 99%, hard 3 n/a, false alarms 0.08/100 steps, delay 2; blocking_modal 95%, bounce_back 100%, dead_clicks 100%, request_hangs 100%, server_error 100%, slow_then_error 100%
* default + clicks window: all 99%, hard 3 n/a, false alarms 0.08/100 steps, delay 2; blocking_modal 95%, bounce_back 100%, dead_clicks 100%, request_hangs 100%, server_error 100%, slow_then_error 100%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

## site3 seed 51 (clicks window N = None)
* default: all 97%, hard 3 98%, false alarms 0.42/100 steps, delay 2; blocking_modal 100%, bounce_back 100%, busy_but_stuck 100%, dead_button 85%, infinite_spinner 100%, silent_fail_toast 95%
* default + clicks window: all 97%, hard 3 98%, false alarms 0.42/100 steps, delay 2; blocking_modal 100%, bounce_back 100%, busy_but_stuck 100%, dead_button 85%, infinite_spinner 100%, silent_fail_toast 95%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

## C varied seed 48 (clicks window N = None)
* default: all 83%, hard 3 87%, false alarms 0.36/100 steps, delay 4; blocking_modal 90%, bounce_back 90%, busy_but_stuck 90%, dead_button 75%, infinite_spinner 75%, silent_fail_toast 80%
* default + clicks window: all 83%, hard 3 87%, false alarms 0.36/100 steps, delay 4; blocking_modal 90%, bounce_back 90%, busy_but_stuck 90%, dead_button 75%, infinite_spinner 75%, silent_fail_toast 80%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

## site2 harsh dynamic (clicks window N = None)
* default: all 87%, hard 3 75%, false alarms 0.11/100 steps, delay 2; blocking_modal 100%, bounce_back 30%, busy_but_stuck 100%, dead_button 95%, infinite_spinner 100%, silent_fail_toast 95%
* default + clicks window: all 87%, hard 3 75%, false alarms 0.11/100 steps, delay 2; blocking_modal 100%, bounce_back 30%, busy_but_stuck 100%, dead_button 95%, infinite_spinner 100%, silent_fail_toast 95%
* change: all +0.0 points, false alarms +0.00 (95%: all-recall 0 to 0, false alarms 0.00 to 0.00)

