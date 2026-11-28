"""Before (phase 11) -> now, per job, for T-08.

Before, per job: the 'final' column of phase 11 T-09 final/run2/before-after.md
when the job was re-run there; else the job's lines in the T-09 battery's
full log (battery/full-log/behaviour.log). Each before carries the file:line
it was read from. Now: the behaviour.log of every T-08 run given.

usage: python3 compare.py logs/run*/behaviour.log > table.md
"""
import re, sys
from collections import Counter, defaultdict
from pathlib import Path

P11 = Path(".project/phases/11-reference-player/tasks/T-09")
BA = P11 / "final/run2/before-after.md"
FULL = P11 / "battery/full-log/behaviour.log"
LINE = re.compile(r"^(PASS|FAIL|NOT_VERIFIABLE|NOT_APPLICABLE|SHOULD_NOT_MET)\s+"
                  r"(\S+(?: (?:D\d|legacy)(?: \[[^\]]+\])?)?)\s+([a-z_]+)\s+(.*)$")
ORDER = ["FAIL", "SHOULD_NOT_MET", "NOT_VERIFIABLE", "NOT_APPLICABLE", "PASS"]


def fmt(c: Counter) -> str:
    return ", ".join(f"{c[k]} {k}" for k in ORDER if c[k])


def parse_log(path: Path):
    jobs = defaultdict(lambda: {"c": Counter(), "fail": [], "lines": []})
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = LINE.match(line)
        if not m or m.group(3) == "criterion":
            continue
        v, subj, field, _ = m.groups()
        j = jobs[subj.strip()]
        j["c"][v] += 1
        j["lines"].append(n)
        if v in ("FAIL", "SHOULD_NOT_MET"):
            j["fail"].append(f"{field} {v}")
    return jobs


def parse_ba():
    out = {}
    for n, line in enumerate(BA.read_text(encoding="utf-8").splitlines(), 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or not re.match(r"^(UC-|R)\d", cells[0]):
            continue
        c = Counter()
        for part in cells[2].split(","):
            k = part.strip().split(" ", 1)
            if len(k) == 2 and k[0].isdigit():
                c[k[1]] += int(k[0])
        out[cells[0]] = (c, cells[3], f"{BA}:{n}")
    return out


def main(argv):
    ba = parse_ba()
    full = parse_log(FULL)
    now = {}
    src = {}
    for p in argv:
        for subj, j in parse_log(Path(p)).items():
            now[subj] = j
            src[subj] = f"{p}:{j['lines'][0]}"
    print("| Job | Phase 11 | Phase 11 source | Now | Now FAIL/SNM fields | Now source |")
    print("|---|---|---|---|---|---|")
    tot_b, tot_n = Counter(), Counter()
    def key(s):
        return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]
    for subj in sorted(now, key=key):
        n = now[subj]
        if subj in ba:
            bc, _, bsrc = ba[subj]
        elif subj in full:
            bc = full[subj]["c"]
            ls = full[subj]["lines"]
            bsrc = f"{FULL}:{ls[0]}-{ls[-1]}"
        else:
            bc, bsrc = None, "(no job in phase 11)"
        if bc:
            tot_b.update(bc)
        tot_n.update(n["c"])
        print(f"| {subj} | {fmt(bc) if bc else '—'} | `{bsrc}` | {fmt(n['c'])} | {', '.join(n['fail'])} | `{src[subj]}` |")
    gone = [s for s in list(ba) + list(full) if s not in now and any(s.startswith(p + " ") for p in PREFIXES)]
    print()
    print(f"Totals over the jobs run now: before {fmt(tot_b)} ; now {fmt(tot_n)} ; jobs now {len(now)}, of which with a before {sum(1 for s in now if s in ba or s in full)}")
    print()
    print("Phase-11 jobs of the same vectors that no longer exist:")
    for s in sorted(set(gone), key=key):
        b = ba[s][0] if s in ba else full[s]["c"]
        print(f"- {s}: {fmt(b)} (`{ba[s][2] if s in ba else FULL}`)")


PREFIXES = []
if __name__ == "__main__":
    args = sys.argv[1:]
    if "--vectors" in args:
        i = args.index("--vectors")
        PREFIXES = args[i + 1].split(",")
        args = args[:i] + args[i + 2:]
    main(args)
