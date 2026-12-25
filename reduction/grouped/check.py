"""Directed bounds at and after the crossing threshold for 127-15."""

import argparse
import os
import subprocess as sp
import sys
import tempfile
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = 529200
G = [d for d in range(1, R + 1) if R % d == 0]
S = 10**18


def prices6(text):
    beta = {}
    diff = {}
    for line in text.splitlines():
        d, m, *z = map(int, line.split())
        v = [F(w * a, 100 * m) for w, a in zip((100, 0, 100, 94, 100, 100), z)]
        beta[d] = max(v)
        diff[d] = max(sum(v[::2]), sum(v[1::2])) - beta[d]
    assert len(beta) == 135
    w = []
    for n in G:
        if n % 3 == 0:
            w.append(3 * beta[n // 3])
        else:
            w.append(diff[n] + diff[3 * n] / 3 + diff[9 * n] / 6)
    assert all(0 <= v <= F(1, 2) for v in w)
    return w


def functional(text):
    """Return exact coefficients in divisor order G and the number of nodes."""
    money = [0] * len(G)
    credit = [0] * len(G)
    vertices = 0
    for line in text.splitlines():
        _q, n, h, err, *z = map(int, line.split())
        assert len(z) == 2 * len(G) and min(z) >= 0
        assert h < n and 0 <= err <= 1000 * n
        vertices += n
        for i in range(len(G)):
            money[i] += z[2 * i]
            credit[i] += z[2 * i + 1]
    direct = dict(zip(G, money))
    for p in (2, 3, 5, 7):
        a = 1
        while R % (a * p) == 0:
            a *= p
        old = direct
        direct = {d: F() for d in G}
        for d in G:
            b = 1
            while b <= a:
                direct[gcd(R, b * d)] += old[d] * (
                    F(p - 1, p * b) if b < a else F(1, b)
                )
                b *= p
        assert sum(direct.values()) == sum(old.values())
    result = [(direct[d] - c) / S for d, c in zip(G, credit)]
    assert min(result) >= 0
    return result, vertices


def ceil(x):
    return -(-x.numerator // x.denominator)


def inputs(root, tmp):
    os.environ["EP273_CACHE"] = str(tmp / "cache")
    sys.path.insert(0, str(root))
    from reduction.margin import hard, prices

    entries = hard.parse(root / "checks/margins-full.txt")
    [(place, weights)] = [(p, w) for name, p, w in entries if name == "127-15"]
    assert weights == (10000, 0, 10000, 9400, 10000, 10000)
    raw = prices.dump(prices.table(place))
    record = (root / "reduction/robust/runlog").read_text().splitlines()
    [early] = [F(s.split()[2]) for s in record if s.startswith("through 97 ")]
    return place, raw, early


def build(source, path):
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-O3",
            "-std=c++17",
            "-ftrapv",
            str(source),
            "-o",
            str(path),
        ],
        check=True,
    )


def read_tables(tmp, rebuild=False):
    data = (HERE / "coefficients.txt").read_text()
    lines = data.splitlines()
    expected = [
        q for q in range(101, 252) if all(q % p for p in range(2, isqrt(q) + 1))
    ]
    assert [int(line.split()[0]) for line in lines] == expected
    if rebuild:
        build(HERE / "crossings.cpp", tmp / "crossings")
        p = sp.Popen(
            [tmp / "crossings", "101", "251", "1000000000", "10000000"],
            stdout=sp.PIPE,
            text=True,
        )
        for line in lines:
            assert p.stdout.readline().strip() == line
            print("checked prime", line.split()[0], flush=True)
        assert not p.stdout.read() and p.wait() == 0
    return lines


def bounds(root, lines, w, early):
    high = (root / "reduction/pairs/high.txt").read_text().splitlines()[3:]
    previous = {int(q): F(int(v), 10**16) for line in high for q, v in [line.split()]}
    for stop in (223, 251):
        f, n = functional(
            "\n".join(line for line in lines if int(line.split()[0]) <= stop)
        )
        scalar = ceil(sum(f) * S / 2)
        weighted = ceil(sum(a * b for a, b in zip(w, f)) * S)
        escape = early - F(weighted, S)
        spare = escape - previous[stop]
        assert spare > 0
        target = int(spare * 10**17)
        assert F(target, 10**17) < spare
        assert (n, scalar, weighted, target) == {
            223: (1909512996, 7575137514728971, 6955767579479962, 383381752774479),
            251: (3201319922, 8577205049755126, 7817825046733749, 340741026119490),
        }[stop]
        print(
            stop,
            "vertices",
            n,
            "uniform",
            scalar,
            "weighted",
            weighted,
            "spare",
            target,
        )
        yield stop, target


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--counts", action="store_true")
    parser.add_argument("--alternate", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        place, raw, early = inputs(root, tmp)
        lines = read_tables(tmp, args.rebuild)
        targets = dict(bounds(root, lines, prices6(raw), early))
        if args.counts or args.alternate:
            from charges import verify

            verify(root, tmp, place, raw, targets, build, args.alternate)


if __name__ == "__main__":
    main()
