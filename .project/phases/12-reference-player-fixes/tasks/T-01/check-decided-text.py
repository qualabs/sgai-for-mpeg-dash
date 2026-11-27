#!/usr/bin/env python3
"""Every text DESIGN.md decides verbatim is in context/ (or the v13 roadmap), word for word.

    check-decided-text.py [--context DIR] [--roadmap FILE]

Reads DESIGN.md beside this folder's parent: every blockquote of the "Decisiones
de norma" section, and the inline *"..."* quotes named in INLINE (the ones the
design gives as the new text). Each is whitespace-normalised and searched as a
substring of the whitespace-normalised target. Exit 0: all found; 1: one is
missing (printed); 2: DESIGN.md does not have what this script expects.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[1] / "DESIGN.md"
PROJECT = HERE.parents[4]

# (marker in DESIGN, which *"..."* after it (1-based), target)
INLINE = [
    ("R36.1: sale", 2, "03"),
    ("R36.8 nuevo (Player):", 1, "03"),
    ("R13.1: sale", 2, "03"),
    ("R13.3 queda en lo que DASH no define:", 1, "03"),
    ("R34.6 suma sólo:", 1, "03"),
    ("R13.9 nuevo (spec document):", 1, "03"),
    ("escribe así:", 1, "04"),
    ("R32.1 `repeat` suma", 1, "03"),
    ("Spec §3.1, la parte de pausa, pasa a:", 1, "roadmap"),
]
EXPECTED_BLOCKQUOTES = 7  # R4.5, UC-23, R1.7, R1.8, R4.12, the transitions note, R1.9


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main(argv):
    ctx = Path(argv[argv.index("--context") + 1]) if "--context" in argv else PROJECT / "context"
    rm = Path(argv[argv.index("--roadmap") + 1]) if "--roadmap" in argv else PROJECT / ".project/roadmap/major-build-v13/DESIGN.md"
    d = DESIGN.read_text(encoding="utf-8")
    sec = d[d.index("## Decisiones de norma"):d.index("## Decisiones de ejecución")]
    targets = {"03": norm((ctx / "03-requirements.md").read_text(encoding="utf-8")),
               "04": norm((ctx / "04-use-cases.md").read_text(encoding="utf-8")),
               "roadmap": norm(rm.read_text(encoding="utf-8"))}
    quotes = []
    blocks, cur = [], []
    for line in sec.split("\n"):
        m = re.match(r"^\s*>( ?)(.*)$", line)
        if m:
            cur.append(m.group(2))
        elif cur:
            blocks.append("\n".join(cur)); cur = []
    if len(blocks) != EXPECTED_BLOCKQUOTES:
        print(f"cannot tell: {len(blocks)} blockquotes in DESIGN, expected {EXPECTED_BLOCKQUOTES}")
        return 2
    for b in blocks:
        quotes.append(("blockquote", "04" if b.lstrip().startswith("### UC-23") else "03", b))
    for marker, nth, tgt in INLINE:
        i = sec.find(marker)
        if i < 0:
            print(f"cannot tell: marker {marker!r} not in DESIGN"); return 2
        spans = re.findall(r'\*"(.*?)"\*', sec[i:], re.S)
        quotes.append((f"{marker} #{nth}", tgt, spans[nth - 1]))
    missing = 0
    for label, tgt, q in quotes:
        q = norm(q)
        ok = q in targets[tgt]
        missing += not ok
        print(f"{'FOUND  ' if ok else 'MISSING'} {tgt:7} {label[:40]:40} {q[:70]}…")
    print(f"{len(quotes) - missing}/{len(quotes)} decided texts found verbatim")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
