"""Check the physical small grids and expand the large-region coefficients."""

from collections import Counter
from itertools import product
from math import gcd, lcm
from functools import cache
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
from check import decode, files, core
from full331.audit import audit

D = 256 * 243


@cache
def frame(z):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    return tuple(
        n
        for n in range(D)
        if n % 6 == {3: 0, 5: 4}[z] and all(n % m != r for m, r in head.items())
    )


@cache
def physical(z, remove):
    # Enumerate destinations including absences in the original coordinates.
    values = frame(z)
    masks = Counter()
    for n in values:
        masks[n % 243] |= 1 << (n % 256)
    rows = tuple(sorted(masks))
    options = []
    for m in (108, 96, 192):
        options.append(
            [None] + (list(range(values[0] % 6, m, 6)) if m in remove else [])
        )
    patterns = set()
    trials = 0
    for a, b, c in product(*options):
        blocked = 0
        if b is not None:
            blocked |= sum(1 << j for j in range(b % 32, 256, 32))
        if c is not None:
            blocked |= sum(1 << j for j in range(c % 64, 256, 64))
        widths = [
            (masks[r] & ~blocked).bit_count()
            for r in rows
            if a is None or r % 27 != a % 27
        ]
        patterns.add(tuple(sorted(widths, reverse=True)))
        trials += 1
    return trials, patterns


@cache
def bound(z, m):
    n = max(Counter(i % gcd(D, m) for i in frame(z)).values())
    return n


def domain(cut):
    pair, base = cut.split("-")
    x, d = map(int, pair[:2])
    flag = pair[2:3]
    labels = set(core.retained(cut))
    assert not {96, 108, 162} & labels
    assert (486 in labels) == base.endswith("S")
    assert (192 in labels) == (flag not in ("3", "5"))
    for z in (0, 1):
        n = 81 - 3 * (base[0] == str(z)) - (base[1] == str(z))
        for l in (1, 2, 3):
            for u in range(2 ** (l - 1)):
                (w, j), costs = core.geometry(cut, z, l, u)
                assert w == (256 >> l,) * n and j == 5 and labels == set(costs)
    trials = 0
    for z in (3, 5):
        (w, j), costs = core.geometry(cut, z, 1, 0)
        assert j == 5 and labels == set(costs)
        remove = tuple(
            m for m, t in ((108, str(x)), (96, str(d)), (192, flag)) if t == str(z)
        )
        k, patterns = physical(z, remove)
        trials += k
        for widths in patterns:
            assert len(widths) >= len(w) and all(a >= b for a, b in zip(widths, w))
        for m, cost in costs.items():
            f = gcd(m, 243)
            portion = sum(min(v, 256 // gcd(m, 256)) for v in w[: 243 // f])
            n = min(portion, bound(z, m))
            if m == 192 and (flag == "J" or (flag == "O" and z == d)):
                n = 0
            if m == 256 and pair.endswith("D"):
                n = 0
            den = lcm(m, D)
            assert cost == (n * 10**16 + den - 1) // den, (z, m, n, cost, den)
    return trials


def run():
    jobs = set()
    paths = files(sys.argv[1])
    tests = special = 0
    for cut in sorted({decode(path)[0] for path in paths}):
        print("cut", cut, "small address choices", domain(cut), flush=True)
    for path in paths:
        cut, key, _ = decode(path)
        for k, _ in json.load(gzip.open(path)):
            if k[0] != "p":
                continue
            req, flag = core.request(cut, k, key)
            tests += 1
            special += flag
            z, l, u = k[1:4]
            if z < 2:
                jobs.add((z, l, u, key[:4], req[1], len(req[0][0])))
    print("files", len(paths), "tests", tests, "special", special, flush=True)
    print("sets of widths", len(jobs), flush=True)
    for job in sorted(jobs):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
