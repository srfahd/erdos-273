"""Alternative partial realizations. Verify the saved witnesses with audit.py."""

from functools import cache
from math import gcd
from pathlib import Path
import json
from random import Random

here = Path(__file__).resolve().parent
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
removed = {96: 42, 192: 90, 256: 58, 108: 22, 162: 58, 486: 94}
regions = {0: 5, 1: 3, 3: 0, 5: 4}
N = 256 * 243


@cache
def grid(z):
    return [
        x
        for x in range(regions[z], N, 6)
        if all(x % m != a for m, a in (head | removed).items())
    ]


def build(word, seed):
    rng = Random(seed)
    point = json.loads((here.parent / "barrier66/real" / (word + ".json")).read_text())
    zones = {m: t[0][0] for m, t in point[0] if type(m) == int}
    result = head | removed
    for m in sorted(zones):
        if gcd(m, 385) > 1:
            continue
        z = zones[m]
        bucket = [0] * gcd(N, m)
        for t in ((z,) if m % 3 == 0 else (3, 5)):
            for x in grid(t):
                bucket[x % len(bucket)] += 1
        most = max(bucket)
        choices = [a for a, n in enumerate(bucket) if n == most]
        for _ in range(500):
            a = rng.choice(choices) + len(bucket) * rng.randrange(m // len(bucket))
            if all(
                (a - b) % gcd(m, k)
                for k, b in result.items()
                if k not in head
                and k not in removed
                and not (m == 65536 and k == 2916)
                and not (k in (576, 1152) and m in (17496, 52488, 472392))
            ):
                result[m] = a
                break
        else:
            raise ValueError(("pure", m))
    private = {}
    for m, a in result.items():
        for i in range(2500):
            x = a + m * rng.randrange(100000)
            if all(k == m or x % k != b for k, b in result.items()):
                private[m] = [x]
                break
        else:
            raise ValueError(("start", m))

    def eligible(m, a):
        s = int(word[3])
        if m == 112 and (a - result[40] + 2) % 16:
            return False
        if not s and m in (336, 448) and (a - result[40]) % 8:
            return False
        if s and m == 352 and (a - result[40]) % 8:
            return False
        if m == 88 and (a - result[40] + 2 - 2 * (0 if s else 3)) % 8:
            return False
        if m in (100, 150, 270) and a % 5 in [
            result[k] % 5 for k in (10, 30, 40, 60) if k in result
        ]:
            return False
        if m in (40, 60, 100) and a % 4 != 1:
            return False
        if m == 28 and a % 4 != 3:
            return False
        if m in (42, 70, 126, 210) and any(
            a % 7 == result[k] % 7 for k in (28, 42, 70, 126) if k in result
        ):
            return False
        if m == 210 and a % 5 != result[70] % 5:
            return False
        if m == 88 and a % 22 == result[66] % 22:
            return False
        return True

    for m in sorted(zones):
        if m in result:
            continue
        z = zones[m]
        targets = [regions[z]]
        if m % 3 and z == 0:
            targets.append(regions[1])
        used = {x % m for points in private.values() for x in points}
        for _ in range(3000):
            x = targets[0] + 6 * rng.randrange(100000000)
            a = x % m
            if (
                a in used
                or not eligible(m, a)
                or any(x % k == b for k, b in result.items())
            ):
                continue
            marks = [x]
            for r in targets[1:]:
                for _ in range(100):
                    y = a + m * rng.randrange(1000000)
                    if y % 6 == r and all(y % k != b for k, b in result.items()):
                        marks.append(y)
                        break
            if len(marks) == len(targets) and (
                m == 100 or word[3] == "0" and m in (150, 270)
            ):
                for x0 in list(marks):
                    for i in range(500):
                        y = x0 + m * (2 * rng.randrange(100000) + 1)
                        if y % 6 == x0 % 6 and all(
                            y % k != b for k, b in result.items()
                        ):
                            marks.append(y)
                            break
            if len(marks) == len(targets) * (
                2 if m == 100 or word[3] == "0" and m in (150, 270) else 1
            ):
                result[m] = a
                private[m] = marks
                break
        else:
            raise ValueError(("mixed", m))
    return [[m, result[m], *private[m]] for m in sorted(result)]


if __name__ == "__main__":
    for word in ("0100100", "0101100"):
        output = build(word, seed=1)
        assert json.loads((here / (word + ".json")).read_text()) == output
        print(word, len(output), "PASS")
