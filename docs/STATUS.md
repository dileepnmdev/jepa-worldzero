# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~09:55 UTC (continuous run 4).*

**Honest headline:** the decisive test failed for our current small model. Trained on one
practice website and tested on a second one it had never seen, it no longer understands the
pages at all. Its guesses about the next screen are worse than "nothing will change", and it
catches only about 1 in 10 of the tricky stuck cases.

**What does work on a new website:** the simplest check, "the screen stopped changing", catches
about two-thirds of the tricky cases with no training at all. The "have I seen this screen?"
check fails on a new website, as expected.

**What this means:** a small model trained from scratch on one website is not a product. The
idea can still work, but only with a model that already understands screens in general (a
pretrained model such as V-JEPA 2) and training on many different websites.

**What's next:** (1) try a pretrained image model that runs on this computer, if one can be
downloaded without signing up; (2) build several more practice websites to train on.

**Problems for the owner:** if no pretrained model can be downloaded here, the next real step
is the V-JEPA 2 test on free Google Colab, which needs you to open it once. The runs will say so
in this file if that happens.
