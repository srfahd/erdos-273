"""Recheck the three alternatives in quarter 1 of 333D-1111."""

from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import sys, gzip, json

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "double1111"))
from verify import core, verifier, partition, audit, Fixed
from extend355.confirm import shapes

sys.path.insert(0, str(here.parent / "pairs550"))
import finish


class Hit(Fixed):
    def loss(self, z, l, u, cap, n):
        bands, excess = super().loss(z, l, u, cap, n)
        if z == 0 and core.inside(1, l, u):
            assert n == 81 and not excess
            assert self.region == 1 or self.half == 0
            excess += Q(40, 2 ** (3 - l) * (1000 - cap))
        return bands, excess


def digits():
    counts = Counter()
    # Normalize 10,30,G to 0,1,2.
    for a, b, c, d in product((3, 4), range(5), range(25), range(25)):
        occupied = {0, 1, a, b}
        lost = 4 * 5 + 2 - len({x for x in range(25) if x % 5 in occupied} | {c, d})
        if lost:
            assert lost >= 1
            counts["H"] += 1
        else:
            assert c != d and c % 5 == d % 5
            assert (b == 2) != (c % 5 == 2)
            counts["G" if b == 2 else "J"] += 1
    assert sum(counts.values()) == 6250
    print("assignments H G J", *(counts[m] for m in "HGJ"))


def compare(flags, code, mode, path, widths):
    b = (Hit if mode == "H" else Fixed)(-1, *map(int, code))
    cert = json.load(gzip.open(path))
    prices = {}
    w = count = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        req, flag = job = core.request("333D", row, "1111", physical=b)
        z, l, u = pos = tuple(row[1:4])
        if z < 2:
            n = len(req[0][0])
            assert n == 81
            widths.add((Fixed(-1, *map(int, code)), z, l, u, req[1], n))
        costs = (
            finish.corrected(req, flag, "G150", pos, vertical=False)
            if mode == "J"
            else finish.price(req, flag, pos, mode)
        )
        if job in prices:
            assert prices[job] == costs
        prices[job] = costs
        w += v
        count += 1
        double += flag
    assert w > 0
    try:
        margin = core.check(
            "333D",
            "1111",
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            physical=b,
            tail_grid=True,
        )
    except AssertionError as error:
        ((failed, gap),) = error.args
        assert failed == "1111" and gap < 0
        margin = gap * 10**15 // w
    return margin, count, double


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    assert core is finish.core
    partition()
    digits()
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333D")
    widths = set()
    files = set()
    results = []
    for flags, code, mode in product(
        ("ELL", "ESL", "ESS"), ("000", "110", "111"), "HGJ"
    ):
        base = here.parent / "lift331" / f"{flags}-{code[:2]}.gz"
        result = compare(flags, code, mode, base, widths)
        assert (result[0] > 0) == (mode == "H")
        print(flags, code, mode, "331D", *result, flush=True)
        if mode == "J" or (mode == "G" and flags != "ESL" and code != "000"):
            path = here / f"{mode}-{flags}-{code[:2]}.gz"
            files.add(path)
            result = compare(flags, code, mode, path, widths)
            assert result[0] > 0
            print(flags, code, mode, "333D", *result, flush=True)
        results.append(result)
    assert files == set(here.glob("*.gz")) and len(files) == 8
    for job in widths:
        audit(*job)
    positive = [m for m, n, d in results if m > 0]
    assert len(positive) == 22 and sum(m < 0 for m, n, d in results) == 5
    print(
        "final tests",
        sum(n for _, n, _ in results),
        "double events",
        sum(d for _, _, d in results),
    )
    print(
        "positive",
        len(positive),
        "negative",
        len(results) - len(positive),
        "minimum positive",
        min(positive),
    )
    print("PASS")


if __name__ == "__main__":
    run()
