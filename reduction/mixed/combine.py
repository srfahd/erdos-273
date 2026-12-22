"""Exact final comparison. Run from the repository root after regenerating the input tables."""

from fractions import Fraction as F
from pathlib import Path
from reduction.mixed.high import stage_sums, S
from reduction.mixed.extra import charges, penalty, S as PRICE

root = Path(__file__).resolve().parents[2]


def lines(file):
    return (root / file).read_text().splitlines()


def run():
    small = next(
        line
        for line in lines("checks/rows-small.txt")
        if line.startswith("exact selected threshold")
    )
    R = F(small.split()[-1])
    twelve = lines("reduction/twelve/check.txt")
    below = F(sum(int(line.split()[-1]) for line in twelve if line[0].isdigit()), 2**57)
    above = F(
        sum(
            int(line.split()[-1])
            for line in lines("checks/rows.txt")
            if line[0].isdigit() and 41 <= int(line.split()[0]) <= 97
        ),
        2**57,
    )
    assert below == F(8622674315347804, 2**57) and above == F(2403302570162712, 2**57)
    assert R > F(90806255, 10**9)
    assert lines("checks/phase.txt")[-1] == "PASS"
    tail = F(481, 10**6)
    low = lines("reduction/mixed/linear.txt")
    assert len(low) == 144
    a = F(sum(int(row.split()[1]) + int(row.split()[2]) for row in low[:-1]), 10**17)
    assert a == F(133295792189567, 10**17)
    costs, error = stage_sums()
    b = F(sum(v for q, v in costs.items() if q > 997) + error, S)
    w = charges()

    def extra(k):
        return F(penalty(w, k), PRICE)

    print("available", R)
    print("early", below, above, "tail", tail)
    print("simple", a, b)
    print("penalty candidates retained", len(w))
    print("remainder before exceptions", float(R - below - above - tail - a - b))
    for k in (6959, 10000, 10023):
        mid = a + b + extra(k)
        margin = R - below - above - tail - mid
        print(
            "count",
            k,
            "penalty",
            extra(k),
            "middle",
            float(mid),
            "margin",
            float(margin),
        )
        if k == 6959:
            assert mid < F(11835, 10**6)
        assert margin > 0
    print("exact final margin", margin)
    assert len(w) > k and margin < F(w[k], PRICE)
    print("PASS for this placement", k + 1)
    # Each cutoff is a separate application of the proof. Only exceptions
    # up to this cutoff are omitted when constructing the measure.
    for cutoff, budget in (
        (10000, 8896),
        (50000, 1996),
        (67000, 1493),
        (100000, 993),
        (140000, 700),
        (200000, 481),
    ):
        spare = (
            R
            - below
            - above
            - a
            - F(budget, 10**6)
            - F(sum(v for q, v in costs.items() if 997 < q <= cutoff) + error, S)
        )
        for i, z in enumerate(w):
            if spare <= F(z, PRICE):
                break
            spare -= F(z, PRICE)
        assert 0 < spare <= F(z, PRICE)
        print("cutoff", cutoff, "required", i + 1, "margin", float(spare))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    run()
