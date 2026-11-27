#!/usr/bin/env python3
"""Tests for the legacy class of the behaviour battery (phase 12, T-04, D-1),
without Chromium: the legacy Player is the reference's skeleton with only the
families that declare `sixthEdition` (the linear one) and no compositor
(reference-player/src/sgai-reference.js), its linear family ignores the
`svta:ClickThrough` (sgai-linear.js), and the `sgai` adapter builds it for
`mode: 'legacy'` with no class profile and no capability disclosed, and
hands it the viewer's actions (bin/players/adapters/sgai.js). And the job
behaviour.py builds for the class `legacy` asks for that mode.

The scripts run under node in a stubbed page (no DOM, no dash.js): what is
measured is which families are constructed and what the adapter passes,
not playback. Playback is the battery's (`--behaviour --class legacy`,
opt-in, ADR 0087), which nothing here runs.

Run: python3 bin/test_reference_legacy.py   (re-runs itself under uv for
PyYAML; a few seconds)
"""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent
ROOT = BIN.parent
sys.path.insert(0, str(BIN))

if __name__ == "__main__":
    from conformance.deps import ensure_yaml
    ensure_yaml(os.path.abspath(__file__), sys.argv[1:])

from conformance import behaviour  # noqa: E402
from conformance.behaviour_compare import Fixtures  # noqa: E402

SRC = ROOT / "reference-player" / "src"
ADAPTER = BIN / "players" / "adapters" / "sgai.js"
SOURCE = ROOT / "spec-source"

# A page with nothing in it: just enough for the scripts to load and build.
STUBS = r"""
const vm = require('vm');
const fs = require('fs');
const node = () => ({ style: {}, dataset: {}, children: [], parentNode: { insertBefore() {} }, querySelectorAll: () => [], appendChild(c) { this.children.push(c); },
  insertBefore() {}, removeAttribute() {}, addEventListener() {}, getBoundingClientRect() {
    return { left: 0, top: 0, right: 960, bottom: 540, width: 960, height: 540 }; } });
const created = [];
const fakePlayer = () => { const p = { calls: [], updateSettings() {}, clearDefaultUTCTimingSources() {},
  on(ev) { p.calls.push(['on', ev]); }, initialize(...a) { p.calls.push(['initialize', ...a]); },
  pause() { p.calls.push(['pause']); }, play() { p.calls.push(['play']); },
  seek(t) { p.calls.push(['seek', t]); }, setPlaybackRate(r) { p.calls.push(['rate', r]); } };
  created.push(p); return p; };
const page = {
  console, Promise, URL, JSON, Math, Date, Number, String, Array, Object, Set, Map, WeakMap, Error,
  setInterval: () => 0, clearInterval() {}, setTimeout: () => 0, clearTimeout() {},
  performance: { now: () => 0 }, location: { href: 'http://h/harness.html' },
  document: {
    currentScript: { src: 'http://h/reference/sgai-reference.js' },
    head: { appendChild(s) { Promise.resolve().then(() => s.onload && s.onload()); } },
    body: node(), createElement: () => node(),
  },
  dashjs: { MediaPlayer: Object.assign(() => ({ create: fakePlayer }),
    { events: { ERROR: 'error', STREAM_INITIALIZED: 'streamInitialized', EVENT_MODE_ON_RECEIVE: 'r' } }),
    Debug: { LOG_LEVEL_NONE: 0 } },
};
page.window = page;
vm.createContext(page);
const load = (f) => vm.runInContext(fs.readFileSync(f, 'utf8'), page, { filename: f });
const out = (o) => process.stdout.write(JSON.stringify(o));
"""


def node(script: str) -> dict:
    p = subprocess.run(["node", "-e", STUBS + script], capture_output=True, text=True, timeout=30)
    if p.returncode != 0:
        raise AssertionError(p.stderr)
    return json.loads(p.stdout)


