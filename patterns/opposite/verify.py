"""Audit 35X and 53X when 96 occupies the region of 108."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
from check import core, leaves, start, test
from full331.audit import audit


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired"}
    pair = sys.argv[3]
    assert pair in ("35", "53")
    x, y = map(int, pair)
    paths = sorted((here / pair).glob("*.gz"))
    visits = Counter()
    for z, e, t in product((0, 1, 3, 5), (0, 1, 3, 5), (0, 3)):
        for key, mult in leaves().items():
            branch = "XE"
            if key in ("1010Y", "1110Y"):
                branch = "ES" if z >= 3 else f"{z}E"
            visits[f"{pair}{branch}-{key}"] += mult
    assert {p.stem for p in paths} == set(visits) and len(paths) == 18
    assert sum(visits.values()) == 32 * 512
    print(
        "files",
        len(paths),
        "nominal assignments",
        32,
        "extensions",
        sum(visits.values()),
        flush=True,
    )
    start(*map(Path, sys.argv[1:3]))
    gaps = {}
    jobs = set()
    tests = special = 0
    for p in paths:
        cut, key = p.stem.split("-")
        labels = set(core.retained(cut))
        assert not {96, 108, 162} & labels and {192, 256} <= labels
        assert (486 in labels) == (cut[2:] in ("XE", "ES"))
        for z in (0, 1, 3, 5):
            (w, j), fees = core.geometry(cut, z, 1, 0)
            assert set(fees) == labels and j == 5
            widths = {
                0: [128] * 81,
                1: [128] * 81,
                3: [48] * 27 + [16] * 27,
                5: [48] * 54,
            }[z]
            deleted = 9 * (z == x) + 3 * (z == y) + (str(z) == cut[2])
            assert w == tuple(v - 8 * (z == x) for v in widths[deleted:])
        n, gaps[p.stem] = test(p)
        print(p.stem, n, gaps[p.stem], flush=True)
        tests += n
        for k, _ in json.load(gzip.open(p)):
            if k[0] != "p":
                continue
            req, flag = core.request(cut, k, key)
            special += flag
            z, l, u = k[1:4]
            if z < 2:
                jobs.add((z, l, u, key[:4], req[1], len(req[0][0])))
    print(
        "tests",
        tests,
        "special",
        special,
        "minimum",
        min(gaps, key=gaps.get),
        min(gaps.values()),
    )
    print("sets of widths", len(jobs))
    for job in sorted(jobs):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
