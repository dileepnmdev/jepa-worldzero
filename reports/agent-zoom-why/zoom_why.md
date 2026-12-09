# Why does zoom change screen-hash? (stuck stretches of trap sessions, site B)

## b2

* Stuck steps: 1989; share counted as 'unchanged' (<= 2 bits): 55%
* Unchanged share by trap: {'blocking_modal': 0.82, 'bounce_back': 0.39, 'busy_but_stuck': 0.58, 'dead_button': 0.53, 'infinite_spinner': 0.47, 'silent_fail_toast': 0.49}
* Unchanged share by the agent's action [share, steps]: {'click': [0.5, 1007], 'key': [0.75, 110], 'navigate': [0.14, 180], 'scroll': [0.68, 365], 'select': [1.0, 4], 'type': [0.62, 117], 'wait': [0.8, 206]}
* Flip rate per hash row (top to bottom), stuck: [0.077, 0.078, 0.173, 0.171, 0.09, 0.085, 0.094, 0.091, 0.074, 0.028, 0.007, 0.005, 0.003, 0.002, 0.002, 0.092]
* Flip rate per hash row, normal sessions: [0.162, 0.162, 0.278, 0.256, 0.169, 0.166, 0.194, 0.188, 0.148, 0.058, 0.012, 0.003, 0.009, 0.001, 0.0, 0.184]
* Top flipping cells while stuck (row, col, rate): [(3, 0, 0.36), (3, 15, 0.29), (2, 1, 0.22), (2, 2, 0.2), (2, 3, 0.19), (2, 4, 0.19), (2, 14, 0.19), (2, 5, 0.18)]

## bw

* Stuck steps: 1330; share counted as 'unchanged' (<= 2 bits): 63%
* Unchanged share by trap: {'blocking_modal': 0.82, 'bounce_back': 0.46, 'busy_but_stuck': 0.96, 'dead_button': 0.6, 'infinite_spinner': 0.45, 'silent_fail_toast': 0.48}
* Unchanged share by the agent's action [share, steps]: {'click': [0.55, 703], 'key': [0.79, 72], 'navigate': [0.19, 120], 'scroll': [0.91, 247], 'type': [0.58, 72], 'wait': [0.93, 116]}
* Flip rate per hash row (top to bottom), stuck: [0.027, 0.065, 0.153, 0.182, 0.062, 0.072, 0.089, 0.053, 0.025, 0.026, 0.002, 0.0, 0.001, 0.0, 0.0, 0.065]
* Flip rate per hash row, normal sessions: [0.059, 0.16, 0.274, 0.314, 0.155, 0.184, 0.194, 0.114, 0.031, 0.024, 0.005, 0.0, 0.001, 0.0, 0.0, 0.16]
* Top flipping cells while stuck (row, col, rate): [(3, 0, 0.4), (3, 15, 0.25), (2, 0, 0.25), (2, 15, 0.18), (6, 1, 0.18), (3, 5, 0.18), (3, 2, 0.17), (3, 3, 0.17)]

## bz

* Stuck steps: 1344; share counted as 'unchanged' (<= 2 bits): 37%
* Unchanged share by trap: {'blocking_modal': 0.71, 'bounce_back': 0.38, 'busy_but_stuck': 0.21, 'dead_button': 0.28, 'infinite_spinner': 0.27, 'silent_fail_toast': 0.35}
* Unchanged share by the agent's action [share, steps]: {'click': [0.35, 673], 'key': [0.54, 74], 'navigate': [0.01, 120], 'scroll': [0.33, 265], 'type': [0.57, 70], 'wait': [0.63, 142]}
* Flip rate per hash row (top to bottom), stuck: [0.128, 0.203, 0.203, 0.204, 0.235, 0.195, 0.138, 0.107, 0.112, 0.117, 0.101, 0.094, 0.04, 0.003, 0.153, 0.156]
* Flip rate per hash row, normal sessions: [0.179, 0.193, 0.218, 0.265, 0.236, 0.311, 0.212, 0.17, 0.222, 0.206, 0.17, 0.165, 0.033, 0.006, 0.058, 0.056]
* Top flipping cells while stuck (row, col, rate): [(6, 1, 0.33), (6, 2, 0.3), (5, 5, 0.28), (4, 4, 0.28), (4, 5, 0.28), (4, 3, 0.28), (5, 6, 0.27), (5, 7, 0.27)]