def js(path: Path) -> str:
    return json.dumps(str(path))


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Skeleton(unittest.TestCase):
    """sgai-reference.js with three fake families: one 6th-edition, one not,
    one whose marker is not `true`."""

    SCRIPT = """
    load(%s);
    page.SgaiCompositor = class { constructor(ref) { ref.compositor = this; } };
    class Linear { static sixthEdition = true; constructor(ref) { this.ref = ref; } }
    class NonLinear { constructor(ref) { this.ref = ref; } act(a) { return a.do === 'pause' ? { done: 'pause ad' } : null; } }
    class Truthy { static sixthEdition = 'yes'; constructor(ref) {} }
    page.SGAI_FAMILIES = [Linear, NonLinear, Truthy];
    const log = [];
    const ref = new page.SgaiReference({ container: page.document.createElement(), video: page.document.createElement(),
      profile: { klass: 'x', capabilities: null, problems: [] }, log: (t, d) => log.push([t, d]), legacy: %s });
    ref.start('http://h/main.mpd', NaN).then(() => out({
      legacy: ref.legacy, families: ref.families.map((f) => f.constructor.name),
      compositor: !!ref.compositor, pause: ref.act({ do: 'pause' }),
      initialized: ref.player.calls.some((c) => c[0] === 'initialize'),
      logged: log.filter((e) => e[0] === 'families').map((e) => e[1]) }));
    """

    def run_ref(self, legacy):
        return node(self.SCRIPT % (js(SRC / "sgai-reference.js"), json.dumps(legacy)))

    def test_legacy_constructs_only_the_sixth_edition_families(self):
        r = self.run_ref(True)
        self.assertTrue(r["legacy"])
        self.assertEqual(r["families"], ["Linear"])
        self.assertTrue(r["initialized"])

    def test_legacy_has_no_compositor(self):
        self.assertFalse(self.run_ref(True)["compositor"])

    def test_legacy_pause_reaches_the_primary_not_a_non_linear_family(self):
        self.assertEqual(self.run_ref(True)["pause"], {"done": "primary paused"})

    def test_sgai_mode_constructs_every_family_in_order(self):
        r = self.run_ref(False)
        self.assertFalse(r["legacy"])
        self.assertEqual(r["families"], ["Linear", "NonLinear", "Truthy"])
        self.assertTrue(r["compositor"])
        self.assertEqual(r["pause"], {"done": "pause ad"})

    def test_the_families_built_are_logged(self):
        self.assertEqual(self.run_ref(True)["logged"], [{"legacy": True, "families": ["Linear"]}])

    def test_legacy_absent_is_sgai(self):
        script = self.SCRIPT.replace(", legacy: %s });", " });") % js(SRC / "sgai-reference.js")
        r = node(script)
        self.assertFalse(r["legacy"])
        self.assertEqual(len(r["families"]), 3)


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class RealFamilies(unittest.TestCase):
    """The families of reference-player/src/ as they are: which one the legacy
    Player builds, and the linear family's ClickThrough switch."""

    def test_only_the_linear_family_is_sixth_edition(self):
        r = node(f"""
        load({js(SRC / 'sgai-click.js')}); load({js(SRC / 'sgai-linear.js')}); load({js(SRC / 'sgai-nonlinear.js')});
        out(page.SGAI_FAMILIES.map((F) => [F.name, F.sixthEdition === true]));
        """)
        self.assertEqual(r, [["SgaiLinear", True], ["SgaiNonLinear", False]])

    CLICK = """
    load(%s); load(%s);
    page.SgaiClick.parse = () => ({ uri: 'http://c/', tracking: [] });
    const L = page.SGAI_FAMILIES[0];
    const mk = (legacy) => new L({ video: page.document.createElement(), log() {}, legacy });
    out({ legacy: mk(true).clickOf({}, 'http://h/list.mpd'), sgai: mk(false).clickOf({}, 'http://h/list.mpd') });
    """

    def test_linear_ignores_the_clickthrough_only_in_legacy(self):
        r = node(self.CLICK % (js(SRC / "sgai-click.js"), js(SRC / "sgai-linear.js")))
        self.assertIsNone(r["legacy"])
        self.assertEqual(r["sgai"], {"uri": "http://c/", "tracking": []})

    def test_the_list_mpd_reads_its_click_through_the_switch(self):
        # the only place the linear family reads the extension goes through clickOf
        text = (SRC / "sgai-linear.js").read_text(encoding="utf-8")
        self.assertEqual(text.count("SgaiClick.parse("), 1)
        self.assertIn("this.ref.legacy ? null : SgaiClick.parse(", text)
        self.assertIn("click: this.clickOf(p, E.uri)", text)


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Adapter(unittest.TestCase):
    """bin/players/adapters/sgai.js: what it hands the reference per mode."""

    SCRIPT = """
    let got = null;
    page.SGAI_CLOCK = { SessionClock: class { constructor() { this.origin = null; } } };
    page.SGAI_PROFILES = { profileFor: (k, c) => ({ klass: k, capabilities: Object.assign({ from: 'profileFor' }, c), problems: [] }) };
    page.SgaiReference = class { constructor(o) { got = o; this.acts = []; }
      start() { this.player = page.dashjs.MediaPlayer().create(); }
      act(a) { this.acts.push(a.do); return { done: 'ref ' + a.do }; } };
    load(%s);
    const A = page.SGAI_ADAPTER;
    A.configure(%s);
    const errors = [];
    A.load(page.document.createElement(), 'http://h/main.mpd', { error: (...a) => errors.push(a) }).then(() => {
      const acted = A.act({ do: 'pause' });
      out({ legacy: got.legacy, profile: got.profile, acted,
        errorHooked: got && created[0].calls.some((c) => c[0] === 'on' && c[1] === 'error') });
    });
    """

    def run_adapter(self, cfg):
        return node(self.SCRIPT % (js(ADAPTER), json.dumps(cfg)))

    def test_legacy_builds_the_reference_as_legacy(self):
        r = self.run_adapter({"mode": "legacy", "klass": "legacy", "capabilities": {"sgai-video-decoders": 2},
                              "sendsCapabilities": ["sgai-video-decoders"]})
        self.assertIs(r["legacy"], True)
        self.assertEqual(r["profile"], {"klass": "legacy", "capabilities": None, "problems": [],
                                        "sendsCapabilities": []})
        self.assertTrue(r["errorHooked"])

    def test_legacy_actions_go_through_the_reference(self):
        r = self.run_adapter({"mode": "legacy", "klass": "legacy"})
        self.assertEqual(r["acted"], {"done": "ref pause"})

    def test_sgai_mode_is_unchanged(self):
        r = self.run_adapter({"mode": "sgai", "klass": "D3", "capabilities": {"sgai-custom-layout": 1},
                              "sendsCapabilities": ["sgai-video-decoders"]})
        self.assertIs(r["legacy"], False)
        self.assertEqual(r["profile"]["klass"], "D3")
        self.assertEqual(r["profile"]["capabilities"], {"from": "profileFor", "sgai-custom-layout": 1})
        self.assertEqual(r["profile"]["sendsCapabilities"], ["sgai-video-decoders"])
        self.assertFalse(r["errorHooked"])
        self.assertEqual(r["acted"], {"done": "ref pause"})


