"""Cross-check D1 coordinates and explicit mod-12 assignments. Uses released low pricing."""

import json, gzip, sys
from pathlib import Path

src = Path(__file__).resolve().parent
sys.path.insert(0, str(src))
import check as w
from case375.check import coupon, B, G, K, E
from rows import MASS, F, SCALE as S, CELLS as T
from collections import Counter


def audit(cert, region, binary, result):
    masks = []
    C = [Counter() for _ in range(6)]
    D = [Counter() for _ in range(6)]
    period = 144
    U = Counter((y % 6, y % 4) for y in w.X.U)

    def reg(x):
        return x % 3 + 3 * (x % 2)

    counts = Counter()
    charges = Counter()
    counts.update(
        {
            (z, h): sum(
                n for (i, j), n in U.items() if reg(i) == z and (h == 2 or j // 2 == h)
            )
            for z in range(6)
            for h in range(3)
        }
    )
    opts = Counter()
    rates = Counter()
    for (tag, *args), v in cert:
        if tag == "W":
            masks.append((*args, -v))
        elif tag == "p":
            z, h = args[:2]
            base, vv, wt, rr = w.test(*args)
            assert base * period == counts[z, h]
            charges["demand"] += v * base
            charges["weight"] += v
            for i, t in enumerate(wt):
                if h == 0:
                    C[z][i] += t * v * MASS[i]
                    D[z if T[i][1] else 0][i] -= t * v * MASS[i]
                elif h == 1:
                    C[z][i % 24] += t * v * MASS[i]
                    D[z if T[i][1] else 0][i] += t * v * MASS[i]
                else:
                    C[z][i] += t * v * MASS[i]
            for m, u in vv.items():
                opts[z, h, m] += u * v
            for b, u in rr.items():
                rates[z, h, b] += u * v
        elif tag == "H":
            z, j = args
            for i, sign in w.X.forms[j]:
                C[z][i] += sign * v
        else:
            z, lo, hi = args
            for i, sign in [(hi, 1), (lo, -1)]:
                if i is not None:
                    amt = sign * v * MASS[hi]
                    D[z if T[i][1] else 0][i] -= amt
                    if tag == "d0":
                        C[z][i] += amt
                        C[z][i % 24] -= amt

    def regions(r, specific):
        return [
            z for z in range(6) if z // 3 == r % 2 and (not specific or z % 3 == r % 3)
        ]

    total = 0
    for m in w.X.labels:

        def val(r):
            if m in (10, 22, 28, 30, 40, 42, 60) and r % 2:
                return 0
            if m in region and reg(r) != region[m]:
                return 0
            if m in binary and r % 4 != 2 * binary[m]:
                return 0
            return sum(
                opts[z, 2, m]
                + sum(opts[z, h, m] for h in range(2) if m % 4 != 0 or r % 4 // 2 == h)
                for z in regions(r, m % 3 == 0)
            )

        total += max(map(val, range(12)))
    charges["listed"] = F(total, S)
    charges["remainder"] = sum(
        am
        * max(
            sum(rates[z, 2, b] + rates[z, r % 4 // 2, b] for z in regions(r, bool(j)))
            for r in range(12)
        )
        for (j, b), am in w.rem.items()
    )

    def upper(use_d1):
        c = [row.copy() for row in C]
        for z, drow in enumerate(D):
            for i, v in drow.items():
                if use_d1:
                    c[z][i] += max(v, 0)
                    c[z][i % 24] -= max(v, 0)
                else:
                    c[z][i] += v + max(-v, 0)
                    c[z][i % 24] -= v
        extra = Counter()
        gain = 0
        for h, permutation, a in masks:
            direct, table, maxima, sup = coupon(h)
            gain += a * G[h]
            for i, mu in enumerate(MASS):
                extra[i] += F(a * sup[i], 6 * B)
                if T[i][1]:
                    add = [-maxima[i], -maxima[i]]
                    for j, z in enumerate(permutation):
                        if z == 4:
                            continue
                        c[z][i] -= F(a * table[j][i], B) * mu
                        add[z // 3] += table[j][i]
                    if not direct:
                        for s, u in enumerate(add):
                            c[3 * s][i - 8 * T[i][1]] += F(a * u, B) * mu
        val = Counter()
        for i, (a, b, *t) in list(enumerate(T))[::-1]:
            if b:
                pos = max([r[i] for r in c] + [0])
                val[i] = pos / MASS[i]
                for s in (0, 1):
                    c[3 * s][i - 8 * b] += (
                        sum(row[i] for row in c[s * 3 : s * 3 + 3]) - pos
                    )
            else:
                val[i] = (
                    max(0, sum(row[i] for row in c[:3]), sum(row[i] for row in c[3:]))
                    / MASS[i]
                )
        for i, v in extra.items():
            val[i] += v
        return (
            sum(v * K[i] for i, v in val.items()) + max(val.values()) * E - gain
        ) / S

    charges["high"] = upper(False)
    charges["d1_bound"] = upper(True)

    def margin(q):
        return (
            charges["demand"] - charges["listed"] - charges["remainder"] - charges[q]
        ) / charges["weight"]

    print(
        region,
        binary,
        margin("high") * 10**15 // 1,
        margin("d1_bound") * 10**15 // 1,
        flush=True,
    )
    assert margin("d1_bound") >= margin("high") == result > 0


def visit(node, region, binary):
    assert isinstance(node, list) and node
    if isinstance(node[0], int):
        m, ch = node
        assert m in (30, 42, 60, 66, 96) and m not in region
        remaining = set(region.values()) & {1, 2}
        ids = {"0", "1", "2"} if remaining else {"0", "1"}
        if m in (66, 96):
            ids.add("5")
        assert set(ch) == ids
        for z, child in ch.items():
            visit(child, {**region, m: int(z)}, binary)
    else:
        audit(node, region, binary, w.verify(node, region, binary))


if __name__ == "__main__":
    trees = json.load(gzip.open(src / "cert.json.gz"))
    assert len(trees) == 4
    for s, tree in enumerate(trees):
        visit(tree, {}, {28: s // 2, 60: 0, 40: s % 2})
    print("PASS")
