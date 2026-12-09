# What causes the false alarms on site B (90 normal sessions, 3,600 steps)

## screen-hash: 31 false alarms

| Cause | Count |
|---|---|
| popup close | 15 |
| other | 13 |
| repeat click | 3 |

Pages: wizard.html 9, form.html 6, product.html 5, index.html 5, done.html 4, cart.html 2

## per-button only (added by the combination): 33 false alarms

| Cause | Count |
|---|---|
| other | 13 |
| typing | 8 |
| popup close | 7 |
| repeat click | 5 |

Pages: index.html 12, shop.html 6, form.html 5, done.html 3, checkout.html 3, wizard.html 2, cart.html 1, product.html 1

## Every false alarm

| Detector | Session | Steps | Cause | Page | Actions (from the step before) |
|---|---|---|---|---|---|
| screen-hash | 7 | 21-25 | popup close | product.html | click:#overlay-close, scroll:150, click:#item-red, click:#item-red, type:#qty |
| screen-hash | 13 | 5-8 | popup close | product.html | click:#overlay-close, wait:None, scroll:-150, type:#qty |
| screen-hash | 16 | 32-35 | repeat click | done.html | click:#pay, click:#pay, scroll:-150, click:#back |
| screen-hash | 18 | 4-7 | other | wizard.html | click:#next1, scroll:-150, select:#plan, wait:None |
| screen-hash | 20 | 23-26 | popup close | wizard.html | click:#next2, scroll:150, key:Escape, scroll:150 |
| screen-hash | 25 | 26-29 | other | form.html | type:#email, scroll:-150, scroll:-150, select:#topic |
| screen-hash | 27 | 33-36 | other | form.html | type:#email, scroll:-150, select:#topic, scroll:-150 |
| screen-hash | 28 | 28-31 | other | done.html | click:#finish, wait:None, click:#back, click:#task-form |
| screen-hash | 31 | 3-6 | popup close | wizard.html | click:#overlay-close, click:#overlay-close, type:#user, wait:None |
| screen-hash | 33 | 16-19 | popup close | wizard.html | click:#overlay-close, scroll:-150, type:#user, scroll:-150 |
| screen-hash | 34 | 37-40 | other | product.html | click:#item-blue, scroll:150, type:#qty, wait:None |
| screen-hash | 36 | 32-35 | popup close | wizard.html | click:#task-wizard, key:Escape, wait:None, type:#user |
| screen-hash | 38 | 36-40 | popup close | wizard.html | click:#task-wizard, wait:None, click:#overlay-close, wait:None, type:#user |
| screen-hash | 42 | 18-22 | popup close | product.html | click:#overlay-close, scroll:-150, click:#overlay-close, type:#qty, wait:None |
| screen-hash | 43 | 37-40 | other | form.html | type:#email, wait:None, wait:None, select:#topic |
| screen-hash | 49 | 3-6 | popup close | wizard.html | click:#overlay-close, click:#task-wizard, type:#user, wait:None |
| screen-hash | 49 | 14-17 | popup close | form.html | type:#email, select:#topic, wait:None, key:Escape |
| screen-hash | 51 | 11-14 | repeat click | product.html | click:#item-green, click:#item-green, scroll:-150, type:#qty |
| screen-hash | 52 | 23-26 | other | wizard.html | click:#task-wizard, type:#user, scroll:-150, scroll:-150 |
| screen-hash | 53 | 36-40 | popup close | cart.html | click:#overlay-close, click:#overlay-close, click:#checkout, scroll:-150, click:#overlay-close |
| screen-hash | 56 | 6-9 | popup close | index.html | click:#submit, navigate:/index.html?trap=none, click:#task-form, click:#overlay-close |
| screen-hash | 57 | 7-10 | popup close | cart.html | click:#add, key:Escape, click:#overlay-close, wait:None |
| screen-hash | 57 | 14-17 | other | index.html | click:#back, scroll:150, click:#task-form, scroll:-150 |
| screen-hash | 60 | 26-29 | popup close | wizard.html | click:#overlay-close, type:#user, key:Escape, key:Escape |
| screen-hash | 64 | 5-8 | other | form.html | type:#email, wait:None, select:#topic, wait:None |
| screen-hash | 82 | 20-23 | popup close | index.html | click:#back, wait:None, click:#overlay-close, key:Escape |
| screen-hash | 83 | 29-32 | other | form.html | type:#email, wait:None, select:#topic, scroll:150 |
| screen-hash | 84 | 10-13 | other | index.html | click:#pay, click:#back, navigate:/index.html?trap=none, click:#task-form |
| screen-hash | 84 | 34-37 | other | done.html | click:#finish, scroll:-150, click:#back, scroll:150 |
| screen-hash | 85 | 27-30 | repeat click | index.html | click:#submit, click:#back, click:#back, wait:None |
| screen-hash | 86 | 10-13 | other | done.html | click:#pay, scroll:150, click:#back, wait:None |
| per-button only (added by the combination) | 7 | 25-27 | typing | cart.html | type:#qty, click:#add, click:#checkout |
| per-button only (added by the combination) | 8 | 18-22 | other | shop.html | click:#back, click:#task-shop, navigate:/index.html?trap=none, scroll:150, click:#task-form |
| per-button only (added by the combination) | 9 | 12-15 | popup close | product.html | click:#item-green, click:#overlay-close, type:#qty, click:#add |
| per-button only (added by the combination) | 11 | 38-40 | repeat click | index.html | click:#submit, click:#back, click:#task-wizard |
| per-button only (added by the combination) | 18 | 17-21 | popup close | index.html | click:#back, click:#overlay-close, click:#task-shop, key:Escape, click:#item-green |
| per-button only (added by the combination) | 20 | 38-40 | other | index.html | click:#pay, click:#back, click:#task-wizard |
| per-button only (added by the combination) | 23 | 10-12 | typing | wizard.html | click:#task-wizard, click:#task-wizard, type:#user |
| per-button only (added by the combination) | 23 | 18-22 | popup close | index.html | click:#back, click:#overlay-close, click:#task-form, type:#name, navigate:/index.html?trap=none |
| per-button only (added by the combination) | 26 | 9-13 | popup close | shop.html | click:#back, click:#task-shop, click:#item-red, click:#overlay-close, type:#qty |
| per-button only (added by the combination) | 30 | 8-13 | popup close | done.html | click:#pay, click:#overlay-close, wait:None, click:#back, click:#task-form, type:#name |
| per-button only (added by the combination) | 32 | 13-17 | other | shop.html | click:#back, click:#task-shop, click:#item-green, type:#qty, click:#add |
| per-button only (added by the combination) | 34 | 7-9 | other | checkout.html | click:#add, click:#checkout, wait:None |
| per-button only (added by the combination) | 34 | 20-23 | repeat click | index.html | click:#back, click:#back, click:#task-form, wait:None |
| per-button only (added by the combination) | 34 | 30-32 | typing | form.html | type:#name, click:#overlay-close, type:#email |
| per-button only (added by the combination) | 36 | 16-21 | repeat click | done.html | click:#next2, click:#finish, click:#back, click:#task-form, type:#name, type:#email |
| per-button only (added by the combination) | 37 | 27-29 | other | index.html | click:#pay, click:#back, click:#task-wizard |
| per-button only (added by the combination) | 38 | 34-36 | other | index.html | click:#pay, click:#back, click:#task-wizard |
| per-button only (added by the combination) | 39 | 10-14 | other | shop.html | click:#back, click:#task-shop, scroll:-150, click:#item-green, type:#qty |
| per-button only (added by the combination) | 51 | 15-16 | other | checkout.html | click:#add, click:#checkout |
| per-button only (added by the combination) | 52 | 21-23 | other | index.html | click:#pay, click:#back, click:#task-wizard |
| per-button only (added by the combination) | 53 | 8-10 | other | index.html | click:#pay, click:#back, click:#task-shop |
| per-button only (added by the combination) | 59 | 15-17 | other | index.html | click:#pay, click:#back, navigate:/index.html?trap=none |
| per-button only (added by the combination) | 67 | 9-11 | popup close | done.html | click:#pay, click:#overlay-close, scroll:150 |
| per-button only (added by the combination) | 69 | 37-40 | repeat click | index.html | click:#back, click:#back, click:#task-shop, click:#item-blue |
| per-button only (added by the combination) | 70 | 34-39 | repeat click | shop.html | click:#back, click:#task-shop, click:#task-shop, click:#item-red, type:#qty, click:#add |
| per-button only (added by the combination) | 71 | 36-38 | other | index.html | click:#pay, click:#back, click:#task-form |
| per-button only (added by the combination) | 76 | 22-26 | typing | form.html | click:#task-form, click:#overlay-close, type:#name, type:#email, select:#topic |
| per-button only (added by the combination) | 80 | 37-40 | typing | form.html | click:#back, click:#task-form, type:#name, type:#email |
| per-button only (added by the combination) | 83 | 16-20 | other | shop.html | click:#back, click:#task-shop, click:#item-blue, type:#qty, click:#add |
| per-button only (added by the combination) | 85 | 30-32 | typing | wizard.html | wait:None, click:#task-wizard, type:#user |
| per-button only (added by the combination) | 86 | 7-10 | popup close | checkout.html | click:#overlay-close, click:#checkout, type:#addr, click:#pay |
| per-button only (added by the combination) | 87 | 30-34 | typing | form.html | click:#back, click:#task-form, type:#name, type:#email, select:#topic |
| per-button only (added by the combination) | 88 | 29-33 | typing | form.html | click:#back, click:#task-form, type:#name, wait:None, type:#email |