class Job(unittest.TestCase):
    """behaviour.py's job for the class `legacy` asks the adapter for the
    legacy mode, with no capabilities and nothing disclosed, whatever the
    vector's rows say."""

    MPD = ('<?xml version="1.0"?><MPD xmlns="urn:mpeg:dash:schema:mpd:2011" type="static" '
           'mediaPresentationDuration="PT10S"><Period id="p"/></MPD>')

    def job(self, cls):
        fx = Fixtures({"main.mpd": "https://sgai-entry.invalid/main.mpd"}, {"main.mpd": self.MPD})
        v = {"timescale": 1000, "play_from": 0, "observe_until": 1000, "entry": "main.mpd", "aps": [],
             "player_capabilities": {"D1": {"sgai-video-decoders": 2}, "legacy": {"predates_spec": True}},
             "sends_capabilities": ["sgai-video-decoders"]}
        return behaviour.build_job("j1", v, fx, [], cls, [], SOURCE)

    def test_legacy_job(self):
        job = self.job("legacy")
        self.assertEqual((job["mode"], job["klass"], job["capabilities"], job["sendsCapabilities"]),
                         ("legacy", "legacy", None, []))

    def test_a_class_job_is_sgai(self):
        job = self.job("D1")
        self.assertEqual((job["mode"], job["klass"], job["capabilities"], job["sendsCapabilities"]),
                         ("sgai", "D1", {"sgai-video-decoders": 2}, ["sgai-video-decoders"]))


if __name__ == "__main__":
    unittest.main()
