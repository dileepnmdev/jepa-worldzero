import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agentsim"))
from stuck_detector import StuckDetector  # noqa: E402


def frame(seed: int, size: int = 64) -> np.ndarray:
    return np.random.default_rng(seed).integers(0, 256, (size, size, 3), dtype=np.uint8)


def run(det, frames, actions):
    det.reset()
    return [det.update(f, a) for f, a in zip(frames, actions)]


def test_changing_screen_and_varied_actions_never_alarm():
    acts = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}"} for i in range(9)]
    out = run(StuckDetector(), [frame(i) for i in range(10)], acts)
    assert not any(o["alarm"] for o in out)


def test_frozen_screen_alarms_after_three_unchanged_steps():
    frames = [frame(0)] + [frame(1)] * 5
    acts = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}"} for i in range(5)]
    out = run(StuckDetector(), frames, acts)
    assert [o["alarm"] for o in out] == [False, False, False, False, True, True]
    assert "screen unchanged" in out[-1]["reasons"]


def test_repeated_action_alarms_even_if_screen_changes():
    acts = [{"kind": "start"}] + [{"kind": "click", "sel": "#pay"}] * 3
    out = run(StuckDetector(), [frame(i) for i in range(4)], acts)
    assert out[-1]["alarm"] and "same action repeated" in out[-1]["reasons"]


def test_typing_repeated_is_not_an_alarm():
    acts = [{"kind": "start"}] + [{"kind": "type", "sel": "#q", "val": "a"}] * 3
    out = run(StuckDetector(), [frame(i) for i in range(4)], acts)
    assert not out[-1]["alarm"]


def test_per_button_rule_needs_warm_up_and_flags_weak_clicks():
    det = StuckDetector()
    base = frame(0)
    small = base.copy()
    small[:8, :8] = 255 - small[:8, :8]  # changes 1 of 64 patches
    # warm-up: clicking #go normally changes the whole screen
    warm = [([frame(10 + i), frame(20 + i)], [{"kind": "start"}, {"kind": "click", "sel": "#go"}]) for i in range(3)]
    assert det.warm_up(warm) == {"#go": 1.0}
    frames = [base, small, base, small]
    acts = [{"kind": "start"}, {"kind": "click", "sel": "#go"}, {"kind": "scroll", "val": 200}, {"kind": "click", "sel": "#go"}]
    out = run(det, frames, acts)
    assert out[-1]["alarm"] and any("clicks did nothing" in r for r in out[-1]["reasons"])
    assert not run(StuckDetector(), frames, acts)[-1]["alarm"]  # without warm-up the rule is off


def test_large_screenshots_are_resized():
    out = run(StuckDetector(), [frame(0, 512), frame(1, 512)], [{"kind": "start"}, {"kind": "wait"}])
    assert len(out) == 2 and 0 <= out[1]["effect"] <= 1


def test_warm_up_picks_a_mode_unless_fixed():
    warm = [([frame(10 + i), frame(20 + i), frame(30 + i)], [{"kind": "start"}, {"kind": "click", "sel": "#go"},
             {"kind": "click", "sel": "#go"}]) for i in range(3)]
    auto = StuckDetector()
    auto.warm_up(warm)
    assert auto.mode in StuckDetector.MODES and set(auto.warm_up_alarms) == set(StuckDetector.MODES)
    fixed = StuckDetector(mode="new")
    fixed.warm_up(warm)
    assert fixed.mode == "new" and fixed.warm_up_alarms == {}


def test_masked_mode_ignores_an_always_moving_corner():
    def session(seed):
        rng = np.random.default_rng(seed)
        base = rng.integers(0, 256, (64, 64, 3), dtype=np.uint8)
        frames, acts = [], [{"kind": "start"}]
        for t in range(6):
            f = base.copy()
            f[:8, :32] = rng.integers(0, 256, (8, 32, 3), dtype=np.uint8)  # animated banner: 4 of 64 patches, every step
            frames.append(f)
            if t:
                acts.append({"kind": "wait"})
        return frames, acts
    det = StuckDetector(mode="masked")
    det.warm_up([session(s) for s in range(4)])
    assert (~det.keep).sum() == 4 and not det.keep[0, :4].any()


def test_destination_rule_flags_clicks_that_land_somewhere_new():
    dest = frame(100)
    warm = [([frame(10 + i), dest], [{"kind": "start"}, {"kind": "click", "sel": "#next"}]) for i in range(4)]
    det = StuckDetector(destination=True)
    det.warm_up(warm)
    assert set(det.dest_known) == {"#next"} and det.dest_T == 0.0
    acts = [{"kind": "start"}, {"kind": "click", "sel": "#next"}, {"kind": "scroll", "val": 200}, {"kind": "click", "sel": "#next"}]
    out = run(det, [frame(0), frame(1), frame(2), frame(3)], acts)
    assert out[-1]["alarm"] and any("did not lead anywhere expected" in r for r in out[-1]["reasons"])
    ok = run(det, [frame(0), dest, frame(2), dest], acts)
    assert not any("did not lead anywhere expected" in r for o in ok for r in o["reasons"])
    plain = StuckDetector(destination=False)
    plain.warm_up(warm)
    assert not any("did not lead" in r for o in run(plain, [frame(0), frame(1), frame(2), frame(3)], acts) for r in o["reasons"])


