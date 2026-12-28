"""Comparisons with one of 81 rows removed from the region of 30."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

from replay import core, verifier, decode, audit, shapes, virtual, corrected

here = Path(__file__).resolve().parent / "D"


def files():
    expected = {
        (branch, f"{grid}-{key}-{flags}")
        for grid in ("330D", "550D")
        for key, triples, alternatives in (
            ("1010Y", ("ESL", "ESS"), ("H0", "G270", "G150")),
            ("1110Y", ("ELL", "ESL", "ESS"), ("H1", "Q1", "Q3")),
        )
        for flags, branch in product(triples, alternatives)
    }
    paths = sorted(here.glob("*/*.gz"))
    assert {(p.parent.name, p.stem) for p in paths} == expected and len(paths) == 30
    return paths


def price(req, flag, branch, pos):
    if branch == "G270" and pos[0] == 0:
        assert not flag and len(req[0][0]) == 80
        full = core.compute_price((req, flag))
        other = virtual(req, branch)
        assert full.keys() == other.keys()
        return {m: (45 * v + 8 * other[m] + 52) // 53 for m, v in full.items()}
    if branch == "G150":
        return corrected(req, flag, "G150", pos, vertical=True)
    return core.compute_price((req, flag))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    for g in ("330D", "550D"):
        shapes(g)
    widths = set()
    tests = special = 0
    margins = {}
    for path in files():
        branch = path.parent.name
        cut, key, flags = decode(path)
        cert = json.load(gzip.open(path))
        jobs = {}
        count = 0
        for k, v in cert:
            if k[0] != "p":
                continue
            count += 1
            req, flag = core.request(cut, k, key)
            special += flag
            z, l, u = k[1:4]
            if z < 2:
                widths.add((z, l, u, key[:4], req[1], len(req[0][0]), True))
            val = price(req, flag, branch, (z, l, u))
            if (req, flag) in jobs:
                assert jobs[req, flag] == val
            jobs[req, flag] = val
        assert flags[0] == "E" and count > 0
        gap = core.check(
            cut,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            short_row=branch if branch[0] in "HQ" else None,
        )
        assert gap > 0
        margins[branch, path.stem] = gap
        print(branch, path.stem, count, gap, flush=True)
        tests += count
    print("tests", tests, "special", special, "minimum", min(margins.values()))
    print("virtual prices", virtual.cache_info().misses, "widths", len(widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
