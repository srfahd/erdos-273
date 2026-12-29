"""Audit the savings at 7 from direct conditional widths on the 81 physical rows."""

from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more198Z.check import manifest, factors


@cache
def atom(caps, z, in40, use_digit, length, count, bits):
    gamma = [Q(1000, 1000 - i) for i in caps]
    positive = [g / p for g, p in zip(gamma, (5, 7, 11))]

    def width(i, deleted):
        return min(Q(1), max(positive[i], gamma[i] * (1 - deleted)))

    U = width(0, Q(length, 1000))
    V = width(1, Q(count, 7))
    W = width(2, Q(2 - z, 11))
    # Vp is available everywhere. The excess V - Vp is available only off G.
    Vp = width(1, Q(count + 1 + z, 7)) if use_digit else V
    M = min(U, (2 + (z and not in40)) * positive[0])
    assert M >= positive[0] and Vp >= positive[1]
    if bits is None:
        return (U * Vp + M * (V - Vp)) * W

    def ratio(i, bound):
        if bits[i] or positive[i] == 1:
            return Q(1)
        return (bound - positive[i]) / (1 - positive[i])

    if bits[:2] == (0, 0):
        v = ratio(0, U) * ratio(1, Vp) + ratio(0, M) * (ratio(1, V) - ratio(1, Vp))
    else:
        v = ratio(0, U) * ratio(1, V)
    if bits[0] == 2:
        v *= 1 - Q(max(0, length - 800), 160)
    return v * ratio(2, W)


def audit(info):
    z, l, u, caps, code = info
    s, h, p, dest198, dest270, k0, k1 = code
    _, high, pure = factors(z, l, u, caps, code)
    use_digit = dest198 == 0 and (z == 1 or dest270 == 0)
    n = 81 - (k0, k1)[z]

    @cache
    def grid(bits):
        rows = []
        for y in range(9):
            values = []
            for q in range(u, 8, 2 ** (l - 1)):
                length = (
                    200 + 8 + (200 + 40) * (z == 0)
                    + 40 * (q % 2 == p) + 200 * (q % 4 == s)
                    + 200 * (z == 0 and q % 2 == h)
                    + 200 * (dest270 == z and y == 0)
                )
                count = (q % 2 == 0) + (z == 1) + (z == 1 and dest270 == 0 and y % 3 == 0)
                values.append(atom(caps, z, q % 4 == s, use_digit, length, count, bits))
            rows.append(sorted(values, reverse=True))
        return rows

    @cache
    def band(bits, a):
        end = 2 ** (4 - max(l, a))
        start = 0 if bits is None else end // 2
        nine = [sum(v[start:end]) / (end - start) for v in grid(bits)]
        return sorted(nine * 9, reverse=True)[:n]

    for (a, avg), v in pure.items():
        vals = band(None, a)
        actual = sum(vals) / n if avg else vals[0]
        assert actual == v, (info, a, avg, actual, v)
    for (bits, a, avg), v in high.items():
        vals = band(bits, a)
        actual = sum(vals[27:]) / (n - 27) if avg else vals[0]
        assert vals[26] == vals[0]
        assert actual == v, (info, bits, a, avg, actual, v)
    return len(pure) + len(high)


def run():
    jobs = set()
    paths = list(manifest(here))
    for name, code, cut, addr in paths:
        if code[3]:
            continue
        with gzip.open(here / (name + ".gz")) as f:
            cert = json.load(f)
        for k, v in cert:
            if k[0] == "p" and k[1] in (0, 1):
                jobs.add((*k[1:4], tuple(k[4:7]), code))
    assert jobs
    print("files", len(paths), "jobs", len(jobs), flush=True)
    total = sum(audit(job) for job in sorted(jobs))
    print("factors", total, "PASS")


if __name__ == "__main__":
    run()
