"""The mutants of T-02 family 1: each a copy of reference-player/src/ with
exact-string replacements (each must match once). Usage:
  python3 mutate.py OUT_DIR NAME     # writes OUT_DIR/NAME/ (a full copy of src/)
The real reference is never edited."""
import shutil, sys
from pathlib import Path

L, N = "sgai-linear.js", "sgai-nonlinear.js"
MUTANTS = {
    # N-4: a Player on dash.js without the append window that ends an ad when its media ends.
    "R4.5-ended": [
        (L, "      if (seg > 0) p.updateSettings({ streaming: { delay: { liveDelay: seg } } });",
            "      if (seg > 0) p.updateSettings({ streaming: { delay: { liveDelay: seg } } });\n"
            "      p.updateSettings({ streaming: { buffer: { useAppendWindow: false } } });"),
        (L, "(part.video.ended || part.video.currentTime >= part.duration - EPS)", "(part.video.ended)"),
        (N, "        p.updateSettings({ debug: { logLevel: dashjs.Debug.LOG_LEVEL_NONE } });\n        p.clearDefaultUTCTimingSources();",
            "        p.updateSettings({ debug: { logLevel: dashjs.Debug.LOG_LEVEL_NONE } });\n"
            "        p.updateSettings({ streaming: { buffer: { useAppendWindow: false } } });\n        p.clearDefaultUTCTimingSources();"),
        (N, "      const k = x.plan.findIndex((p) => x.slotT >= p.start - 1e-6 && x.slotT < p.start + p.shown - 1e-6);",
            "      { const q = x.plan[x.k]; if (q && x.el && x.el.sgaiPlayer && !x.el.ended && x.slotT >= q.start + q.shown - 1e-6) q.shown = x.slotT - q.start + 0.05; }\n"
            "      const k = x.plan.findIndex((p) => x.slotT >= p.start - 1e-6 && x.slotT < p.start + p.shown - 1e-6);"),
    ],
    # N-5: §5.16.2.2.5 step 1a read literally (phase 11 T-05 M21).
    "R1.7-reset": [
        (L, "      // The queue is not reset here", "      this.resetQueue('terminate');\n      // The queue is not reset here"),
    ],
    # N-6: an event fires only strictly before the end of its Period.
    "R1.8-strict": [
        (L, "        if (cb.done || cb.at > upTo + 0.001) continue;",
            "        if (cb.done || cb.at > upTo + 0.001 || cb.at >= part.duration) continue;"),
    ],
    # N-7: the loop's latency taken as a late start (phase 11 T-08 M1).
    "R4.12-M1": [
        (L, "reached >= cur.duration - Math.max(EPS, alt.lag) ? cur.duration : reached", "reached"),
    ],
    # N-10 (T-03's marking, to isolate the SHOULD fields): an alternative MPD
    # that is not a List MPD is `alternative`; the slate still starts at its
    # live edge minus one segment, as today.
    "alt": [
        (L, "      v.dataset.sgaiElement = 'ad';", "      v.dataset.sgaiElement = this.importedUri ? 'ad' : 'alternative';"),
    ],
}
# N-9: `alt` plus a live alternative started at its live edge minus the
# primary's live delay (R1.9), a stand-in for T-03 to see the SHOULD fields pass.
MUTANTS["alt-aligned"] = MUTANTS["alt"] + [
    (L, "      if (seg > 0) p.updateSettings({ streaming: { delay: { liveDelay: seg } } });",
        "      const mainDelay = f.player && f.player.getTargetLiveDelay ? f.player.getTargetLiveDelay() : NaN;\n"
        "      if (seg > 0) p.updateSettings({ streaming: { delay: { liveDelay: mainDelay > 0 ? mainDelay : seg } } });"),
    (L, "          if (!inLast) p.seekToOriginalLive();", "          p.seekToOriginalLive();"),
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
