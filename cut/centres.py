"""Count distinct centres of families supported on first digits."""

import subprocess as sp
from fractions import Fraction as F
from pathlib import Path

from cut.tail import build, profile, run, sieve, spare, threshold, upper


def factors():
    product = F(1)
    rows = []
    for p, prime in enumerate(sieve(2999)):
        if not prime:
            continue
        if p <= 113:
            a, b, c, d = profile(113, p)
            x, y = F(a, b), F(c, d)
        elif p <= 700:
            x = 1 / ((1 - threshold(p, 1, 105, 0)) * (1 - spare(p, 1)))
            y = F(1)
        else:
            x, y = F(2), F(1)
        assert 1 <= x <= p and 1 <= y <= p
        values = [
            (j + int(p != 2)) ** 3 * x * (y if j > 1 else 1) / p**j for j in range(1, 6)
        ]
        product *= max(1, *values)
        rows.append(f"{p} {x.numerator} {x.denominator} {y.numerator} {y.denominator}")
    assert product < 26 and 26 * 7000000 < 600**3
    return "\n".join(rows) + "\n"


def centres(tmp, margin, outputs, pairs):
    costs = run(
        outputs["smooth"],
        outputs["quotients"],
        1,
        105,
        0,
        10**10,
        130,
        outputs["wheel17"],
    )
    binary = build(tmp, Path(__file__).with_suffix(".cpp"))
    data = sp.check_output([binary], input=factors(), text=True).splitlines()
    assert data[0] == "469217 480"
    small = {
        (q, D) for q, D, x, _, _ in pairs if q >= 127 and x >= max(106, 1 + q // 5)
    }
    total, excess = F(), F()
    for line in data[1:]:
        q, D, cost, cap = map(int, line.split())
        assert 1 <= cap <= 2 and 0 < cost <= 7000000 * 10000
        if D <= 14414400:
            small.remove((q, D))
            total += cap * F(10000, cost)
        else:
            excess += cap * (F(10000, cost) - F(1, 7000000))
    assert not small and len(data) == 178
    print(
        "centres",
        data[0],
        len(data) - 1,
        upper(sum(costs)),
        upper(total),
        upper(excess),
    )
    assert sum(costs) + total + excess + F(2129, 7000000) < margin
    # Test the probability that a point agrees with all but ten members
    # of a prescribed group of K_q. Round the symmetric sums upwards.
    caps = []
    for row in factors().splitlines():
        p, a, b, c, d = map(int, row.split())
        caps.append(max(F(a, b), F(c, d)) / p)
    caps.sort(reverse=True)
    assert caps[11] > F(2, 3000)
    product = F(1)
    loss = F()
    table = [10**12]
    for cap in caps[:12]:
        loss = product + cap * loss
        product *= cap
        table.append(-(-loss * 10**12 // 1))
    print("loss", *table, flush=True)
    binary = build(tmp, Path(__file__).with_suffix(".cpp"), "-DPACKING")
    data = sp.check_output(
        [binary], input=factors() + " ".join(map(str, table)) + "\n", text=True
    )
    lines = data.splitlines()
    assert lines[0] == "291621 336" and len(lines) == 44
    correction = F()
    for line in lines[1:]:
        q, period, cost, cap = map(int, line.split())
        assert 127 <= q < 3000 and period > 0 and period % 2 == 0
        assert 1 <= cap <= 2 and 0 < cost <= 2700000 * 10000
        correction += cap * F(10000, cost)
    print("packing", lines[0], len(lines) - 1, upper(correction), flush=True)
    assert sum(costs) + total + correction + F(759, 2700000) < margin
