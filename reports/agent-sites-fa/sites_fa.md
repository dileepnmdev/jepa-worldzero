# Why false alarms differ between sites (reader agent, 90 normal sessions each)

## site B

* Screen unchanged (<= 2 hash bits) on 8% of normal steps; < 5% of the screen changes on 11%
* screen-hash: 1 false alarms (0.03 per 100 steps); causes {'other': 1}; pages {'wizard.html': 1}
* per-button only: 17 false alarms (0.47 per 100 steps); causes {'other': 12, 'popup close': 3, 'typing': 2}; pages {'index.html': 9, 'checkout.html': 4, 'done.html': 4}
* repetition only: 0 false alarms (0.0 per 100 steps); causes {}; pages {}
* Normal clicks that look 'ineffective' to the per-button rule (< 0.5 x typical): 7.0%
* Typical click effect per button (warm-up): {'#add': 0.828, '#back': 0.422, '#checkout': 0.406, '#finish': 0.531, '#item-blue': 0.812, '#item-green': 0.719, '#item-red': 0.828, '#next1': 0.281, '#next2': 0.469, '#overlay-close': 1.0, '#pay': 0.422, '#submit': 0.625, '#task-form': 0.625, '#task-shop': 0.594, '#task-wizard': 0.547}

## site C

* Screen unchanged (<= 2 hash bits) on 3% of normal steps; < 5% of the screen changes on 1%
* screen-hash: 2 false alarms (0.06 per 100 steps); causes {'other': 2}; pages {'checkout.html': 2}
* per-button only: 0 false alarms (0.0 per 100 steps); causes {}; pages {}
* repetition only: 0 false alarms (0.0 per 100 steps); causes {}; pages {}
* Normal clicks that look 'ineffective' to the per-button rule (< 0.5 x typical): 0.2%
* Typical click effect per button (warm-up): {'#add': 0.438, '#back': 0.328, '#checkout': 0.312, '#finish': 0.422, '#item-blue': 0.445, '#item-green': 0.5, '#item-red': 0.438, '#next1': 0.328, '#next2': 0.359, '#overlay-close': 0.875, '#pay': 0.422, '#submit': 0.5, '#task-form': 0.438, '#task-shop': 0.43, '#task-wizard': 0.391}

## site E

* Screen unchanged (<= 2 hash bits) on 12% of normal steps; < 5% of the screen changes on 17%
* screen-hash: 5 false alarms (0.14 per 100 steps); causes {'other': 4, 'popup close': 1}; pages {'wizard.html': 3, 'form.html': 2}
* per-button only: 34 false alarms (0.94 per 100 steps); causes {'other': 21, 'typing': 10, 'popup close': 3}; pages {'index.html': 12, 'done.html': 10, 'form.html': 10, 'checkout.html': 2}
* repetition only: 0 false alarms (0.0 per 100 steps); causes {}; pages {}
* Normal clicks that look 'ineffective' to the per-button rule (< 0.5 x typical): 8.4%
* Typical click effect per button (warm-up): {'#add': 0.422, '#back': 0.25, '#checkout': 0.219, '#finish': 0.234, '#item-blue': 0.453, '#item-green': 0.438, '#item-red': 0.453, '#next1': 0.109, '#next2': 0.125, '#overlay-close': 1.0, '#pay': 0.297, '#submit': 0.422, '#task-form': 0.344, '#task-shop': 0.297, '#task-wizard': 0.25}

