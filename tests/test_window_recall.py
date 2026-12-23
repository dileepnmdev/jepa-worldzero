import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agentsim"))

from window_recall import bucket  # noqa: E402


def test_bucket_edges():
    assert [bucket(n) for n in (1, 2, 3, 4, 5, 40)] == ["1-2", "1-2", "3-4", "3-4", "5+", "5+"]


def test_grey_hist_sums_to_one_and_separates_dark_from_light():
    import numpy as np
    from stuck_detector import grey_hist
    light, dark = np.full((64, 64, 3), 240, np.uint8), np.full((64, 64, 3), 20, np.uint8)
    assert abs(grey_hist(light).sum() - 1) < 1e-9
    assert np.abs(grey_hist(light) - grey_hist(dark)).sum() == 2.0


def test_look_session_turns_rule4_off_only_for_a_different_look():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(0)
    light = lambda: rng.integers(200, 256, (64, 64, 3)).astype(np.uint8)  # noqa: E731
    dark = lambda: rng.integers(0, 50, (64, 64, 3)).astype(np.uint8)  # noqa: E731
    acts = [{"kind": "click", "sel": "a"}] * 6
    det = StuckDetector()
    det.warm_up([([light() for _ in range(6)], acts) for _ in range(4)])
    for make, off in ((light, False), (dark, True)):
        det.reset()
        for a in acts[:4]:
            det.update(make(), a)
        assert det.look_off is off


def test_look_layout_notices_a_moved_layout_with_the_same_brightness():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(1)

    def page(shift):   # dark bars on a light page; shift moves them, brightness make-up stays the same
        img = np.full((64, 64, 3), 230, np.uint8)
        for y in range(4, 64, 16):
            img[(y + shift) % 64:(y + shift) % 64 + 4] = 40
        return np.clip(img.astype(int) + rng.integers(-3, 4, img.shape), 0, 255).astype(np.uint8)
    acts = [{"kind": "click", "sel": "a"}] * 6
    det = StuckDetector()
    det.warm_up([([page(0) for _ in range(6)], acts) for _ in range(4)])
    for shift, off in ((0, False), (8, True)):
        det.reset()
        for a in acts[:4]:
            det.update(page(shift), a)
        assert det.look_off is off


def test_start_grace_only_covers_waiting_before_the_first_real_action():
    import numpy as np
    from stuck_detector import StuckDetector
    img = np.full((64, 64, 3), 200, np.uint8)
    warm = [([img] * 6, [{"kind": "start"}] + [{"kind": "click", "sel": "a"}] * 5)] * 4
    det = StuckDetector()
    det.warm_up(warm)

    def alarms(kinds):
        det.reset()
        out = []
        for k in kinds:
            r = det.update(img, {"kind": k, "sel": "a"} if k == "click" else {"kind": k})
            out.append("screen unchanged" in r.get("reasons", []))
        return out
    at_start = alarms(["start", "wait", "wait", "wait", "wait"])
    assert not any(at_start)                     # 4 idle steps at the start: no "screen unchanged"
    later = alarms(["start", "click", "wait", "wait", "wait", "wait"])
    assert any(later)                            # the same pause after a real action still alarms


def test_dest_selfcheck_switches_rule4_off_when_destinations_drift():
    import numpy as np
    from stuck_detector import StuckDetector

    def session(shift):   # the button leads to one of two pages; with shift, the pages' layout has moved
        frames, acts = [np.full((64, 64, 3), 200, np.uint8)], [{"kind": "start"}]
        for k in range(8):
            img = np.full((64, 64, 3), 200, np.uint8)
            y = (k % 2) * 32
            img[y:y + 8] = 40
            if shift:
                img[:, :32] = 255 - img[:, :32]
            frames.append(img)
            acts.append({"kind": "click", "sel": "a"})
        return frames, acts
    det = StuckDetector()
    det.warm_up([session(False) for _ in range(30)])
    assert det.destination and det.selfcheck_share <= 0.10
    det = StuckDetector()
    det.warm_up([session(i >= 15) for i in range(30)])   # pages changed half-way through warm-up
    assert not det.destination and det.selfcheck_share > 0.10


def test_unknown_typ_judges_never_warmed_up_buttons():
    import numpy as np
    from stuck_detector import StuckDetector
    a, b = np.full((64, 64, 3), 200, np.uint8), np.full((64, 64, 3), 40, np.uint8)
    warm = [([a, b, a, b, a, b], [{"kind": "start"}] + [{"kind": "click", "sel": "a"}] * 5)] * 4   # "a" changes the screen

    def did_nothing(**kw):
        det = StuckDetector(**kw)
        det.warm_up(warm)
        det.reset()
        out = [det.update(a, {"kind": "start"})]
        out += [det.update(a, {"kind": "click", "sel": "new-button"}) for _ in range(3)]   # never seen in warm-up, no effect
        return any(r.startswith("clicks did nothing") for o in out for r in o["reasons"])
    assert did_nothing()                          # default (run 112): judged against the median known button
    assert not did_nothing(unknown_typ=False)     # before: unknown buttons were never counted


