"""Exclude 1100Y with the third of 198, the ninth of 378 and the digit of 60."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from large1102.verify import core, verifier, shapes, grids
from full331.audit import entry
from join210.audit import mean
from g333.confirm import finish
from fine70.replay import virtual

ordinary, original = core.weights, core.low
key = "1100Y"


@cache
def marks(z):
    if z == 0:
        return {tuple((False, False, False, y == 0) for y in range(9))}
    assert z == 1
    return {
        tuple(sorted((y % 3 == 0, y % 3 == t, y == w, False) for y in range(9)))
        for t, w in product(range(3), range(9))
    }


@cache
def widths(z, l, u, k, caps, n, *args, **kw):
    assert k == "1100" and kw["align112"] and n in (80, 81)

    @cache
    def band(at126, at198, at378, at270):
        qs = range(u, 8, 2 ** (l - 1))
        row = []
        for q in qs:
            a = Q(
                208
                + 240 * (z == 0)
                + 40 * (q % 2 == 0)
                + 200 * (z == 0 and q % 2 == 1)
                + 200 * (q % 4 == 1)
                + 200 * at270,
                1000,
            )
            b = Q((q % 2 == 0) + (q == 0) + z + at126 + at378, 7)
            c = Q(1 + z + at198, 11)
            row.append(entry((a, b, c), caps, z, 2 - z + (q % 4 == 1)))
        out = {}
        for bits in row[0]:
            vals = sorted((r[bits] for r in row), reverse=True)
            for i in range(1 if bits is None else l, 5):
                w = 2 ** (4 - max(i, l))
                left = 0 if bits is None else w // 2
                out[i, bits] = mean(vals[left:w])
        return out

    high, pure = Counter(), Counter()
    for marks9 in marks(z):
        rows = [band(*r) for r in marks9]
        for i, bits in rows[0]:
            vals = sorted(r[i, bits] for r in rows)
            count = 9 if bits is None else 6
            result = (9 * sum(vals[:count]) - (81 - n) * vals[0]) / (
                9 * count - (81 - n)
            )
            target = pure if bits is None else high
            index = (i,) if bits is None else (i, bits)
            target[index + (False,)] = max(target[index + (False,)], vals[-1])
            target[index + (True,)] = max(target[index + (True,)], result)
    return high, pure


@cache
def price(pair, z, l, u, branch):
    req, flag = pair
    if branch == "G" and z == 0 and (l == 1 or u % 2):
        assert not flag
        return finish.even_half(req, l == 1)
    full = core.compute_price(pair)
    if branch == "J" and z == 0:
        assert not flag
        lower = min(
            448 + 40 * (q % 2 == 0) + 200 * (q % 2) + 200 * (q == 1)
            for q in range(u, 4, 2 ** (l - 1))
        )
        if req[1][0] <= lower:
            alt = virtual(req, "G150")
            assert alt.keys() == full.keys()
            return {m: (3 * v + alt[m] + 3) // 4 for m, v in full.items()}
    return full


def check(g, p, branch, cert):
    jobs = {}
    tests = double = 0
    b = d = h = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        req, flag = pair = core.request(g, row, key)
        cost = price(pair, z, l, u, branch)
        assert jobs.setdefault(pair, cost) == cost
        tests += 1
        double += flag
        if z == 0:
            n = len(req[0][0])
            assert n in (80, 81)
            fac = Q(v, 24 * 81 * (1000 - req[1][0]))
            b += fac * (n - 72) * core.inside(1, l, u)
            d += fac * (n - 72) * core.inside(3, l, u)
            h += fac * (n - 9) * 40 * core.inside(1, l, u)
    bonus = h if branch == "H" else min(152 * b, 40 * d) if branch in ("J", "G") else 0

    def low(cut, k, L, *args, **kw):
        base = original(cut, k, L, *args, **kw)
        assert [*core.mixed, *core.retained(cut)].count(378) == 1
        charge = [sum(L[pos, 378] for pos in core.positions(6, r)) for r in range(6)]
        return base - Q(max(charge) - charge[4], core.S) - bonus

    assert core.low is original and core.weights is ordinary
    core.low, core.weights = low, widths
    try:
        m = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=p,
            tail_grid=True,
            inside330=True,
        )
    finally:
        core.low, core.weights = original, ordinary
    assert tests > 0 and m > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in grids:
        shapes(g)
        for p in "LS":
            flags = "E" + p + "A"
            path = here / f"{g}-{key}-{flags}.gz"
            paths.add(path)
            cert = json.load(gzip.open(path))
            for branch in ("X" if g in ("330T", "333D", "551T", "555D") else "HJG"):
                result = check(g, p, branch, cert)
                results.append(result)
                print(g, key, flags, branch, *result, flush=True)
    assert paths == set(here.glob("*.gz")) and len(paths) == 18
    assert len(results) == 38
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
        "minimum",
        min(v[-1] for v in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
