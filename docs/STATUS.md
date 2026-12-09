# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~09:20 UTC (continuous run 16).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** found out why zooming the page to 125% broke the plain "screen stopped changing"
check. Our practice site's pages are short and fit inside the window, so when the stuck test
robot scrolled, nothing moved and it looked frozen, which made it easy to catch. Zoomed in, the
pages are taller than the window, scrolling really moves the screen, and the check misses many
stuck cases.

**What that means:** our earlier tests made the simple check look better than it is, because
real websites are usually taller than the window. Future tests will use taller pages.

**Overall picture:** simple rules are still the best detectors in our tests, but they look more
fragile now. Our AI world model doesn't beat them yet, and the test that could change that (a
pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** a less scripted test agent, recorded with taller pages.
