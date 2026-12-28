"""Last two comparisons for 0101000, using the independent mixed calculation."""

from collections import Counter
from functools import cache
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from lift270.confirm import Q, inside, request, task, tables, revised, check, combined

cut = "333T"
key = "111EJ"


@cache
def augmented(l, u, position, d, e):
    """126 in a third, 378 on one of nine rows. No restriction on 180."""
    assert position == key
    xs = [x for x in range(4) if inside(x, l, u)]
    alpha = Q(800 - d, 1000 - d)
    beta = 1 - Q(1000, 7 * (1000 - e))
    rates, charges = Counter(), Counter()
    # Choose the third 0,1,2 for 126. Place 378 inside it or outside it.
    for place in (0, 3):
        pure = []
        high = {0: [], 1: []}
        for y in range(9):
            masses = []
            scales = {0: [], 1: []}
            for x in xs:
                n = 208 + 240 * (x % 2 == 1) + 200 * (x == 1)
                h = Q(max(0, n - d), 1000 - d)
                c = 1 + (x % 2 == 0) + (y < 3) + (y == place)
                k = Q(max(0, 1000 * c - 7 * e), 7 * (1000 - e))
                assert 0 <= h <= alpha and 0 <= k <= beta
                masses.append((1 - h) * (1 - k))
                scales[1].append(1 - k / beta)
                scales[0].append((1 - k / beta) * (1 - h / alpha if alpha else 1))
            pure.append(sorted(masses, reverse=True))
            for bit in (0, 1):
                high[bit].append(sorted(scales[bit], reverse=True))
        for a in range(l, 4):
            size = 2 ** (3 - a)
            pay = [sum(row[:size]) / size for row in pure]
            charges[0, a] = max(charges[0, a], max(pay))
            charges[1, a] = max(charges[1, a], sum(pay) / 9)
            # Average the outer two binary quarters before sorting ternary rows.
            for bit in (0, 1):
                col = sorted(
                    (
                        (
                            row[0]
                            if a == 3
                            else row[1] if a == 2 else (row[2] + row[3]) / 2
                        )
                        for row in high[bit]
                    ),
                    reverse=True,
                )
                assert col[0] == col[4]
                rates[bit, 0, a] = max(rates[bit, 0, a], col[0])
                rates[bit, 1, a] = max(rates[bit, 1, a], sum(col[3:]) / 6)
    return rates, charges


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    workers = int(sys.argv[3])
    assert workers >= 1 and sys.argv[4:] in ([], ["--fast"])
    names = ("N378", "S378")
    assert set(names) == {path.stem for path in here.glob("*.gz")}
    certs = [json.load(gzip.open(here / (name + ".gz"))) for name in names]
    jobs = sorted(
        {request(cut, k, key) for cert in certs for k, v in cert if k[0] == "p"}
    )
    print("files", len(certs), "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for name, cert in zip(names, certs):
        active = name == "S378"
        v = check(
            cut,
            key,
            cert,
            prices,
            B,
            rates_at=augmented if active else combined,
            in_one=active,
        )
        print(name, v, flush=True)
        margins.append(v)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
