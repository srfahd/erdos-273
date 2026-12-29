"""Independent exact check by enumerating every compatible lift of each cell."""

from fractions import Fraction as Q
import json
from math import gcd, lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
N = 62208
fixed = (4, 6, 12, 16, 18, 36, 72, 96, 108, 162, 192, 256, 486)


def volumes(A, r):
    pure = {m: a for m, a in A.items() if m not in fixed and gcd(m, 385) == 1}
    gross, net, checks = Q(), Q(), 0
    for x in range(r, N, 6):
        if any(x % m == A[m] for m in fixed):
            continue
        hits = [m for m in pure if (x - pure[m]) % gcd(m, N) == 0]
        period = lcm(*(m // gcd(m, N) for m in hits))
        marks = [sum((x + k * N) % m == A[m] for m in hits) for k in range(period)]
        checks += period
        gross += Q(sum(marks), period)
        net += Q(sum(v > 0 for v in marks), period)
    return checks, gross, gross - net, net


if __name__ == "__main__":
    print("word region lifts gross loss union")
    for word in ("0100100", "0101100"):
        data = json.loads((here / (word + ".json")).read_text())
        A = {m: r for m, r, *_ in data}
        for z, r in ((3, 0), (5, 4)):
            record = volumes(A, r)
            print(word, z, *record)
            assert record[2] == (Q(1, 768) if z == 5 else
                                 Q(8, 9) if word == "0100100" else Q(56, 243))
    print("PASS")
