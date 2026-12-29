"""Direct integer expansion of high and pure terms for both quarter comparisons."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter112F import verify as first
from last112F import verify as last


@cache
def marks(z, final):
    if not z:
        return {tuple((y == 0, 0, 0) for y in range(9))}
    # Include every alignment of the third of 198 and (when used)
    # the ninth of 378 relative to the third of 126.
    return {
        tuple(
            sorted(
                (False, int(y % 3 == 0) + int(y == w), int(y % 3 == t))
                for y in range(9)
            )
        )
        for t, w in product(range(3), range(9) if final else [-1])
    }


def expand(z, level, arm, key, caps, n, octant):
    final = octant % 4 == 2
    parity = int(key[2])
    qs = range(arm, 8, 2 ** (level - 1))
    d, e, f = den = tuple(1000 - v for v in caps)
    hi, pure = Counter(), Counter()

    @cache
    def integers(q, ninth, b7, c11):
        # Denominators of the surviving lengths are 5*d,7*e,11*f.
        length = 200 + 8 + 40 * (q % 2 == parity) + 200 * (q % 4 == 0)
        if z == 0:
            length += 200 + 40 + 200 * (q % 2) + 200 * ninth
        A = max(1000, min(5 * d, 5000 - 5 * length))
        count7 = (q % 2 == 0) + (q == octant) + z + b7
        B = max(1000, min(7 * e, 7000 - 1000 * count7))
        G = max(1000, min(7 * e, 7000 - 1000 * (count7 + 1 + z)))
        C = max(1000, min(11 * f, 11000 - 1000 * (1 + z + c11)))
        loss = max(0, A - 1000 * (2 + z - (q % 4 == 0))) * (B - G)
        vals = {None: (A * B - loss) * C}
        for i, j, k in product(range(2), repeat=3):
            vals[i, j, k] = (
                (1000 if i else A - 1000) * (1000 if j else B - 1000)
                - loss * (i == j == 0)
            ) * (1000 if k else C - 1000)
        return vals

    @cache
    def band(y):
        cells = [integers(q, *y) for q in qs]
        values = {}
        for bits in cells[0]:
            nums = sorted((cell[bits] for cell in cells), reverse=True)
            for i in range(1 if bits is None else level, 5):
                width = 2 ** (4 - max(level, i))
                values[i, bits] = sum(
                    nums[:width] if bits is None else nums[width // 2 : width]
                )
        return values

    for arrangement in marks(z, final):
        lines = [band(y) for y in arrangement]
        for i, bits in lines[0]:
            full = sorted([row[i, bits] for row in lines] * 9)
            # Drop a least row before taking the required order statistics.
            kept = full[-n:]
            w = 2 ** (4 - max(level, i))
            if bits is None:
                index, target, scale = (i,), pure, prod(den) * 5 * 7 * 11 * w
                selected = kept
            else:
                index, target = (i, bits), hi
                scale = prod(
                    v * (1 if t else p - 1) for v, p, t in zip(den, (5, 7, 11), bits)
                ) * max(1, w // 2)
                selected = kept[:-27]
            target[index + (False,)] = max(target[index + (False,)], Q(kept[-1], scale))
            target[index + (True,)] = max(
                target[index + (True,)], Q(sum(selected), scale * len(selected))
            )
    return hi, pure


def parameters(module):
    jobs = set()
    for path in module.here.glob("*.gz"):
        grid, key, letter = path.stem.split("-")
        choices = (2,) if module is last else (0,) if letter == "0" else (1, 3)
        for row, v in json.load(gzip.open(path)):
            if row[0] != "p" or row[1] > 1:
                continue
            _, z, l, u, a, b, c, _ = row
            n = 81 - int(grid in (("330T",) if z == 0 else ("331T", "551T")))
            for j in choices:
                arm = (-u) % 4 if j == 3 and l == 3 else u
                jobs.add((z, l, arm, key[:4], (a, b, c), n, j))
    return sorted(jobs)


for module in first, last:
    jobs = parameters(module)
    for args in jobs:
        expected = module.physical(*args)
        for offset in (0, 4):
            assert expand(*args[:-1], args[-1] + offset) == expected, (args, offset)
    print(
        module.here.name,
        "parameters",
        len(jobs),
        "with 80 rows",
        sum(j[-2] == 80 for j in jobs),
        "octant checks",
        2 * len(jobs),
    )
print("PASS")
