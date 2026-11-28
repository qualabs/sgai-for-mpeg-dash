#!/usr/bin/env python3
"""Tests for the behaviour battery's harness (phase 11, T-09), without
Chromium: the session clock (bin/players/adapters/sgai-clock.js, run under
node), its mapping in the comparison, the attribution of a document served
twice at one URL, the selection as ordered sequences, which `aps` answers are
document requests, which fixture answers each document request when several
share a URL (per class, per variant, the n-th request), which URLs the runner fetches from the content server, a
fixture kept beside its vector, the UTC time a live entry is joined at, the
capabilities a job discloses, and the content server's silence when a Player
drops a connection.

None of them runs the battery (ADR 0087): no `run`, `drive` or `main` of
conformance.behaviour, no runner. The clock tests need node (skipped, saying
so, without it).

Run: python3 bin/test_behaviour_harness.py   (re-runs itself under uv for
PyYAML; a few seconds)
"""
import contextlib
import copy
import io
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent
ROOT = BIN.parent
sys.path.insert(0, str(BIN))

if __name__ == "__main__":
    from conformance.deps import ensure_yaml
    ensure_yaml(os.path.abspath(__file__), sys.argv[1:])

from conformance import behaviour, players  # noqa: E402
from conformance.behaviour_compare import (Fixtures, Observed, attribute, compare_presentation,  # noqa: E402
                                           compare_selection, normalise, session_map)
from conformance.model import Outcome  # noqa: E402

CLOCK_JS = BIN / "players" / "adapters" / "sgai-clock.js"
ROUTING_JS = BIN / "players" / "routing.mjs"
SOURCE = ROOT / "spec-source"
T0 = 1_700_000_000_000


# --------------------------------------------------------------------------- the clock, in node

def run_clock(mode: str, ticks: list) -> list:
    """Feeds `ticks` ([wall ms, state]) to a SessionClock started at the
    first; returns the session time after each."""
    return run_clock_holds(mode, ticks)[0]