def test_quiet_keys_wait_longer_after_normally_quiet_actions():
    import numpy as np
    from stuck_detector import StuckDetector
    a, b = np.full((64, 64, 3), 200, np.uint8), np.full((64, 64, 3), 40, np.uint8)
    sel = {"kind": "select", "sel": "sort-by", "val": "name"}
    # warm-up: picking in the sort box never changes the screen; the click does
    warm = [([a, b, b, b, a, a, a], [{"kind": "start"}, {"kind": "click", "sel": "go"}, sel, sel,
                                      {"kind": "click", "sel": "go"}, sel, sel])] * 4

    def first_alarm(steps, **kw):
        det = StuckDetector(destination=False, **kw)
        det.warm_up(warm)
        det.reset()
        det.update(a, {"kind": "start"})
        det.update(b, {"kind": "click", "sel": "go"})
        for i, act in enumerate(steps):
            if "screen unchanged" in det.update(b, act)["reasons"]:
                return i + 1
        return None
    assert first_alarm([sel] * 6) == 5                      # default (run 114): 5 unchanged steps after quiet actions
    assert first_alarm([sel] * 6, quiet_keys=False) == 3    # before: 3
    assert first_alarm([{"kind": "wait"}] * 6) == 3         # waits alone do not qualify


def test_same_return_reload_back_to_the_same_screen_counts_as_unchanged():
    import numpy as np
    from stuck_detector import StuckDetector
    a, b = np.full((64, 64, 3), 40, np.uint8), np.full((64, 64, 3), 40, np.uint8)
    a[:32] = 200                                 # two different pages: top half bright vs left half bright
    b[:, :32] = 200
    b2 = b.copy()
    b2[40:48, 40:48] = 200                       # the same page with a small part redrawn (e.g. a spinner after reload)
    reload_ = {"kind": "key", "sel": "reload"}
    warm = [([a, b, a, b, a, b], [{"kind": "start"}, {"kind": "click", "sel": "go"}, reload_,
                                   {"kind": "click", "sel": "go"}, reload_, {"kind": "click", "sel": "go"}])] * 4

    def first_alarm(**kw):
        det = StuckDetector(**kw)
        det.warm_up(warm)                         # warm-up reloads lead elsewhere: reload is not "normally the same"
        det.dest_T = 40.0                         # tolerance for "the same place" (learned from warm-up in real use)
        det.reset()
        det.update(a, {"kind": "start"})
        det.update(b, {"kind": "click", "sel": "go"})
        for i, img in enumerate([b2, b, b2, b, b2, b]):   # popup: every reload comes back to (almost) the same screen
            if "screen unchanged" in det.update(img, reload_)["reasons"]:
                return i + 1
        return None
    assert first_alarm() == 3                     # default (run 118)
    assert first_alarm(same_return=False) is None # before: each reload looked like a change


def test_return_fallback_used_only_when_dest_T_is_zero():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(0)
    pages = [rng.integers(0, 255, (64, 64, 3)).astype(np.uint8) for _ in range(3)]
    reload_ = {"kind": "key", "sel": "reload"}
    # warm-up: every reload lands on a different page; no click repeats, so rule 4 learns no tolerance (dest_T = 0)
    frames, acts = [pages[0]], [{"kind": "start"}]
    for k in range(1, 7):
        frames.append(pages[k % 3])
        acts.append(reload_)
    det = StuckDetector()
    det.warm_up([(frames, acts)] * 5)
    assert det.dest_T == 0 and det.return_T is not None and det.return_T > 0
    assert StuckDetector(return_fallback=False).return_T is None


def test_dest_gate_learns_only_from_quiet_sessions():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(1)
    home, page = rng.integers(0, 255, (64, 64, 3)).astype(np.uint8), rng.integers(0, 255, (64, 64, 3)).astype(np.uint8)
    go = {"kind": "click", "sel": "go"}
    warm = [([home, page, home, page, home, page], [{"kind": "start"}, go, {"kind": "click", "sel": "back"}, go,
                                                     {"kind": "click", "sel": "back"}, go])] * 6
    det = StuckDetector(dest_selfcheck=False)
    det.warm_up(warm)
    assert det.s["dest_gate"] and det.s["gate_quiet"]
    det.reset()
    det.update(home, {"kind": "start"})
    for _ in range(12):                       # a session with alarms: "go" keeps landing somewhere new
        det.update(rng.integers(0, 255, (64, 64, 3)).astype(np.uint8), go)
    det.reset()                               # it raised alarms, so it must not feed the gate
    assert not det.gate_hist.get("go")