def test_destination_misses_on_different_buttons_need_option():
    da, db = frame(100), frame(101)
    warm = [([frame(10 + i), da, db], [{"kind": "start"}, {"kind": "click", "sel": "#a"}, {"kind": "click", "sel": "#b"}])
            for i in range(4)]
    acts = [{"kind": "start"}, {"kind": "click", "sel": "#a"}, {"kind": "click", "sel": "#b"}]
    frames = [frame(0), frame(1), frame(2)]
    same = StuckDetector(destination=True)
    same.warm_up(warm)
    assert not any("did not lead" in r for o in run(same, frames, acts) for r in o["reasons"])
    anyb = StuckDetector(destination=True, dest_same_button=False)
    anyb.warm_up(warm)
    assert any("did not lead" in r for r in run(anyb, frames, acts)[-1]["reasons"])


def test_fine_cells_see_small_in_place_changes_but_ignore_the_clock():
    # 512x512 screens; each step a small counter (16x16 px) changes and a "clock" corner changes every step
    base = np.full((512, 512, 3), 230, np.uint8)

    def screen(t, counter=True):
        f = base.copy()
        f[:16, -64:] = (t * 37) % 256                 # clock: changes every step
        if counter:
            f[300:316, 200:216] = 0 if t % 2 else 255  # small counter
        return f

    warm = [([screen(t, counter=False) for t in range(8)], [{"kind": "start"}] + [{"kind": "wait"}] * 7) for _ in range(3)]
    acts = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}"} for i in range(5)]
    shipped, fine = StuckDetector(destination=False, fine_cells=False), StuckDetector(destination=False)
    for d in (shipped, fine):
        d.warm_up(warm)
    changing = [screen(t) for t in range(6)]
    assert any(o["alarm"] for o in run(shipped, changing, acts))          # too small for the 64x64 hash
    assert not any(o["alarm"] for o in run(fine, changing, acts))
    frozen = [screen(0)] + [screen(1)] * 5
    frozen = [f.copy() for f in frozen]
    for t, f in enumerate(frozen):
        f[:16, -64:] = (t * 37) % 256                 # only the clock moves: still "unchanged"
    assert "screen unchanged" in run(fine, frozen, acts)[-1]["reasons"]


def test_intent_rule_needs_intents_and_fires_on_a_held_goal():
    frames = [frame(i) for i in range(12)]
    acts = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}", "intent": f"step {i // 2}"} for i in range(11)]
    warm = [(frames, acts)] * 3                       # normal use: each intent held for 2 steps
    det = StuckDetector(destination=False, intent=True)
    det.warm_up(warm)
    assert det.intent_K == 4
    stuck = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}", "intent": "Apply the  filter"} for i in range(11)]
    out = run(det, frames, stuck)
    assert not out[3]["alarm"] and "same goal for many steps" in out[4]["reasons"]
    no_intent = [{k: v for k, v in a.items() if k != "intent"} for a in stuck]
    assert not any(o["alarm"] for o in run(det, frames, no_intent))
    plain = StuckDetector(destination=False, intent=True)
    plain.warm_up([(frames, [{k: v for k, v in a.items() if k != "intent"} for a in acts])] * 3)
    assert plain.intent_K is None


def test_word_overlap_intent_match_treats_retries_as_the_same_goal():
    from stuck_detector import norm_intent, same_intent, intent_mask
    a, b = norm_intent("apply the filter", "jaccard"), norm_intent("try again: apply the filter", "jaccard")
    assert same_intent(a, b, "jaccard") and not same_intent(norm_intent("apply the filter"), norm_intent("try again: apply the filter"))
    assert not same_intent(norm_intent("open the orders page", "jaccard"), norm_intent("sort by price", "jaccard"), "jaccard")
    acts = [{"intent": t} for t in ["apply the filter", "apply the filter again", "retry: apply the filter", "apply the filter (another way)"]]
    assert intent_mask(acts, 4, "jaccard")[-1] and not intent_mask(acts, 4)[-1]


def test_letter_group_match_is_a_superset_of_word_overlap():
    from stuck_detector import norm_intent, same_intent
    n = lambda t: norm_intent(t, "jaccard_tri")
    assert same_intent(n("apply the filter"), n("try again: apply the filter"), "jaccard_tri")
    assert same_intent(n("sort products by price"), n("sort product by prices"), "jaccard_tri")
    assert not same_intent(n("sort products by price"), n("run the query select * from staff"), "jaccard_tri")
