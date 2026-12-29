"""Test the digit alternatives on the two 81-row T tuples in orientation 1111."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache, partial
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd1111T.verify import (
    physical,
    widths,
    Mark,
    core,
    verifier,
    shapes,
    original,
    ordinary,
    restrict,
    key,
)
from g333.confirm import Hit as BaseHit, digits, finish
from g333.same import prices as same
from mark100.confirm import both
from fine70.replay import virtual
from full331.audit import entry, avg
from join210.audit import lengths, mean


class Hit(BaseHit):
    q336 = None


@cache
def fees(pair, z, l, u, mode):
    req, flag = pair
    if mode == "S":
        return same(req, flag, (z, l, u))
    if mode != "J" or z > 1:
        return finish.price(req, flag, (z, l, u), "G" if mode == "F" else mode)
    qs = [q for q in range(4) if q % (2 ** (l - 1)) == u]
    k = int(not z) + int(all(q % 2 for q in qs))
    full = core.compute_price(pair)
    if not k or req[1][0] > min(
        208 + 240 * (z == 0) + 200 * (q == 1) + 40 * (q % 2) + 200 * (z == 0 and q % 2)
        for q in qs
    ):
        return full
    reduced = virtual(req, "G150") if z == 0 else both(req)
    return {m: ((4 - k) * v + k * reduced[m] + 3) // 4 for m, v in full.items()}


@cache
def frac(l, u, caps, reg):
    table = []
    for y in range(3):
        row = []
        for q in range(8):
            if q % (2 ** (l - 1)) != u:
                continue
            a, b, c = lengths(0, q % 4, y, 1, 1, 1, 1, 0)
            a += Q(reg == 0 and q % 2 == 0 and y == 0, 5)
            b += Q(q == 0, 7)
            k = 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
            if reg == 0 and q % 2 == 0 and y == 0:
                k = 3
            row.append(entry((a, b, c), caps, 0, k))
        table.append(row)
    high, pure = Counter(), Counter()
    for bits in table[0][0]:
        rows = [sorted((e[bits] for e in row), reverse=True) for row in table]
        for r in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(r, l))
            vals = sorted(mean(row[0 if bits is None else w // 2 : w]) for row in rows)
            if bits is None:
                pure[r, False], pure[r, True] = vals[-1], avg(vals)
            else:
                high[r, bits, False], high[r, bits, True] = vals[-1], avg(vals[:2])
    return high, pure


def adjusted(z, l, u, orient, caps, n, *args, **kwargs):
    assert orient == "1111" and n == 81 and kwargs["align112"]
    b = kwargs["physical"]
    if not z:
        return frac(l, u, caps, b.region)
    h, t = (b.half, b.third) if b.region == 1 else (-1, -1)
    return physical(l, u, caps, n, h, t, True, -1, b.q336, True)


def compare(g, branch, mode, flags, cert):
    assert flags in ("E", "ELL", "ELS", "ESL", "ESS")
    assert branch.half60 == 1
    core.weights = adjusted if mode == "F" else widths
    counts = d = w = 0
    jobs = {}
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key, physical=branch)
        cost = fees(pair, *row[1:4], mode)
        assert jobs.setdefault(pair, cost) == cost
        counts += 1
        d += pair[1]
        w += v
    b, c = flags.ljust(3, "A")[1:]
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
            physical=branch,
            tail_grid=True,
            parity352=b if b != "A" else None,
            parity448=c if c != "A" else None,
        )
    except AssertionError as error:
        ((label, gap),) = error.args
        assert label == key and gap <= 0 and w > 0
        m = gap * 10**15 // w
    return counts, d, m


def cases(g):
    for code in ("000", "010", "100", "101", "110", "111", "300"):
        free = code in ("010", "100", "101") or code == "300" and g == "333T"
        modes = "B" if free else "HJSF" if code == "000" else "HJF"
        for flags in (["E"] if free else ["ELL", "ELS", "ESL", "ESS"]):
            file = here / g / (code[:2] + "0-" + flags + ".gz")
            if (g, code, flags) == ("555T", "111", "ESL"):
                file = here / g / "111-ESL.gz"
            for mode in modes:
                yield code, flags, mode, file


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    assert key == "1111Y" and finish.core is core
    digits()
    seen = set()
    results = []
    core.low = partial(restrict, locations={330: "1", 378: "1", 396: "1"})
    try:
        for g in ("333T", "555T"):
            shapes(g)
            for code, flags, mode, file in cases(g):
                seen.add(file)
                cert = json.load(gzip.open(file))
                branch = (Hit if mode == "H" else Mark)(-1, *map(int, code))
                cnt, d, m = compare(g, branch, mode, flags, cert)
                open_case = mode == "F" and (
                    code == "000"
                    or (g == "333T" and flags == "ESL" and code in ("110", "111"))
                )
                assert cnt > 0 and (m < 0 if open_case else m > 0)
                results.append((cnt, d, m))
                print(g, code, flags, mode, cnt, d, m, flush=True)
    finally:
        core.weights = ordinary
        core.low = original
    assert seen == set(here.glob("*/*.gz"))
    print(
        "files",
        len(seen),
        "comparisons",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
    )
    print(
        "positive",
        sum(r[2] > 0 for r in results),
        "minimum positive",
        min(r[2] for r in results if r[2] > 0),
    )
    print("PASS")


if __name__ == "__main__":
    run()
