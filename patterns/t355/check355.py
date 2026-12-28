"""Verify every orientation and parity triple of 355T except 1110Y-LSL."""

from collections import Counter
import gzip, json, sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier
from full331.audit import audit


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    files = sorted(here.glob("*.gz"))
    counts = Counter()
    for path in files:
        cut, key, *suffix = path.stem.split("-")
        assert cut == "355T"
        mask = verifier.parities(suffix)
        for args in product("LS", repeat=3):
            if all(p is None or p == a for p, a in zip(mask, args)):
                counts[key, "".join(args)] += 1
    expected = Counter(
        (k, "".join(args))
        for k in verifier.leaves()
        for args in product("LS", repeat=3)
    )
    assert expected.pop(("1110Y", "LSL")) == 1
    assert counts == expected and len(files) == 31
    print("verified partition excluding 1110Y-LSL", len(expected), "of", 14 * 8)
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = {}
    jobs = set()
    tests = special = 0
    for p in files:
        cut, key, *suffix = p.stem.split("-")
        n, gaps[p.stem] = verifier.test(p)
        print(p.stem, n, gaps[p.stem], flush=True)
        tests += n
        for k, _ in json.load(gzip.open(p)):
            if k[0] != "p":
                continue
            req, flag = verifier.core.request(cut, k, key)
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
