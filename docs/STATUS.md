# Status (plain English)

*Updated by every research run. Last update: 2026-12-08 ~14:15 UTC (continuous run 6).*

**Where things stand:** on a website it has never seen, the best stuck detector is still the
simplest one, "the screen stopped changing", which catches about two-thirds of the tricky cases.

**This run:** built 3 more practice websites with different layouts and trained our small model on
4 websites instead of 1. It helped only a little: on the unseen website it now catches about 1 in 4
tricky cases (was 1 in 10), still far behind the simple check. Our model needs to start from
something that already understands screens in general; training a tiny model from scratch on a
few hand-made sites is not enough.

**Needs you (unblocks the most important next step):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free, and it lets the runs test a
   pretrained model that already understands screens.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Meanwhile the loop keeps working on:** making the simple check smarter (ignoring clocks and
moving banners), and the "did the page react to the click?" idea.
