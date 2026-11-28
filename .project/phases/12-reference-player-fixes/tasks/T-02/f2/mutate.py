"""The mutants of T-02 family 2: each a copy of reference-player/src/ with
exact-string replacements (each must match once). Usage:
  python3 mutate.py OUT_DIR NAME     # writes OUT_DIR/NAME/ (a full copy of src/)
The real reference is never edited."""
import shutil, sys
from pathlib import Path

C, L, N = "sgai-compositor.js", "sgai-linear.js", "sgai-nonlinear.js"
MUTANTS = {
    # N-1: R12.5's shares read as SIDE, not as the table's rectangles.
    "side": [
        (C, "const L_SIDE = Math.sqrt(0.60) * 100;", "const L_SIDE = 60;"),
    ],
    # N-2: no offset honoured: every window resolved as soon as it is known.
    "early": [
        (N, "      this.ERT = num(a('earliestResolutionTimeOffset'), 60 * ts) / ts;", "      this.ERT = 3600;"),
    ],
    # N-2 (T-03's reading, a stand-in): a pause window with offset 0 is
    # pre-resolved from its start, like any other offset.
    "preload": [
        (N, "      if (!(w.ERT > 0)) return;\n", ""),
    ],
    # N-2: the paused frame blanked (transparent) from the pause until an ad
    # is shown or the viewer resumes.
    "blank": [
        (N, "      else this.player.pause();", "      else this.player.pause();\n      this.main.style.opacity = '0';"),
        (N, "      slot.el = el;\n", "      slot.el = el;\n      this.main.style.opacity = '';\n"),
        (N, "    closePause(why) {\n", "    closePause(why) {\n      this.main.style.opacity = '';\n"),
    ],
    # N-2: a pause whose resolution never came ends the pause.
    "resume-on-fail": [
        (N, "        if (r.failed) { slot.i += 1; this.tryPauseWindow(slot); return; }",
            "        if (r.failed) { this.player.play(); slot.i += 1; this.tryPauseWindow(slot); return; }"),
    ],
    # N-3: the event at the trim instant is not dispatched (strictly before).
    "edge-strict": [
        (N, "      const limit = Math.min(upTo, p.shown) + 1e-6;", "      const limit = Math.min(upTo, p.shown) - 1e-3;"),
    ],
    # N-3: a trimmed ad's events up to 0.5 s past the trim are dispatched.
    "edge-past": [
        (N, "      const limit = Math.min(upTo, p.shown) + 1e-6;",
            "      const limit = (upTo >= p.shown - 1e-6 ? p.shown + 0.5 : upTo) + 1e-6;"),
    ],
    # N-3 (R6.5): one @id scope for the whole document, not per candidate.
    "doc-scope": [
        (N, "      if (!p.beacons) p.beacons = { next: 0, seen: new Set() };",
            "      if (!p.beacons) p.beacons = { next: 0, seen: (this.docSeen = this.docSeen || new Set()) };"),
    ],
    # N-3 (R6.5, R13.1): no de-duplication by @id inside a candidate.
    "no-dedupe": [
        (N, "        if (keys.some((k) => st.seen.has(k))) {", "        if (false) {"),
    ],
    # N-3 (T-03's reading, a stand-in): a seek whose origin and destination
    # both lie in a window's range keeps its execution (R34.6): the slot
    # timeline jumps with the content, nothing is requested, and the callback
    # events are dispatched again as the base does (§5.10.2.4): those at or
    # after the landing point, and at once those whose @duration holds it.
    "inner-seek": [
        (N, "        out.push({ id: ev.getAttribute('id'), at: (num(ev.getAttribute('presentationTime'), 0) - pto) / ts, url });",
            "        out.push({ id: ev.getAttribute('id'), at: (num(ev.getAttribute('presentationTime'), 0) - pto) / ts, url, dur: num(ev.getAttribute('duration'), 0) / ts });"),
        (N, "        const b = bs[st.next++];\n", "        const b = bs[st.next++];\n        if (st.skip && st.skip.has(st.next - 1)) continue;\n"),
        (N, """      for (const x of this.execs.slice()) if (x.w.tl.main) this.endExec(x, 'seek');
      for (const w of this.windows.values()) {
        if (!w.tl.main) continue;""", """      const from = this.main.currentTime, kept = new Set();
      for (const x of this.execs.slice()) {
        if (!x.w.tl.main) continue;
        const w = x.w;
        if (from >= w.PT - 1e-6 && from < w.end && to >= w.PT - 1e-6 && to < w.end) {
          kept.add(w);
          x.slotT += to - from;
          for (const p of x.plan) {
            if (!p.beacons) continue;
            const t = x.slotT - p.start;
            p.beacons = { next: 0, seen: new Set(), skip: new Set() };
            p.c.beacons.forEach((b, i) => { if (b.at + (b.dur || 0) < t - 1e-6) p.beacons.skip.add(i); });
          }
          this.log('nonlinear:inner-seek', { key: w.key, from, to, slotT: x.slotT });
          continue;
        }
        this.endExec(x, 'seek');
      }
      for (const w of this.windows.values()) {
        if (!w.tl.main || kept.has(w)) continue;"""),
    ],
    # N-12: the pause slot's timeline advances at the primary's playback rate.
    "slot-rate": [
        (N, "      const t = (now() - slot.t0) / 1000;", "      const t = (now() - slot.t0) / 1000 * (this.main.playbackRate || 1);"),
    ],
    # N-12: the passes of `repeat` are one presentation: beacons once.
    "repeat-once": [
        (N, "      if (!p.beacons) p.beacons = { next: 0, seen: new Set() };\n      const st = p.beacons;",
            "      if (!p.c.st) p.c.st = { next: 0, seen: new Set() };\n      const st = p.c.st;"),
    ],
    # N-12 (R13.3): the pass cut by the resume dispatches its remaining events.
    "cut-late": [
        (N, "    closePause(why) {\n      const slot = this.pauseSlot;\n",
            "    closePause(why) {\n      const slot = this.pauseSlot;\n"
            "      if (slot && slot.plan && slot.plan[slot.k]) this.beacons(slot.plan[slot.k], 1e9, slot.w.key);\n"),
    ],
    # N-12: an ad's beacons measured from the slot's start, not its stretch.
    "seq-from-slot": [
        (N, "        this.beacons(slot.plan[k], t - slot.plan[k].start, slot.w.key);",
            "        this.beacons(slot.plan[k], t, slot.w.key);"),
    ],
    # N-12: the dismissal delay restarted with each ad of the sequence.
    "dismiss-per-ad": [
        (N, "      if (slot.firstShown === undefined) slot.firstShown = now();", "      slot.firstShown = now();"),
    ],
}

# N-3: `inner-seek` with the slot clock brought up to the seek's origin
# before the shift (`inner-seek` loses the time since its last tick, so
# the slot never reaches an event at the span's end).
MUTANTS["inner-seek-acc"] = MUTANTS["inner-seek"] + [
    (N, "          kept.add(w);\n          x.slotT += to - from;",
        "          kept.add(w);\n          x.slotT += this.accrue(x);\n          x.slotT += to - from;"),
]

def main(out, name):
    src = Path(__file__).resolve().parents[6] / "reference-player" / "src"
    dst = Path(out) / name
    shutil.copytree(src, dst)
    for f, old, new in MUTANTS[name]:
        p = dst / f
        s = p.read_text()
        assert s.count(old) == 1, (name, f, old[:60], s.count(old))
        p.write_text(s.replace(old, new))
    print(dst)

if __name__ == "__main__":
    main(*sys.argv[1:])