def run_clock_holds(mode: str, ticks: list) -> tuple:
    """run_clock, and the clock's `holds` at the end."""
    # run as the page runs it: a classic script that sets SGAI_CLOCK on the global
    script = (f"require('vm').runInThisContext(require('fs').readFileSync({json.dumps(str(CLOCK_JS))}, 'utf8'));"
              "const C = globalThis.SGAI_CLOCK;"
              "const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
              "const c = new C.SessionClock(inp.mode);"
              "c.start(inp.ticks[0][0], inp.ticks[0][1]);"
              "const out = [0];"
              "for (const [w, s] of inp.ticks.slice(1)) out.push(c.tick(w, s));"
              "process.stdout.write(JSON.stringify({out, holds: c.holds}));")
    p = subprocess.run(["node", "-e", script], input=json.dumps({"mode": mode, "ticks": ticks}),
                       capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise AssertionError(p.stderr)
    res = json.loads(p.stdout)
    return [round(x, 6) for x in res["out"]], res["holds"]


def vid(role, t, shown=True, paused=False, rate=1, id_=None, seeks=0):
    return {"id": id_ or (1 if role == "primary" else 2), "role": role, "shown": shown, "paused": paused,
            "time": t, "rate": rate, "seeks": seeks}


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Clock(unittest.TestCase):
    def test_primary_at_half_speed(self):
        # 1 s of wall per 0.5 s of media: the clock follows the media.
        ticks = [[1000 + i * 1000, {"viewerPaused": False, "videos": [vid("primary", i * 0.5)]}] for i in range(5)]
        self.assertEqual(run_clock("presentation", ticks), [0, 500, 1000, 1500, 2000])
        self.assertEqual(run_clock("wall", ticks), [0, 1000, 2000, 3000, 4000])

    def test_stall_stands_still(self):
        ticks = [[0, {"videos": [vid("primary", 3.0)]}], [400, {"videos": [vid("primary", 3.0)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 0])

    def test_viewer_pause_is_wall(self):
        # a pause: the primary is paused and stands still; the clock runs on wall
        ticks = [[0, {"viewerPaused": False, "videos": [vid("primary", 2.0)]}],
                 [100, {"viewerPaused": True, "videos": [vid("primary", 2.05, paused=True)]}],
                 [3100, {"viewerPaused": True, "videos": [vid("primary", 2.05, paused=True)]}],
                 [3600, {"viewerPaused": False, "videos": [vid("primary", 2.30)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 100, 3100, 3350])

    def test_viewer_pause_with_a_playing_video_is_wall(self):
        # a pause ad that is a video, playing at half speed over the hidden
        # primary: the viewer has paused, so wall time, not the ad's media time
        state = lambda t: {"viewerPaused": True, "videos": [vid("primary", 2, shown=False, paused=True),  # noqa: E731
                                                            vid("ad", t)]}
        ticks = [[0, state(0)], [1000, state(0.5)], [2000, state(1.0)]]
        self.assertEqual(run_clock("presentation", ticks), [0, 1000, 2000])

    def test_linear_ad_drives_while_primary_hidden(self):
        # the primary hidden (and still advancing underneath, as a replacement
        # may): the ad's media time drives, not the primary's
        ticks = [[0, {"videos": [vid("primary", 10, shown=False), vid("ad", 0)]}],
                 [1000, {"videos": [vid("primary", 11, shown=False), vid("ad", 0.4)]}],
                 [2000, {"videos": [vid("primary", 12, shown=False), vid("ad", 0.9)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 400, 900])

    def test_overlay_video_does_not_drive(self):
        # an overlay <video> over a playing primary: the primary drives
        ticks = [[0, {"videos": [vid("primary", 5), vid("ad", 0)]}],
                 [1000, {"videos": [vid("primary", 5.5), vid("ad", 0.9)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 500])

    def test_image_takeover_is_wall(self):
        ticks = [[0, {"videos": [vid("primary", 5, shown=False)]}],
                 [700, {"videos": [vid("primary", 5, shown=False)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 700])

    def test_jump_counts_nothing(self):
        # a seek forward (counted by `seeks`) and one that is not counted but
        # is larger than the wall time allows: neither is presentation
        ticks = [[0, {"videos": [vid("primary", 2)]}],
                 [100, {"videos": [vid("primary", 40, seeks=1)]}],
                 [200, {"videos": [vid("primary", 40.1, seeks=1)]}],
                 [300, {"videos": [vid("primary", 90, seeks=1)]}],
                 [400, {"videos": [vid("primary", 89.0, seeks=1)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 0, 100, 100, 100])

    def test_small_seek_counts_nothing(self):
        # a seek of 250 ms in 100 ms is within the bound: only the seek
        # counter tells it from playback
        ticks = [[0, {"videos": [vid("primary", 2)]}], [100, {"videos": [vid("primary", 2.25, seeks=1)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 0])
        ticks[1][1]["videos"][0]["seeks"] = 0
        self.assertEqual(run_clock("presentation", ticks), [0, 250])

    def test_jump_threshold(self):
        # exactly at the bound (1.5 x 100 + 200 = 350 ms) counts; past it, not
        at = [[0, {"videos": [vid("primary", 0)]}], [100, {"videos": [vid("primary", 0.35)]}]]
        past = [[0, {"videos": [vid("primary", 0)]}], [100, {"videos": [vid("primary", 0.3501)]}]]
        self.assertEqual(run_clock("presentation", at)[1], 350)
        self.assertEqual(run_clock("presentation", past)[1], 0)

    def test_resume_jump_is_not_presentation(self):
        # Chromium after play(): currentTime 60 ms ahead 2 ms after the
        # resume (T-09 runs: 40-70 ms in 2-6 ms, at almost every resume)
        p = lambda t, paused=False: {"viewerPaused": paused, "videos": [vid("primary", t, paused=paused)]}  # noqa: E731
        ticks = [[0, p(3.0)], [100, p(3.0, True)], [3100, p(3.0, True)], [3102, p(3.0)], [3104, p(3.060)],
                 [3204, p(3.160)], [3304, p(3.260)]]
        # the resume tick reads the old time (0); the 60 ms jump counts the 2 ms of wall
        self.assertEqual(run_clock("presentation", ticks), [0, 100, 3100, 3100, 3102, 3202, 3302])

    def test_settle_window_edge(self):
        # within SETTLE_MS (100) of the switch the cap holds, past it media counts
        p = lambda t, paused=False: {"viewerPaused": paused, "videos": [vid("primary", t, paused=paused)]}  # noqa: E731
        ticks = [[0, p(1.0, True)], [10, p(1.0)], [110, p(1.150)], [111, p(1.170)]]
        self.assertEqual(run_clock("presentation", ticks), [0, 0, 100, 120])

    def test_rate(self):
        ticks = [[0, {"videos": [vid("primary", 0, rate=2)]}], [1000, {"videos": [vid("primary", 2, rate=2)]}]]
        self.assertEqual(run_clock("presentation", ticks), [0, 1000])

    def test_no_videos(self):
        self.assertEqual(run_clock("presentation", [[0, {}], [250, {}]]), [0, 250])


# a linear ad (id 2) ends, the primary (id 1) is sought to RT = 20 s and shows
# its first frame later; `surfaces` counts what is shown in place of the content
def ad_on(t, nxt=None):
    vs = [vid("primary", 20, shown=False, seeks=1), vid("ad", t)]
    return {"videos": vs + ([vid("ad", 0, shown=False, id_=3)] if nxt else []), "surfaces": 1}


def blank(paused=False, nxt=False):
    vs = [vid("primary", 20, shown=False, seeks=1), vid("ad", 1.0, shown=False, paused=True)]
    return {"viewerPaused": paused, "videos": vs + ([vid("ad", 0, shown=False, id_=3)] if nxt else []),
            "surfaces": 0}


def primary_on(t):
    return {"videos": [vid("primary", t, seeks=1)], "surfaces": 1}


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class TransitionHold(unittest.TestCase):
    def test_no_gap_holds_nothing(self):
        out, holds = run_clock_holds("presentation", [[0, ad_on(0)], [1000, ad_on(1.0)], [1100, primary_on(20.1)],
                                                      [1200, primary_on(20.2)]])
        self.assertEqual((out, holds), ([0, 1000, 1100, 1200], []))

    def test_exactly_the_bound_is_held(self):
        out, holds = run_clock_holds("presentation", [[0, ad_on(0)], [1000, ad_on(1.0)], [1500, blank()],
                                                      [2000, blank()], [2100, primary_on(20.1)],
                                                      [2200, primary_on(20.2)]])
        self.assertEqual(out, [0, 1000, 1000, 1000, 1100, 1200])
        self.assertEqual(holds, [[1000, 1000, 1000, 1000]])

    def test_past_the_bound_runs_on_wall(self):
        out, holds = run_clock_holds("presentation", [[0, ad_on(0)], [1000, ad_on(1.0)], [1500, blank()],
                                                      [2001, blank()], [2101, primary_on(20.1)]])
        self.assertEqual(out, [0, 1000, 1000, 1001, 1101])
        self.assertEqual(holds, [[1000, 1000, 1000, 1001]])
        # a long blank: everything past 1000 ms is late on the clock
        out, _ = run_clock_holds("presentation", [[0, ad_on(0)], [1000, ad_on(1.0)], [3500, blank()],
                                                  [3600, primary_on(20.1)]])
        self.assertEqual(out, [0, 1000, 2500, 2600])

    def test_two_transitions_each_have_their_bound(self):
        ticks = [[0, ad_on(0, nxt=True)], [1000, ad_on(1.0, nxt=True)], [1800, blank(nxt=True)],
                 [1900, {"videos": [vid("primary", 20, shown=False, seeks=1), vid("ad", 0.1, id_=3)],
                         "surfaces": 1}],
                 [2800, {"videos": [vid("primary", 20, shown=False, seeks=1), vid("ad", 1.0, id_=3)],
                         "surfaces": 1}],
                 [3600, {"videos": [vid("primary", 20, shown=False, seeks=1),
                                    vid("ad", 1.0, shown=False, paused=True, id_=3)], "surfaces": 0}],
                 [3700, primary_on(20.1)]]
        out, holds = run_clock_holds("presentation", ticks)
        self.assertEqual(out, [0, 1000, 1000, 1100, 2000, 2000, 2100])
        self.assertEqual(holds, [[1000, 1000, 800, 800], [2800, 2000, 800, 800]])

    def test_viewer_pause_in_a_transition_is_wall(self):
        ticks = [[0, ad_on(0)], [1000, ad_on(1.0)], [1400, blank()], [2400, blank(paused=True)],
                 [3000, blank()], [3100, primary_on(20.1)]]
        out, holds = run_clock_holds("presentation", ticks)
        self.assertEqual(out, [0, 1000, 1000, 2000, 2000, 2100])
        self.assertEqual(holds, [[1000, 1000, 400, 400], [2400, 2000, 600, 600]])

    def test_something_shown_is_not_a_transition(self):
        # an image takeover (a surface, no video) and the content held by the Player
        img = {"videos": [vid("primary", 5, shown=False)], "surfaces": 1}
        held = {"videos": [vid("primary", 5, paused=True)], "surfaces": 1}
        for st in (img, held):
            self.assertEqual(run_clock_holds("presentation", [[0, st], [700, st]]), ([0, 700], []))

    def test_the_longest_hold_is_a_note(self):
        obs = {"clock": {"holds": [[1000, 900, 300, 300], [5000, 4800, 1000, 1450], [9000, 8700, 50, 50]]}}
        self.assertEqual(behaviour.longest_hold(obs),
                         "longest transition hold: 1450 ms with nothing on screen at session 4800 ms, "
                         "1000 ms held (3 transition(s))")
        for none in (None, {}, {"clock": None}, {"clock": {"holds": []}}):
            self.assertIsNone(behaviour.longest_hold(none))

    def test_wall_mode_never_holds(self):
        out, holds = run_clock_holds("wall", [[0, ad_on(0)], [1000, ad_on(1.0)], [1500, blank()], [2000, blank()]])
        self.assertEqual((out, holds), ([0, 1000, 1500, 2000], []))


def seeking(visible=True, paused=False, t=45.0):
    """The primary left in place by the Player with no frame to show (a
    seek): not shown, but displayed (`visible`) unless the Player hid it."""
    v = vid("primary", t, shown=False, paused=paused, seeks=1)
    if visible is not None:
        v["visible"] = visible
    return {"videos": [v], "surfaces": 0}


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class SeekStall(unittest.TestCase):
    """A viewer's seek inside the primary: Chromium shows no frame until the
    primary lands, and no presentation ended, so it is a stall (the clock
    stands still, with no bound), not a transition (held at most 1000 ms)."""
    PLAY = [[0, primary_on(44.0)], [1000, primary_on(45.0)]]

    def test_a_seek_blank_after_the_primary_stands_still(self):
        out, holds = run_clock_holds("presentation", self.PLAY + [[1100, seeking()], [2400, seeking()],
                                                                  [2500, primary_on(590.0)],
                                                                  [2600, {"videos": [vid("primary", 590.1, seeks=1)],
                                                                          "surfaces": 1}]])
        self.assertEqual(out, [0, 1000, 1000, 1000, 1000, 1100])
        self.assertEqual(holds, [])

    def test_a_long_seek_is_still_a_stall(self):
        out, _ = run_clock_holds("presentation", self.PLAY + [[1100, seeking()], [6000, seeking()]])
        self.assertEqual(out, [0, 1000, 1000, 1000])

    def test_the_primary_hidden_by_the_player_is_a_transition(self):
        out, holds = run_clock_holds("presentation", self.PLAY + [[1100, seeking(visible=False)],
                                                                  [2400, seeking(visible=False)]])
        self.assertEqual(out, [0, 1000, 1000, 1400])
        self.assertEqual(holds, [[1000, 1000, 1000, 1400]])

    def test_after_a_linear_ad_it_is_a_transition(self):
        # UC-02's return to the primary at RT: a presentation ended (the ad)
        out, holds = run_clock_holds("presentation", [[0, ad_on(0)], [1000, ad_on(1.0)], [1500, seeking(t=20)],
                                                      [2300, seeking(t=20)]])
        self.assertEqual(out, [0, 1000, 1000, 1300])
        self.assertEqual(holds, [[1000, 1000, 1000, 1300]])

    def test_a_paused_primary_is_not_a_stall(self):
        out, _ = run_clock_holds("presentation", self.PLAY + [[1100, seeking(paused=True)],
                                                              [2400, seeking(paused=True)]])
        self.assertEqual(out, [0, 1000, 1000, 1400])

    def test_unknown_visibility_is_never_a_stall(self):
        # a record of a page that does not report `visible`: as before
        out, _ = run_clock_holds("presentation", self.PLAY + [[1100, seeking(visible=None)],
                                                              [2400, seeking(visible=None)]])
        self.assertEqual(out, [0, 1000, 1000, 1400])

    def test_after_the_primary_held_by_the_player_it_is_a_transition(self):
        held = {"videos": [vid("primary", 45.0, paused=True)], "surfaces": 1}
        out, _ = run_clock_holds("presentation", self.PLAY + [[1500, held], [1600, seeking()],
                                                              [2900, seeking()]])
        self.assertEqual(out, [0, 1000, 1500, 1500, 1900])

    def test_a_viewer_pause_keeps_what_was_presented(self):
        # pause, seek while paused, resume: the primary was what was presented
        paused = {"viewerPaused": True, "videos": [vid("primary", 45.0, paused=True)], "surfaces": 1}
        out, _ = run_clock_holds("presentation", self.PLAY + [[1500, paused], [2000, paused], [2100, seeking()],
                                                              [4000, seeking()]])
        self.assertEqual(out, [0, 1000, 1500, 2000, 2000, 2000])


# --------------------------------------------------------------------------- an `aps` delay, on the session clock

def run_elapsed(ticks: list | None, queries: list) -> list:
    """A SessionClock fed `ticks` ([wall ms, state], the first starts it; None:
    never started), then elapsedSince(clock, t, now) for each [t, now] of
    `queries` (`now` is the wall time of the last tick when the clock runs),
    and clock.at(t) for each `t`."""
    script = (f"require('vm').runInThisContext(require('fs').readFileSync({json.dumps(str(CLOCK_JS))}, 'utf8'));"
              "const C = globalThis.SGAI_CLOCK;"
              "const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
              "const c = new C.SessionClock('presentation');"
              "if (inp.ticks) { c.start(inp.ticks[0][0], inp.ticks[0][1]);"
              "  for (const [w, s] of inp.ticks.slice(1)) c.tick(w, s); }"
              "process.stdout.write(JSON.stringify(inp.queries.map(([t, now]) =>"
              "  [C.elapsedSince(c, t, now), c.at(t)])));")
    p = subprocess.run(["node", "-e", script], input=json.dumps({"ticks": ticks, "queries": queries}),
                       capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise AssertionError(p.stderr)
    return [[None if x is None else round(x, 6) for x in r] for r in json.loads(p.stdout)]


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class SessionDelay(unittest.TestCase):
    """An `aps` entry's `delay` is how long after the request the answer
    starts, on the session clock (spec-source/scenarios/README.md, "Times"):
    the runner answers once elapsedSince(request) reaches it. On a page that
    plays at half speed, 1000 ms of session take 2000 ms of wall."""
    # first frame at wall 500; the primary at half speed from there
    HALF = [[500 + i * 100, {"videos": [vid("primary", i * 0.05)], "surfaces": 1}] for i in range(41)]  # to 4500

    def test_half_speed_counts_the_media_not_the_wall(self):
        # requested at wall 1500 (session 500): at wall 4500 (session 2000) 1500 ms have elapsed, not 3000
        self.assertEqual(run_elapsed(self.HALF, [[1500, 4500]]), [[1500, 500]])

    def test_between_ticks_interpolates(self):
        # wall 1550 is half-way between the ticks at 1500 (500) and 1600 (550)
        self.assertEqual(run_elapsed(self.HALF, [[1550, 4500]]), [[1475, 525]])

    def test_a_request_at_the_last_tick_has_waited_nothing(self):
        self.assertEqual(run_elapsed(self.HALF, [[4500, 4500]]), [[0, 2000]])

    def test_start_up_before_the_first_frame_counts_as_wall(self):
        # requested at wall 200, before the first frame at 500: 300 ms of start-up plus the 2000 ms of session
        self.assertEqual(run_elapsed(self.HALF, [[200, 4500], [500, 4500]]), [[2300, 0], [2000, 0]])

    def test_no_frame_yet_is_wall(self):
        self.assertEqual(run_elapsed(None, [[200, 1700]]), [[1500, None]])

    def test_a_stall_holds_the_wait(self):
        # the primary stalls from wall 1000 to 3000: a request at 1000 has waited nothing at 3000
        ticks = [[0, {"videos": [vid("primary", 0)], "surfaces": 1}],
                 [1000, {"videos": [vid("primary", 1.0)], "surfaces": 1}],
                 [3000, {"videos": [vid("primary", 1.0)], "surfaces": 1}]]
        self.assertEqual(run_elapsed(ticks, [[1000, 3000]]), [[0, 1000]])

    def test_a_viewer_pause_is_waited_on_wall(self):
        ticks = [[0, {"videos": [vid("primary", 0)], "surfaces": 1}],
                 [1000, {"viewerPaused": True, "videos": [vid("primary", 1.0, paused=True)], "surfaces": 1}],
                 [3000, {"viewerPaused": True, "videos": [vid("primary", 1.0, paused=True)], "surfaces": 1}]]
        self.assertEqual(run_elapsed(ticks, [[1000, 3000]]), [[2000, 1000]])

    def test_at_agrees_with_the_comparisons_mapping(self):
        # clock.at and behaviour_compare.session_map are the same map of the same points
        script = (f"require('vm').runInThisContext(require('fs').readFileSync({json.dumps(str(CLOCK_JS))}, 'utf8'));"
                  "const C = globalThis.SGAI_CLOCK;"
                  "const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
                  "const c = new C.SessionClock('presentation');"
                  "c.start(inp[0][0], inp[0][1]); for (const [w, s] of inp.slice(1)) c.tick(w, s);"
                  "process.stdout.write(JSON.stringify(c.points));")
        p = subprocess.run(["node", "-e", script], input=json.dumps(self.HALF), capture_output=True, text=True,
                           timeout=30)
        points = json.loads(p.stdout)
        f = session_map(points, 500)
        ts = [400, 500, 777, 1550, 3333, 4500]
        got = run_elapsed(self.HALF, [[t, 4500] for t in ts])
        self.assertEqual([g[1] for g in got], [round(f(t), 6) for t in ts])


# --------------------------------------------------------------------------- the mapping

class Mapping(unittest.TestCase):
    def test_points(self):
        f = session_map([[100, 0, "primary"], [1100, 500, "primary"], [2100, 500, "primary"]], 100)
        self.assertEqual([f(t) for t in (0, 100, 600, 1100, 1600, 2100, 2600)],
                         [0, 0, 250, 500, 500, 500, 1000])

    def test_no_points_is_the_wall_clock(self):
        f = session_map(None, 300)
        self.assertEqual([f(0), f(300), f(1300)], [0, 0, 1000])

    def test_normalise_maps_requests_and_samples(self):
        raw = {"t0": T0, "startupMs": 100, "origin": T0 + 100,
               "requests": [{"wall": T0 + 1100, "url": "https://a.example/x", "kind": "aps", "fixture": "x"},
                            {"wall": T0 + 1100, "url": "https://a.example/v/1.m4s", "kind": "aps-media"},
                            {"wall": T0 + 1100, "url": "https://time.akamai.com/?iso&ms", "kind": "time"}],
               "observation": {"samples": [{"t": 1600, "layout": "none", "elements": []}],
                               "clock": {"mode": "presentation",
                                         "points": [[100, 0, "p"], [1100, 500, "p"], [2100, 1000, "p"]]}}}
        obs = normalise(raw, 1000)
        self.assertEqual([r["at"] for r in obs.requests], [500])
        self.assertEqual(obs.others, [])          # neither aps-media nor time is a beacon
        self.assertEqual(obs.samples[0]["t"], 750)


# --------------------------------------------------------------------------- attribution and selection

def ad(doc, cid="c1", inst=1, pass_=None, opp_doc="https://e.invalid/main.mpd"):
    e = {"element": "ad", "doc": doc, "candidateIndex": "1" if cid is None else None, "optionIndex": "1",
         "opportunityDoc": opp_doc, "opportunityEvent": "1", "inst": inst}
    if cid is not None:
        e["candidateId"] = cid
        del e["candidateIndex"]
    if pass_ is not None:
        e["pass"] = pass_
    return e


URL = "https://aps.example.com/p?w=1"
FX = Fixtures({"main.mpd": "https://e.invalid/main.mpd", "first.xml": URL}, {})


def sel(*cands, result="presented"):
    return {"opportunity": {"fixture": "main.mpd", "event_id": "1"}, "result": result,
            "presented": [{"candidate": {"fixture": f, "id": c}, "option": {"index": 1}, "layout": "pause-fullscreen"}
                          for f, c in cands]}


def samples(*spans):
    """spans: (from, to, element) shown in pause-fullscreen; sampled every 100."""
    end = max(s[1] for s in spans) + 200
    out = []
    for t in range(0, end, 100):
        els = [copy.deepcopy(e) for a, b, e in spans if a <= t < b]
        out.append({"t": t, "layout": "pause-fullscreen" if els else "none", "elements": els})
    return out


class Attribution(unittest.TestCase):
    def obs(self, reqs, smp):
        o = Observed(requests=[{"at": a, "url": URL, "fixture": f, "kind": "aps"} for a, f in reqs], samples=smp)
        attribute(o, FX)
        return o

    def test_second_document_at_one_url(self):
        o = self.obs([(0, "first.xml"), (5000, "second.xml")],
                     samples((2000, 5000, ad(URL, inst=1)), (5000, 8000, ad(URL, inst=2))))
        out, d = compare_selection([sel(("first.xml", "c1"), ("second.xml", "c1"))], o, FX, 250)
        self.assertEqual(out, Outcome.PASS, d)

    def test_without_the_request_record_it_is_the_first_fixture(self):
        # the defect: by URL alone, the second document is the first fixture
        o = self.obs([], samples((2000, 5000, ad(URL, inst=1)), (5000, 8000, ad(URL, inst=2))))
        out, d = compare_selection([sel(("first.xml", "c1"), ("second.xml", "c1"))], o, FX, 250)
        self.assertEqual(out, Outcome.FAIL)
        self.assertIn("first.xml:c1", d.split("observed")[1])

    def test_surface_keeps_the_document_it_appeared_with(self):
        # a re-request while the first document's surface is still on screen
        # does not re-attribute it
        o = self.obs([(0, "first.xml"), (3000, "second.xml")], samples((2000, 6000, ad(URL, inst=1))))
        out, d = compare_selection([sel(("first.xml", "c1"))], o, FX, 250)
        self.assertEqual(out, Outcome.PASS, d)
        later = [e for x in o.samples if x["t"] >= 4000 for e in x["elements"]]
        self.assertTrue(later and all(e["docFixture"] == "first.xml" for e in later))


class PresentationByDocument(unittest.TestCase):
    """R32.1-2's shape: the second document's candidate replaces the first's
    with the same URL, index and option, after a gap shorter than the
    tolerance: the change is the document's, and it must be observed."""

    def run_(self, reqs):
        o = Observed(requests=[{"at": a, "url": URL, "fixture": f, "kind": "aps"} for a, f in reqs],
                     samples=samples((2000, 5000, ad(URL, inst=1)), (5100, 8000, ad(URL, inst=2))))
        for x in o.samples:
            if not x["elements"]:
                x["elements"] = [{"element": "primary", "time": 0, "paused": False, "rate": 1, "inst": 9}]
        attribute(o, FX)
        cand = lambda f: {"element": "ad", "candidate": {"fixture": f, "id": "c1"}, "option": {"index": 1}}  # noqa: E731
        exp = [{"start": 0, "end": 2000, "layout": "none", "shows": [{"element": "primary", "from": 0}]},
               {"start": 2000, "end": 5000, "layout": "pause-fullscreen", "shows": [cand("first.xml")]},
               {"start": 5000, "end": 8000, "layout": "pause-fullscreen", "shows": [cand("second.xml")]},
               {"start": 8000, "end": 8800, "layout": "none", "shows": [{"element": "primary", "from": 0}]}]
        return compare_presentation(exp, o, 8800, 250, FX, [], 1000)

    def test_document_change_is_a_change(self):
        out, d = self.run_([(0, "first.xml"), (5000, "second.xml")])
        self.assertEqual(out, Outcome.PASS, d)

    def test_same_document_throughout_fails(self):
        out, d = self.run_([(0, "first.xml")])
        self.assertEqual(out, Outcome.FAIL)


class Sequence(unittest.TestCase):
    def check(self, expected, smp, tol=250):
        o = Observed(samples=smp)
        attribute(o, FX)
        return compare_selection(expected, o, FX, tol)

    def test_three_passes_by_element(self):
        smp = samples((2000, 5000, ad(URL, inst=1)), (5000, 8000, ad(URL, inst=2)), (8000, 10000, ad(URL, inst=3)))
        self.assertEqual(self.check([sel(*[("first.xml", "c1")] * 3)], smp)[0], Outcome.PASS)
        out, d = self.check([sel(*[("first.xml", "c1")] * 2)], smp)
        self.assertEqual(out, Outcome.FAIL)
        self.assertIn("1 presentation(s) more", d)
        self.assertEqual(self.check([sel(*[("first.xml", "c1")] * 4)], smp)[0], Outcome.FAIL)

    def test_passes_by_video_restart(self):
        smp = samples((2000, 5000, ad(URL, pass_=0)), (5000, 8000, ad(URL, pass_=1)))
        self.assertEqual(self.check([sel(*[("first.xml", "c1")] * 2)], smp)[0], Outcome.PASS)

    def test_one_surface_throughout_is_one_pass(self):
        smp = samples((2000, 8000, ad(URL)))
        self.assertEqual(self.check([sel(("first.xml", "c1"))], smp)[0], Outcome.PASS)
        self.assertEqual(self.check([sel(*[("first.xml", "c1")] * 2)], smp)[0], Outcome.FAIL)

    def test_the_same_element_back_after_any_gap_is_the_same(self):
        # a flicker, or a suspension and its restore (R17, R40.4): no gap
        # length makes the same element and pass a new presentation
        for gap in (200, 300, 3000):
            smp = samples((2000, 4000, ad(URL)), (4000 + gap, 8000, ad(URL)))
            self.assertEqual(self.check([sel(("first.xml", "c1"))], smp)[0], Outcome.PASS, gap)

    def test_declined_then_presented(self):
        smp = samples((10000, 13000, ad(URL)))
        exp = [sel(result="declined"), sel(("first.xml", "c1"))]
        self.assertEqual(self.check(exp, smp)[0], Outcome.PASS)
        exp = [sel(("first.xml", "c1")), sel(result="declined")]
        self.assertEqual(self.check(exp, smp)[0], Outcome.PASS)    # order cannot tell which pause
        self.assertEqual(self.check([sel(result="declined"), sel(result="declined")], smp)[0], Outcome.FAIL)

    def test_two_presented_entries_take_the_presentations_in_turn(self):
        # R36.5-1's shape: one opportunity, a first pause and a second, each
        # with the document served for it
        o = Observed(requests=[{"at": 0, "url": URL, "fixture": "first.xml", "kind": "aps"},
                               {"at": 20000, "url": URL, "fixture": "second.xml", "kind": "aps"}],
                     samples=samples((2000, 4000, ad(URL, inst=1)), (30000, 32000, ad(URL, inst=2))))
        attribute(o, FX)
        exp = [sel(("first.xml", "c1")), sel(("second.xml", "c1"))]
        self.assertEqual(compare_selection(exp, o, FX, 250)[0], Outcome.PASS)
        exp.reverse()
        self.assertEqual(compare_selection(exp, o, FX, 250)[0], Outcome.FAIL)

    def test_linear_ad_under_an_on_top_overlay_is_one_presentation(self):
        # R40.5-1's shape: a linear ad (no option) 4..14 s; an on-top overlay
        # over it 6..10 s turns the viewport's layout to the overlay's. The
        # linear ad stays one presentation, with layout `linear`.
        fx = Fixtures({"main.mpd": "https://e.invalid/main.mpd", "list.mpd": "https://aps.example.com/l",
                       "overlay.xml": URL}, {})
        lin = {"element": "ad", "doc": "https://aps.example.com/l", "candidateId": "ad-1",
               "opportunityDoc": "https://e.invalid/main.mpd", "opportunityEvent": "1", "inst": 1}
        ov = dict(ad(URL, cid=None), opportunityEvent="2", inst=2)
        smp = []
        for t in range(0, 16000, 100):
            els = ([copy.deepcopy(lin)] if 4000 <= t < 14000 else []) + ([copy.deepcopy(ov)] if 6000 <= t < 10000 else [])
            lay = "overlay-lower-third" if 6000 <= t < 10000 else "linear" if els else "none"
            smp.append({"t": t, "layout": lay, "elements": els})
        o = Observed(samples=smp)
        attribute(o, fx)
        exp = [{"opportunity": {"fixture": "main.mpd", "event_id": "1"}, "result": "presented",
                "presented": [{"candidate": {"fixture": "list.mpd", "id": "ad-1"}, "option": None, "layout": "linear"}]},
               {"opportunity": {"fixture": "main.mpd", "event_id": "2"}, "result": "presented",
                "presented": [{"candidate": {"fixture": "overlay.xml", "index": 1}, "option": {"index": 1},
                               "layout": "overlay-lower-third"}]}]
        out, d = compare_selection(exp, o, fx, 250)
        self.assertEqual(out, Outcome.PASS, d)
        # a non-linear surface keeps the layout it appeared with: the same
        # overlay listed as `overlay` is a FAIL
        exp[1]["presented"][0]["layout"] = "overlay"
        self.assertEqual(compare_selection(exp, o, fx, 250)[0], Outcome.FAIL)
        exp[1]["presented"][0]["layout"] = "overlay-lower-third"
        # both appear in one sample (R40.5-1: the insertion and the window at
        # 4 s): the viewport shows the overlay's layout, the linear ad is
        # still `linear`
        for s in smp:
            if 4000 <= s["t"] < 6000:
                s["elements"].append(copy.deepcopy(ov))
                s["layout"] = "overlay-lower-third"
        o = Observed(samples=smp)
        attribute(o, fx)
        out, d = compare_selection(exp, o, fx, 250)
        self.assertEqual(out, Outcome.PASS, d)

    def test_empty_both(self):
        self.assertEqual(self.check([sel(result="declined")], samples((0, 1, {"element": "primary"})))[0],
                         Outcome.PASS)
        self.assertEqual(self.check([], [])[0], Outcome.PASS)


# --------------------------------------------------------------------------- jobs: aps, media, entry, live, capabilities

class _FakeServer:
    def __init__(self):
        self.mpds = {}

        class C:
            def prepare(self, track, segdur):
                return None
        self.content = C()


SUB_MPD = """<?xml version="1.0"?>
<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" type="static" mediaPresentationDuration="PT12S">
  <BaseURL>https://ads-cdn.example.com/b/ad/</BaseURL>
  <Period id="ad" duration="PT12S"><AdaptationSet contentType="video" mimeType="video/mp4">
    <SegmentTemplate timescale="1000" duration="2000" startNumber="1"
       initialization="$RepresentationID$/init.mp4" media="$RepresentationID$/$Number$.m4s"/>
    <Representation id="v" bandwidth="1" width="960" height="540"/></AdaptationSet></Period></MPD>"""
LIST = """<svta:OverlayList xmlns="urn:mpeg:dash:schema:mpd:2011" xmlns:svta="urn:svta:dash:sgai:2026">
  <svta:Ad><svta:RenderableAsset src="https://ads-cdn.example.com/b/ad/banner.png" mimeType="image/png"/>
  </svta:Ad></svta:OverlayList>"""


def job_for(aps, sends=None, entry_text=SUB_MPD, actions=(), cls="D1"):
    server = _FakeServer()
    media = behaviour.Media(server, "http://127.0.0.1:1")
    fx = Fixtures({"main.mpd": "https://sgai-entry.invalid/main.mpd", "ad.mpd": "https://ads-cdn.example.com/b/ad/ad.mpd",
                   "list.xml": "https://aps.example.com/list"},
                  {"main.mpd": entry_text, "ad.mpd": SUB_MPD, "list.xml": LIST})
    mm = media.add(SUB_MPD, fx.urls["ad.mpd"])
    v = {"timescale": 1000, "play_from": 2000, "observe_until": 10000, "entry": "main.mpd",
         "player_capabilities": {"D1": {}}, "sends_capabilities": sends if sends is not None else [], "aps": aps}
    return behaviour.build_job("j1", v, fx, mm, cls, list(actions), SOURCE, media), media, mm


class Jobs(unittest.TestCase):
    def test_aps_on_a_segment_or_a_creative_is_not_a_document(self):
        job, _, _ = job_for([{"url": "https://ads-cdn.example.com/b/ad/v/4.m4s", "status": 404},
                             {"url": "https://ads-cdn.example.com/b/ad/banner.png", "status": 404},
                             {"url": "https://aps.example.com/list", "status": 404},
                             {"url": "https://ads-cdn.example.com/b/ad/v/notasegment.xml", "status": 404}])
        self.assertEqual([a["media"] for a in job["aps"]], [True, True, False, False])

    def test_aps_with_a_document_is_a_document(self):
        job, _, _ = job_for([{"url": "https://ads-cdn.example.com/b/ad/v/4.m4s", "status": 200,
                              "document": "behaviour/fixtures/R32.1/second.xml"}])
        self.assertFalse(job["aps"][0]["media"])

    def test_segments_and_not_creatives_go_to_the_content_server(self):
        job, media, mm = job_for([])
        self.assertTrue(media.is_segment("https://ads-cdn.example.com/b/ad/v/init.mp4", mm))
        self.assertTrue(media.is_segment("https://ads-cdn.example.com/b/ad/v/12.m4s?x=1", mm))
        self.assertFalse(media.is_segment("https://ads-cdn.example.com/b/ad/banner.png", mm))
        self.assertFalse(media.is_segment("https://ads-cdn.example.com/b/ad/v/x.m4s", mm))
        # what the runner receives: the same answer, as regular expressions
        # over the local path (a node check, below, runs them as JS)
        self.assertTrue(job["media"] and all(m["segments"] for m in job["media"]))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_segment_patterns_as_javascript(self):
        job, _, _ = job_for([])
        m = job["media"][0]
        script = ("const m = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
                  "const rx = m.segments.map((x) => new RegExp(x));"
                  "const t = (u) => rx.some((r) => r.test(new URL(m.local + u.slice(m.prefix.length).split('?')[0]).pathname));"
                  "process.stdout.write(JSON.stringify(['v/init.mp4', 'v/3.m4s', 'banner.png', 'banner.html']"
                  ".map((x) => t(m.prefix + x))));")
        p = subprocess.run(["node", "-e", script], input=json.dumps(m), capture_output=True, text=True, timeout=30)
        self.assertEqual(json.loads(p.stdout), [True, True, False, False], p.stderr)

    def test_sends_capabilities(self):
        job, _, _ = job_for([], sends=["sgai-video-decoders", "sgai-image-over-video"])
        self.assertEqual(job["sendsCapabilities"], ["sgai-video-decoders", "sgai-image-over-video"])
        self.assertEqual(job_for([])[0]["sendsCapabilities"], [])
        self.assertEqual(job_for([], sends=["sgai-video-decoders"], cls="legacy")[0]["sendsCapabilities"], [])

    def test_live_now(self):
        # now at load() = AST + play_from + the Player's live delay (dash.js
        # 5.3.0: 4 segments of 2 s here) + what a viewer faster than real
        # time plays beyond the edge; never the observation span at 1x.
        live = SUB_MPD.replace('type="static"', 'type="dynamic" availabilityStartTime="2026-09-26T18:00:00Z"')
        ast = 1790445600000   # 2026-09-26T18:00:00Z, by hand: 20635 days * 86400 s + 18 h
        self.assertEqual(job_for([], entry_text=live)[0]["utcAtLoad"], ast + 2000 + 8000)
        job, _, _ = job_for([], entry_text=live, actions=[{"at": 0, "do": "rate", "rate": 2}])
        self.assertEqual(job["utcAtLoad"], ast + 2000 + 8000 + 10000)   # 10 s at 2x plays 10 s past the edge
        job, _, _ = job_for([], entry_text=live, actions=[{"at": 0, "do": "rate", "rate": 0.5}])
        self.assertEqual(job["utcAtLoad"], ast + 2000 + 8000)           # slower than real time: no lead
        self.assertIsNone(job_for([])[0]["utcAtLoad"])                  # static: the machine's time
        no_ast = SUB_MPD.replace('type="static"', 'type="dynamic"')
        self.assertIsNone(job_for([], entry_text=no_ast)[0]["utcAtLoad"])

    def test_live_now_at_play_from_zero(self):
        live = SUB_MPD.replace('type="static"', 'type="dynamic" availabilityStartTime="2026-09-26T18:00:00Z"')
        self.assertEqual(behaviour.live_utc_at_load(live, 0, 0), 1790445600000 + 8000)

    def test_live_delay_follows_dash_js_order(self):
        live = SUB_MPD.replace('type="static"', 'type="dynamic" availabilityStartTime="2026-09-26T18:00:00Z"')
        ld = behaviour.player_live_delay
        root = lambda t: behaviour.ET.fromstring(t.encode())  # noqa: E731
        self.assertEqual(ld(root(live)), 8.0)                                         # 4 x @duration
        self.assertEqual(ld(root(live.replace('duration="2000"', 'duration="6000"'))), 24.0)
        # @suggestedPresentationDelay wins over the segment duration
        spd = live.replace('type="dynamic"', 'type="dynamic" suggestedPresentationDelay="PT3S"')
        self.assertEqual(ld(root(spd)), 3.0)
        # a zero @suggestedPresentationDelay is ignored, as dash.js does (> 0)
        self.assertEqual(ld(root(live.replace('type="dynamic"', 'type="dynamic" suggestedPresentationDelay="PT0S"'))), 8.0)
        # a SegmentTimeline: its longest S@d
        bare = ('<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" type="dynamic" minBufferTime="PT1.5S" '
                'availabilityStartTime="2026-09-26T18:00:00Z"><Period>{}</Period></MPD>')
        tl = bare.format('<AdaptationSet><SegmentTemplate timescale="1000"><SegmentTimeline>'
                         '<S t="0" d="2000" r="2"/><S d="3000"/></SegmentTimeline></SegmentTemplate></AdaptationSet>')
        self.assertEqual(ld(root(tl)), 12.0)
        # no segment duration at all: 4 x @minBufferTime
        bare = bare.format("")
        self.assertEqual(ld(root(bare)), 6.0)
        # and nothing to go on: no delay
        self.assertEqual(ld(root(bare.replace(' minBufferTime="PT1.5S"', ''))), 0.0)

    def test_clock_and_wall_limit(self):
        job, _, _ = job_for([])
        self.assertEqual(job["clock"], "presentation")
        self.assertEqual(job["wallLimitMs"], 10000 * 4 + behaviour.JOB_MARGIN_MS)


# --------------------------------------------------------------------------- jobs: which fixture answers a request

PAUSE = "https://aps.example.com/nl/pause?title=film12"
AD = "https://ads-cdn.example.com/pz/501/cr501v.mpd"


def routing_fx():
    return Fixtures({"main.mpd": "https://sgai-entry.invalid/main.mpd", "first.xml": PAUSE, "ad.mpd": AD,
                     "empty.xml": PAUSE, "other.xml": "https://aps-b.example.net/ov?f=31"},
                    {"main.mpd": SUB_MPD, "first.xml": "FIRST", "ad.mpd": SUB_MPD, "empty.xml": "EMPTY",
                     "other.xml": "OTHER"})


def answers(routes):
    return {r["url"]: [a["path"] for a in r["answers"]] for r in routes}


def run_routing_js(routes, urls):
    """The runner's routing module under node, no browser: the answer path
    and n per request."""
    script = (f"import {{ routeAnswer }} from {json.dumps(ROUTING_JS.as_uri())};"
              "import { readFileSync } from 'fs'; const i = JSON.parse(readFileSync(0, 'utf8')); const served = new Map();"
              "process.stdout.write(JSON.stringify(i.urls.map((u) => { const a = routeAnswer(i.routes, served, u);"
              " return a && [a.doc.path, a.n]; })));")
    p = subprocess.run(["node", "--input-type=module", "-e", script], input=json.dumps({"routes": routes, "urls": urls}),
                       capture_output=True, text=True, timeout=30)
    if p.returncode:
        raise AssertionError(p.stderr)
    return json.loads(p.stdout)


class Routing(unittest.TestCase):
    def test_second_request_to_one_url_gets_the_second_answer(self):
        # UC-05's shape: E.4-1 and E.7.1-1 at one URL, the re-request answered by the empty one
        out = {"requests": [{"url": PAUSE, "answered_by": "first.xml"}, {"url": AD, "answered_by": "ad.mpd"},
                            {"url": PAUSE, "answered_by": "empty.xml"}]}
        routes = behaviour.document_routes(out, routing_fx(), SOURCE)
        self.assertEqual(answers(routes), {PAUSE: ["first.xml", "empty.xml"], AD: ["ad.mpd"]})
        self.assertEqual([a["body"] for a in routes[0]["answers"]], ["FIRST", "EMPTY"])

    def test_the_class_answer_and_not_the_first_fixture(self):
        # UC-13 / UC-15's shape: D2's outcome is answered by the second fixture at the URL
        routes = behaviour.document_routes({"requests": [{"url": PAUSE, "answered_by": "empty.xml"}]},
                                           routing_fx(), SOURCE)
        self.assertEqual(answers(routes), {PAUSE: ["empty.xml"]})

    def test_answer_declared_at_another_url(self):
        # UC-12 path-2's shape: the second APS is answered by a fixture declared at the first one's URL
        b = "https://aps-b.example.net/ov?f=31"
        routes = behaviour.document_routes({"requests": [{"url": PAUSE, "answered_by": "first.xml"},
                                                         {"url": b, "answered_by": "first.xml"}]},
                                           routing_fx(), SOURCE)
        self.assertEqual(answers(routes), {PAUSE: ["first.xml"], b: ["first.xml"]})

    def test_same_url_written_differently_is_one_route(self):
        out = {"requests": [{"url": "https://aps.example.com/nl/pause?title=film12", "answered_by": "first.xml"},
                            {"url": "https://APS.example.com/nl/pause?title=film12", "answered_by": "empty.xml"}]}
        self.assertEqual(list(answers(behaviour.document_routes(out, routing_fx(), SOURCE)).values()),
                         [["first.xml", "empty.xml"]])

    def test_requests_aps_answers_take_no_place(self):
        out = {"requests": [{"url": PAUSE}, {"url": PAUSE, "answered_by": "empty.xml"}]}
        self.assertEqual(answers(behaviour.document_routes(out, routing_fx(), SOURCE)), {PAUSE: ["empty.xml"]})

    def test_nothing_declared_is_no_route(self):
        for out in (None, {}, {"requests": []}, {"requests": [], "requests_not_compared": "x"},
                    {"requests": [{"url": PAUSE}]}):
            self.assertEqual(behaviour.document_routes(out, routing_fx(), SOURCE), [], out)

    def test_answer_read_beside_the_vector_when_not_a_fixture(self):
        routes = behaviour.document_routes({"requests": [{"url": PAUSE,
                                                          "answered_by": "behaviour/fixtures/R32.1/second.xml"}]},
                                           routing_fx(), SOURCE)
        self.assertIn("Second document", routes[0]["answers"][0]["body"])
        with self.assertRaises(FileNotFoundError):
            behaviour.document_routes({"requests": [{"url": PAUSE, "answered_by": "nowhere.xml"}]},
                                      routing_fx(), SOURCE)

    def test_most_specific_first(self):
        bare = "https://aps.example.com/nl/pause"
        out = {"requests": [{"url": bare, "answered_by": "ad.mpd"}, {"url": PAUSE, "answered_by": "first.xml"}]}
        self.assertEqual([r["url"] for r in behaviour.document_routes(out, routing_fx(), SOURCE)], [PAUSE, bare])

    def test_job_carries_the_outcome_routes(self):
        job, _, _ = job_for([])
        self.assertEqual(job["routes"], [])                                 # no outcome: the first fixture
        server = _FakeServer()
        media = behaviour.Media(server, "http://127.0.0.1:1")
        v = {"timescale": 1000, "play_from": 0, "observe_until": 1000, "entry": "main.mpd",
             "player_capabilities": {"D2": {}}, "aps": []}
        job = behaviour.build_job("j1", v, routing_fx(), [], "D2", [], SOURCE, media,
                                  outcome={"requests": [{"url": PAUSE, "answered_by": "empty.xml"}]})
        self.assertEqual(answers(job["routes"]), {PAUSE: ["empty.xml"]})

    def test_real_vectors(self):
        # checked by hand against the vectors' `requests` (T-09 routing evidence)
        import yaml
        cases = [("UC-05", None, "D1", {PAUSE: ["examples/annex-e/E.4-1.xml", "examples/annex-e/E.7.1-1.xml"],
                                        AD: ["examples/annex-e/E.5-1.mpd"]}),
                 ("UC-13", None, "D3", {"https://aps.example.com/nl/overlay?s=11&e=4&w=1": ["examples/annex-m/M.5-3.xml"]}),
                 ("UC-15", "non-conforming-aps", "D2",
                  {"https://aps.example.com/nl/overlay?c=2&w=1": ["examples/annex-o/O.7-1.xml"]}),
                 ("UC-12", "path-2-both-empty", "D1",
                  {"https://aps-a.example.com/nl/overlay?f=31": ["examples/annex-l/L.4-1.xml"],
                   "https://aps-b.example.net/sgai/ov?f=31": ["examples/annex-l/L.4-1.xml"]})]
        for uc, variant, cls, want in cases:
            path = SOURCE / "scenarios" / f"{uc}.yaml"
            v = yaml.safe_load(path.read_text(encoding="utf-8"))
            fx = behaviour.fixtures_of(v, SOURCE, path.parent)
            outcome = next(o for var, c, _, o in behaviour.runs_of(v, [cls]) if var == variant)
            self.assertEqual(answers(behaviour.document_routes(outcome, fx, SOURCE, path.parent)), want, uc)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_runner_answers_nth_then_last(self):
        routes = [{"url": PAUSE, "answers": [{"path": "first.xml"}, {"path": "empty.xml"}]},
                  {"url": AD, "answers": [{"path": "ad.mpd"}]}]
        got = run_routing_js(routes, [PAUSE + "&sgai-caps=x", AD, PAUSE, PAUSE, "https://aps.example.com/nl/pause",
                                      "https://aps.example.com/nl/pause?title=other", AD])
        self.assertEqual(got, [["first.xml", 1], ["ad.mpd", 1], ["empty.xml", 2], ["empty.xml", 3], None, None,
                               ["ad.mpd", 2]])

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_runner_takes_the_first_covering_route(self):
        bare = "https://aps.example.com/nl/pause"
        routes = [{"url": PAUSE, "answers": [{"path": "first.xml"}]}, {"url": bare, "answers": [{"path": "ad.mpd"}]}]
        self.assertEqual(run_routing_js(routes, [PAUSE, bare + "?x=1"]), [["first.xml", 1], ["ad.mpd", 1]])
        self.assertEqual(run_routing_js([{"url": PAUSE, "answers": []}], [PAUSE]), [None])
        self.assertEqual(run_routing_js([], [PAUSE]), [None])


class FixtureBesideTheVector(unittest.TestCase):
    def test_entry_outside_the_source(self):
        with tempfile.TemporaryDirectory(dir=os.environ.get("XDG_RUNTIME_DIR")) as d:
            d = Path(d)
            (d / "fixtures").mkdir()
            (d / "fixtures" / "main.mpd").write_text(SUB_MPD)
            v = {"entry": "fixtures/main.mpd", "fixtures": [{"path": "fixtures/main.mpd"},
                                                             {"path": "behaviour/fixtures/R32.1/second.xml"}],
                 "outcomes": {}}
            with self.assertRaises(FileNotFoundError):     # the defect: only the source is read
                behaviour.fixtures_of(v, SOURCE)
            fx = behaviour.fixtures_of(v, SOURCE, d)
            self.assertEqual(fx.urls["fixtures/main.mpd"], behaviour.ENTRY_HOST + "fixtures/main.mpd")
            self.assertEqual(fx.of(behaviour.ENTRY_HOST + "fixtures/main.mpd"), "fixtures/main.mpd")
            self.assertIn("Second document", fx.texts["behaviour/fixtures/R32.1/second.xml"])


class ActionTiming(unittest.TestCase):
    """R16.1's shape: a boundary an action causes is measured from the frame
    the action was made in (its `startedAt`), not from its written time: the
    Player cannot answer a viewer before the viewer acts."""
    PAUSE_AD = {"element": "ad", "doc": URL, "candidateIndex": "1", "optionIndex": "1",
                "opportunityDoc": "https://e.invalid/main.mpd", "opportunityEvent": "1", "inst": 1}
    EXPECTED = [
        {"start": 0, "end": 3000, "layout": "none", "shows": [{"element": "primary", "from": 0}]},
        {"start": 3000, "end": 6000, "layout": "pause-fullscreen",
         "shows": [{"element": "ad", "candidate": {"fixture": "first.xml", "index": 1}, "option": {"index": 1}}]},
        {"start": 6000, "end": 8000, "tolerance": 17, "layout": "none",
         "shows": [{"element": "primary", "from": 3000}]},
    ]

    def obs(self, gone_at, started_at):
        smp = []
        for t in list(range(0, 8000, 25)) + [gone_at]:
            if t < 3000:
                els = [{"element": "primary", "time": t, "paused": False, "rate": 1}]
                lay = "none"
            elif t < gone_at:
                els, lay = [dict(self.PAUSE_AD)], "pause-fullscreen"
            else:
                els = [{"element": "primary", "time": 3000 + (t - gone_at), "paused": False, "rate": 1}]
                lay = "none"
            smp.append({"t": t, "layout": lay, "elements": els})
        smp.sort(key=lambda s: s["t"])
        o = Observed(samples=smp, startup=0)
        o.actions = [{"at": 3000, "do": "pause", "startedAt": 3000},
                     {"at": 6000, "do": "resume", "startedAt": started_at, "timing": "frame"}]
        attribute(o, FX)
        return o

    def check(self, gone_at, started_at):
        return compare_presentation(self.EXPECTED, self.obs(gone_at, started_at), 8000, 250, FX,
                                    [{"at": 3000, "do": "pause"}, {"at": 6000, "do": "resume"}], 1000)

    def test_gone_at_the_next_frame_after_a_late_action(self):
        out, d = self.check(6031, 6014)             # the action 14 ms late, the ad gone 17 ms after it
        self.assertEqual(out, Outcome.PASS, d)

    def test_gone_two_frames_after_the_action(self):
        self.assertEqual(self.check(6048, 6014)[0], Outcome.FAIL)   # 34 ms after the action

    def test_an_action_on_time_is_not_moved(self):
        self.assertEqual(self.check(6016, 6000)[0], Outcome.PASS)
        self.assertEqual(self.check(6018, 6000)[0], Outcome.FAIL)

    def test_an_early_record_does_not_move_the_boundary_back(self):
        self.assertEqual(self.check(6010, 5980)[0], Outcome.PASS)    # judged from 6000, not from 5980


class NoJobSelected(unittest.TestCase):
    """A selection that matches no job cannot tell: exit 2 with a line that
    says so, never "0 PASS" and exit 0."""

    def test_zero_jobs_cannot_tell(self):
        report = behaviour.Report()
        plans = behaviour.plan_jobs(SOURCE, [SOURCE / "behaviour" / "R1.4.yaml"], ["D5", "legacy"], report)
        self.assertEqual(plans, [])
        self.assertEqual(report.exit_code(), 2)
        lines = behaviour.summary_lines(report, 0.0, None)
        self.assertTrue(any(x.startswith("cannot tell: no job selected") for x in lines), lines)
        self.assertTrue(lines[-1].startswith("exit 2"), lines)

    def test_no_file_cannot_tell(self):
        report = behaviour.Report()
        self.assertEqual(behaviour.plan_jobs(SOURCE, [], [], report), [])
        self.assertEqual(report.exit_code(), 2)

    def test_one_job_is_not_flagged(self):
        report = behaviour.Report()
        plans = behaviour.plan_jobs(SOURCE, [SOURCE / "behaviour" / "R1.4.yaml"], [], report)
        self.assertGreaterEqual(len(plans), 1)
        self.assertEqual(report.cannot, [])


# --------------------------------------------------------------------------- the content server

class DroppedConnection(unittest.TestCase):
    """A Player that closes a connection mid-answer is not an error of the
    harness; an exception of the handler still is."""

    def serve(self):
        server = players._Server(players.Content(Path(tempfile.mkdtemp(dir=os.environ.get("XDG_RUNTIME_DIR")))))
        th = threading.Thread(target=server.serve_forever, daemon=True)
        th.start()
        return server

    def stop(self, server):
        server.shutdown()
        server.server_close()
        shutil.rmtree(server.content.root, ignore_errors=True)

    def drop(self, port):
        s = socket.create_connection(("127.0.0.1", port))
        s.sendall(b"GET /lib/dashjs/dash.all.min.js HTTP/1.1\r\nHost: x\r\n\r\n")
        s.recv(64)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
        s.close()                         # an RST while the server is still writing

    @unittest.skipUnless((players.PLAYERS_DIR / "node_modules" / "dashjs").is_dir(), "no dash.js in bin/players")
    def test_reset_prints_nothing(self):
        err = io.StringIO()
        server = self.serve()
        try:
            with contextlib.redirect_stderr(err):
                for _ in range(5):
                    self.drop(server.server_address[1])
                time.sleep(0.5)
        finally:
            self.stop(server)
        self.assertNotIn("Traceback", err.getvalue())

    def test_a_handler_exception_still_prints(self):
        err = io.StringIO()
        server = self.serve()
        orig = players._Handler.do_GET
        players._Handler.do_GET = lambda self: (_ for _ in ()).throw(ValueError("a harness defect"))
        try:
            with contextlib.redirect_stderr(err):
                s = socket.create_connection(("127.0.0.1", server.server_address[1]))
                s.sendall(b"GET / HTTP/1.1\r\nHost: x\r\n\r\n")
                s.settimeout(2)
                with contextlib.suppress(OSError):
                    s.recv(64)
                s.close()
                time.sleep(0.3)
        finally:
            players._Handler.do_GET = orig
            self.stop(server)
        self.assertIn("a harness defect", err.getvalue())


# --------------------------------------------------------------------------- D-2: capabilities per class, session

class PerClassCapabilities(unittest.TestCase):
    def test_sends_per_class(self):
        per = {"D1": ["sgai-video-decoders"], "D4": []}
        self.assertEqual(job_for([], sends=per)[0]["sendsCapabilities"], ["sgai-video-decoders"])
        self.assertEqual(job_for([], sends=per, cls="D4")[0]["sendsCapabilities"], [])
        self.assertEqual(job_for([], sends=per, cls="legacy")[0]["sendsCapabilities"], [])

    def test_one_list_for_every_class_is_unchanged(self):
        self.assertEqual(behaviour.sends_of({"sends_capabilities": ["sgai-ad-audio"]}, "D3"), ["sgai-ad-audio"])
        self.assertEqual(behaviour.sends_of({}, "D3"), [])

    def test_session_is_passed_apart_from_the_class(self):
        row = {"sgai-video-decoders": 2, "sgai-image-over-video": 1, "sgai-html-over-video": 1,
               "sgai-custom-layout": 0, "sgai-ad-audio": 0}
        v = {"player_capabilities": {"D1": dict(row, session={"sgai-video-decoders": 1})}}
        caps, session = behaviour.capabilities_of(v, "D1")
        self.assertEqual(caps, row)
        self.assertEqual(session, {"sgai-video-decoders": 1})
        self.assertEqual(v["player_capabilities"]["D1"]["session"], {"sgai-video-decoders": 1})   # not consumed
        self.assertEqual(behaviour.capabilities_of({"player_capabilities": {"D1": row}}, "D1"), (row, None))
        self.assertEqual(behaviour.capabilities_of(v, "legacy"), (None, None))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_adapter_lays_the_session_over_the_class(self):
        """sgai.js's load() lays `sessionCapabilities` over the class profile
        after the class check (profiles.js), run on a stub page in node."""
        src = (BIN / "players" / "adapters" / "sgai.js").read_text()
        start = src.index("const profile = legacy ?")
        end = src.index("ref = new window.SgaiReference")
        body = src[start:end]
        prof = (ROOT / "reference-player" / "src" / "profiles.js").read_text()
        script = ("const window = {}; " + prof + "; const cfg = JSON.parse(require('fs').readFileSync(0,'utf8'));"
                  "const legacy = false; " + body + "; process.stdout.write(JSON.stringify(profile));")
        for session, want in ((None, 2), ({"sgai-video-decoders": 1}, 1)):
            cfg = {"klass": "D1", "capabilities": {"sgai-video-decoders": 2}, "sessionCapabilities": session,
                   "sendsCapabilities": []}
            p = subprocess.run(["node", "-e", script], input=json.dumps(cfg), capture_output=True, text=True,
                               timeout=30)
            prof_out = json.loads(p.stdout)
            self.assertEqual(prof_out["capabilities"]["sgai-video-decoders"], want, p.stderr)
            self.assertEqual(prof_out["problems"], [])


# --------------------------------------------------------------------------- N-4: defective media

DECLARED_2S = SUB_MPD   # SegmentTemplate@duration 2000 at timescale 1000


class RealDuration(unittest.TestCase):
    def test_plan_takes_the_real_duration(self):
        new, _ = players.rewrite(DECLARED_2S, "http://127.0.0.1:1/c/k1/")
        info = players.plan(new, "http://127.0.0.1:1/c/k1/", 2.2)["medias"][0][1]
        self.assertEqual(info[1], 2.2)
        self.assertEqual(players.plan(new, "http://127.0.0.1:1/c/k1/")["medias"][0][1][1], 2)

    def test_not_a_whole_frame_is_unservable(self):
        new, _ = players.rewrite(DECLARED_2S, "http://127.0.0.1:1/c/k1/")
        with self.assertRaises(players.Unservable):
            players.plan(new, "http://127.0.0.1:1/c/k1/", 2.25)
        with self.assertRaises(players.Unservable):
            players.plan(new, "http://127.0.0.1:1/c/k1/", players.CONTENT_S + 1)

    def test_cut_count_and_gop(self):
        self.assertEqual(players.cut_count(2.2), int(players.CONTENT_S // 2.2))
        self.assertEqual(players.cut_count(2), players.CONTENT_S // 2)
        self.assertEqual(players.Content.gop(2), players.FPS)
        self.assertEqual(players.Content.gop(2.2), 22)

    def test_defective_media_has_its_own_local_base(self):
        server = _FakeServer()
        media = behaviour.Media(server, "http://127.0.0.1:1")
        a = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd")
        b = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)
        c = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)
        self.assertNotEqual(a[0]["key"], b[0]["key"])
        self.assertEqual(b[0]["key"], c[0]["key"])
        self.assertEqual(server.mpds[b[0]["key"]][1]["medias"][0][1][1], 2.2)
        self.assertEqual(server.mpds[a[0]["key"]][1]["medias"][0][1][1], 2)

    def test_vector_fixture_override_reaches_the_media(self):
        v = {"timescale": 1000, "fixtures": [{"path": "ad.mpd", "real_segment_duration": 2200}, {"path": "main.mpd"}]}
        self.assertEqual(behaviour.real_durations(v), {"ad.mpd": 2.2})
        server = _FakeServer()
        media = behaviour.Media(server, "http://127.0.0.1:1")
        fx = Fixtures({"ad.mpd": "https://ads-cdn.example.com/b/ad/ad.mpd"}, {"ad.mpd": SUB_MPD})
        mm = behaviour.media_map_of(v, fx, media)
        self.assertEqual(server.mpds[mm[0]["key"]][1]["medias"][0][1][1], 2.2)
        v["fixtures"][0].pop("real_segment_duration")
        server = _FakeServer()
        mm = behaviour.media_map_of(v, fx, behaviour.Media(server, "http://127.0.0.1:1"))
        self.assertEqual(server.mpds[mm[0]["key"]][1]["medias"][0][1][1], 2)

    def test_one_prefix_two_ways_in_one_vector_is_unservable(self):
        v = {"timescale": 1000, "fixtures": [{"path": "a.mpd", "real_segment_duration": 2200}, {"path": "b.mpd"}]}
        fx = Fixtures({"a.mpd": "https://ads-cdn.example.com/b/ad/a.mpd", "b.mpd": "https://ads-cdn.example.com/b/ad/b.mpd"},
                      {"a.mpd": SUB_MPD, "b.mpd": SUB_MPD})
        with self.assertRaises(players.Unservable):
            behaviour.media_map_of(v, fx, behaviour.Media(_FakeServer(), "http://127.0.0.1:1"))


def _fragment_times(data: bytes) -> tuple[int, int]:
    """(tfdt, the sum of the sample durations) of a media segment's first
    traf, read from its boxes (tfhd default or trun per sample)."""
    def boxes(off, end):
        while off + 8 <= end:
            size, typ = struct.unpack(">I4s", data[off:off + 8])
            yield off, size, typ.decode("latin-1")
            off += size
    for o, sz, t in boxes(0, len(data)):
        if t != "moof":
            continue
        for to, ts_, tt in boxes(o + 8, o + sz):
            if tt != "traf":
                continue
            tfdt, default, total = None, None, 0
            for bo, bs, bt in boxes(to + 8, to + ts_):
                ver, flags = data[bo + 8], int.from_bytes(data[bo + 9:bo + 12], "big")
                if bt == "tfdt":
                    tfdt = struct.unpack(">Q" if ver == 1 else ">I", data[bo + 12:bo + (20 if ver == 1 else 16)])[0]
                elif bt == "tfhd":
                    p = bo + 16 + (8 if flags & 1 else 0) + (4 if flags & 2 else 0)
                    if flags & 8:
                        default = struct.unpack(">I", data[p:p + 4])[0]
                elif bt == "trun":
                    n = struct.unpack(">I", data[bo + 12:bo + 16])[0]
                    p = bo + 16 + (4 if flags & 1 else 0) + (4 if flags & 4 else 0)
                    step = sum(4 for f in (0x100, 0x200, 0x400, 0x800) if flags & f)
                    for _ in range(n):
                        total += struct.unpack(">I", data[p:p + 4])[0] if flags & 0x100 else default
                        p += step
            return tfdt, total
    raise AssertionError("no moof")


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
class RealDurationMedia(unittest.TestCase):
    """The served segments of a fixture declared at 2 s and really 2.2 s:
    each 2.2 s of media, each starting where the previous ended, and the
    content wrapping after its whole segments with the timeline going on."""

    def test_segments_are_really_2_2_s(self):
        base = Path(os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()) / "cto"
        base.mkdir(parents=True, exist_ok=True)
        tmp = Path(tempfile.mkdtemp(prefix="t06-media-", dir=base))
        server = None
        try:
            server = players._Server(players.Content(tmp))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            origin = f"http://127.0.0.1:{server.server_address[1]}"
            text = SUB_MPD.replace('width="960" height="540"', 'width="320" height="180"')
            media = behaviour.Media(server, origin)
            m = media.add(text, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)[0]
            k = players.cut_count(2.2)
            got = []
            import urllib.request
            init = urllib.request.urlopen(m["local"] + "v/init.mp4").read()
            ts = players._mdhd_timescale(init)
            for n in (1, 2, 3, k + 1):
                seg = urllib.request.urlopen(m["local"] + f"v/{n}.m4s").read()
                got.append(_fragment_times(seg))
            self.assertEqual([d / ts for _, d in got], [2.2] * 4)
            self.assertEqual([t / ts for t, _ in got[:3]], [0, 2.2, 4.4])
            self.assertAlmostEqual(got[3][0] / ts, k * 2.2, places=6)   # wrapped, the timeline goes on
        finally:
            if server is not None:
                server.shutdown()
                server.server_close()
            shutil.rmtree(tmp, ignore_errors=True)


# --------------------------------------------------------------------------- D-2: capabilities per class, session

class PerClassCapabilities(unittest.TestCase):
    def test_sends_per_class(self):
        per = {"D1": ["sgai-video-decoders"], "D4": []}
        self.assertEqual(job_for([], sends=per)[0]["sendsCapabilities"], ["sgai-video-decoders"])
        self.assertEqual(job_for([], sends=per, cls="D4")[0]["sendsCapabilities"], [])
        self.assertEqual(job_for([], sends=per, cls="legacy")[0]["sendsCapabilities"], [])

    def test_one_list_for_every_class_is_unchanged(self):
        self.assertEqual(behaviour.sends_of({"sends_capabilities": ["sgai-ad-audio"]}, "D3"), ["sgai-ad-audio"])
        self.assertEqual(behaviour.sends_of({}, "D3"), [])

    def test_session_is_passed_apart_from_the_class(self):
        row = {"sgai-video-decoders": 2, "sgai-image-over-video": 1, "sgai-html-over-video": 1,
               "sgai-custom-layout": 0, "sgai-ad-audio": 0}
        v = {"player_capabilities": {"D1": dict(row, session={"sgai-video-decoders": 1})}}
        caps, session = behaviour.capabilities_of(v, "D1")
        self.assertEqual(caps, row)
        self.assertEqual(session, {"sgai-video-decoders": 1})
        self.assertEqual(v["player_capabilities"]["D1"]["session"], {"sgai-video-decoders": 1})   # not consumed
        self.assertEqual(behaviour.capabilities_of({"player_capabilities": {"D1": row}}, "D1"), (row, None))
        self.assertEqual(behaviour.capabilities_of(v, "legacy"), (None, None))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_adapter_lays_the_session_over_the_class(self):
        """sgai.js's load() lays `sessionCapabilities` over the class profile
        after the class check (profiles.js), run on a stub page in node."""
        src = (BIN / "players" / "adapters" / "sgai.js").read_text()
        start = src.index("const profile = legacy ?")
        end = src.index("ref = new window.SgaiReference")
        body = src[start:end]
        prof = (ROOT / "reference-player" / "src" / "profiles.js").read_text()
        script = ("const window = {}; " + prof + "; const cfg = JSON.parse(require('fs').readFileSync(0,'utf8'));"
                  "const legacy = false; " + body + "; process.stdout.write(JSON.stringify(profile));")
        for session, want in ((None, 2), ({"sgai-video-decoders": 1}, 1)):
            cfg = {"klass": "D1", "capabilities": {"sgai-video-decoders": 2}, "sessionCapabilities": session,
                   "sendsCapabilities": []}
            p = subprocess.run(["node", "-e", script], input=json.dumps(cfg), capture_output=True, text=True,
                               timeout=30)
            prof_out = json.loads(p.stdout)
            self.assertEqual(prof_out["capabilities"]["sgai-video-decoders"], want, p.stderr)
            self.assertEqual(prof_out["problems"], [])


# --------------------------------------------------------------------------- N-4: defective media

DECLARED_2S = SUB_MPD   # SegmentTemplate@duration 2000 at timescale 1000


class RealDuration(unittest.TestCase):
    def test_plan_takes_the_real_duration(self):
        new, _ = players.rewrite(DECLARED_2S, "http://127.0.0.1:1/c/k1/")
        info = players.plan(new, "http://127.0.0.1:1/c/k1/", 2.2)["medias"][0][1]
        self.assertEqual(info[1], 2.2)
        self.assertEqual(players.plan(new, "http://127.0.0.1:1/c/k1/")["medias"][0][1][1], 2)

    def test_not_a_whole_frame_is_unservable(self):
        new, _ = players.rewrite(DECLARED_2S, "http://127.0.0.1:1/c/k1/")
        with self.assertRaises(players.Unservable):
            players.plan(new, "http://127.0.0.1:1/c/k1/", 2.25)
        with self.assertRaises(players.Unservable):
            players.plan(new, "http://127.0.0.1:1/c/k1/", players.CONTENT_S + 1)

    def test_cut_count_and_gop(self):
        self.assertEqual(players.cut_count(2.2), int(players.CONTENT_S // 2.2))
        self.assertEqual(players.cut_count(2), players.CONTENT_S // 2)
        self.assertEqual(players.Content.gop(2), players.FPS)
        self.assertEqual(players.Content.gop(2.2), 22)

    def test_defective_media_has_its_own_local_base(self):
        server = _FakeServer()
        media = behaviour.Media(server, "http://127.0.0.1:1")
        a = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd")
        b = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)
        c = media.add(SUB_MPD, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)
        self.assertNotEqual(a[0]["key"], b[0]["key"])
        self.assertEqual(b[0]["key"], c[0]["key"])
        self.assertEqual(server.mpds[b[0]["key"]][1]["medias"][0][1][1], 2.2)
        self.assertEqual(server.mpds[a[0]["key"]][1]["medias"][0][1][1], 2)

    def test_vector_fixture_override_reaches_the_media(self):
        v = {"timescale": 1000, "fixtures": [{"path": "ad.mpd", "real_segment_duration": 2200}, {"path": "main.mpd"}]}
        self.assertEqual(behaviour.real_durations(v), {"ad.mpd": 2.2})
        server = _FakeServer()
        media = behaviour.Media(server, "http://127.0.0.1:1")
        fx = Fixtures({"ad.mpd": "https://ads-cdn.example.com/b/ad/ad.mpd"}, {"ad.mpd": SUB_MPD})
        mm = behaviour.media_map_of(v, fx, media)
        self.assertEqual(server.mpds[mm[0]["key"]][1]["medias"][0][1][1], 2.2)
        v["fixtures"][0].pop("real_segment_duration")
        server = _FakeServer()
        mm = behaviour.media_map_of(v, fx, behaviour.Media(server, "http://127.0.0.1:1"))
        self.assertEqual(server.mpds[mm[0]["key"]][1]["medias"][0][1][1], 2)

    def test_one_prefix_two_ways_in_one_vector_is_unservable(self):
        v = {"timescale": 1000, "fixtures": [{"path": "a.mpd", "real_segment_duration": 2200}, {"path": "b.mpd"}]}
        fx = Fixtures({"a.mpd": "https://ads-cdn.example.com/b/ad/a.mpd", "b.mpd": "https://ads-cdn.example.com/b/ad/b.mpd"},
                      {"a.mpd": SUB_MPD, "b.mpd": SUB_MPD})
        with self.assertRaises(players.Unservable):
            behaviour.media_map_of(v, fx, behaviour.Media(_FakeServer(), "http://127.0.0.1:1"))


def _fragment_times(data: bytes) -> tuple[int, int]:
    """(tfdt, the sum of the sample durations) of a media segment's first
    traf, read from its boxes (tfhd default or trun per sample)."""
    def boxes(off, end):
        while off + 8 <= end:
            size, typ = struct.unpack(">I4s", data[off:off + 8])
            yield off, size, typ.decode("latin-1")
            off += size
    for o, sz, t in boxes(0, len(data)):
        if t != "moof":
            continue
        for to, ts_, tt in boxes(o + 8, o + sz):
            if tt != "traf":
                continue
            tfdt, default, total = None, None, 0
            for bo, bs, bt in boxes(to + 8, to + ts_):
                ver, flags = data[bo + 8], int.from_bytes(data[bo + 9:bo + 12], "big")
                if bt == "tfdt":
                    tfdt = struct.unpack(">Q" if ver == 1 else ">I", data[bo + 12:bo + (20 if ver == 1 else 16)])[0]
                elif bt == "tfhd":
                    p = bo + 16 + (8 if flags & 1 else 0) + (4 if flags & 2 else 0)
                    if flags & 8:
                        default = struct.unpack(">I", data[p:p + 4])[0]
                elif bt == "trun":
                    n = struct.unpack(">I", data[bo + 12:bo + 16])[0]
                    p = bo + 16 + (4 if flags & 1 else 0) + (4 if flags & 4 else 0)
                    step = sum(4 for f in (0x100, 0x200, 0x400, 0x800) if flags & f)
                    for _ in range(n):
                        total += struct.unpack(">I", data[p:p + 4])[0] if flags & 0x100 else default
                        p += step
            return tfdt, total
    raise AssertionError("no moof")


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg is not installed")
class RealDurationMedia(unittest.TestCase):
    """The served segments of a fixture declared at 2 s and really 2.2 s:
    each 2.2 s of media, each starting where the previous ended, and the
    content wrapping after its whole segments with the timeline going on."""

    def test_segments_are_really_2_2_s(self):
        base = Path(os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()) / "cto"
        base.mkdir(parents=True, exist_ok=True)
        tmp = Path(tempfile.mkdtemp(prefix="t06-media-", dir=base))
        server = None
        try:
            server = players._Server(players.Content(tmp))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            origin = f"http://127.0.0.1:{server.server_address[1]}"
            text = SUB_MPD.replace('width="960" height="540"', 'width="320" height="180"')
            media = behaviour.Media(server, origin)
            m = media.add(text, "https://ads-cdn.example.com/b/ad/ad.mpd", 2.2)[0]
            k = players.cut_count(2.2)
            got = []
            import urllib.request
            init = urllib.request.urlopen(m["local"] + "v/init.mp4").read()
            ts = players._mdhd_timescale(init)
            for n in (1, 2, 3, k + 1):
                seg = urllib.request.urlopen(m["local"] + f"v/{n}.m4s").read()
                got.append(_fragment_times(seg))
            self.assertEqual([d / ts for _, d in got], [2.2] * 4)
            self.assertEqual([t / ts for t, _ in got[:3]], [0, 2.2, 4.4])
            self.assertAlmostEqual(got[3][0] / ts, k * 2.2, places=6)   # wrapped, the timeline goes on
        finally:
            if server is not None:
                server.shutdown()
                server.server_close()
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
