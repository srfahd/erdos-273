"""Joint regional comparison in 0100000 with the marked rows of 270.

The price summation follows row270/check.py, with a different word,
a different grid correction and the fixed destinations of frontier0000.
"""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import prod
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from columns1100.confirm import (
    Q,
    S,
    P,
    mixed,
    cells,
    tail,
    tables,
    forms,
    mass,
    high_total,
    group,
    high_profile,
    refined_profile,
    revised,
    regions,
    domain,
    request as original_request,
)

from chain270Z.bands import saving
from row270.sieve import task, accelerate, high_ratio


def request(row, D, address):
    shape, caps, order = original_request(row, D)
    z = row[1]
    if z in (0, 1):
        assert set(shape[0]) == {128} and shape[1] == 5
    return shape, caps, order, saving(caps[0], z, address, len(shape[0]))[0]


def check(name, cut, D, cert, B, prices, address, others):
    required, units = Q(0), 0
    F, R, X = Counter(), Counter(), Counter()
    for k, mul in cert:
        assert type(mul) == int and mul > 0
        z = k[1]
        if k[0] == "H":
            _, z, j = k
            assert type(z) == type(j) == int
            assert z in (0, 1, 2, 3, 5) and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += mul * sign
            continue
        units += mul
        req = request(k, D, address)
        shape, pr = D[z]
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in req[1]]
        d = req[1][0]
        bands, pure = saving(d, z, address, len(shape[0]))
        for m, cost in pr.items():
            factor = 1 - pure[int(bool(m % 9))][min(4, (m & -m).bit_length() - 1) - 1]
            F[m, z] += mul * factor * cost
        for m, cost in prices[req].items():
            F[m, z] += mul * cost
        for g in {g for _, g in tail}:
            factor = 1 - bands[0][-1] if g % 5 else 1
            R[g, z] += mul * factor * prod(y for p, y in zip(P, gamma) if not g % p)
        refine = cut[0] in "35" and z >= 3
        Ftop = (refined_profile if refine else high_profile)(shape)
        for i in cells:
            ratio = high_ratio(i, gamma, bands[int(i[1] == 1)])
            X[group(z, i)] += mul * ratio * mass(i) * Ftop[i[:2]]

    def charge(C, m, j):
        if j:
            return max(C[m, z] for z in regions)
        return max(C[m, 0] + C[m, 1], C[m, 3] + C[m, 5])

    shared = {m: (0, 1) for m in (10, 22, 28, 40, 70, 88, 100, 250)}
    direct = {30: (0,), 42: (1,), 66: (0,), 60: (0,), 150: (0,),
              210: (1,), 126: (1,), 270: (address,)}
    for m, dest in others.items():
        assert m not in shared and m not in direct
        if m % 3:
            assert dest in ((0, 1), (3, 5))
            shared[m] = dest
        else:
            assert dest and set(dest) <= set(regions)
            direct[m] = dest
    if cut == "LSX":
        direct[108] = (0, 1)
        direct[162] = (3, 5)
    elif cut.endswith("S"):
        direct[486] = (3, 5)

    if len(cut) == 4:
        if cut[3] == "B":
            direct[96] = (0, 1, int(cut[0]))
        if cut[3] == "O":
            direct[192] = (0, 1, int(cut[0]))
        if cut[3] == "D":
            shared[256] = (0, 1)

    def price(m):
        if m in shared:
            return sum(F[m, z] for z in shared[m])
        if m in direct:
            return max(F[m, z] for z in direct[m])
        return charge(F, m, m % 3 == 0)

    labels = set(mixed) | set(D[0][1])
    assert shared.keys() <= labels and direct.keys() <= labels
    cost = sum(map(price, labels))
    rem = sum(t * charge(R, g, j) for (j, g), t in tail.items())
    assert units > 0
    gap = required - Q(cost, S) - rem - sum(high_total(X, *B))
    margin = gap * 10**15 // units
    print(name, sum(k[0] == "p" for k, _ in cert), margin, flush=True)
    assert margin > 0
    return margin


def cases(here):
    for path in sorted(here.glob("*.gz")):
        cut, tag = path.stem.split("-")
        x, y, z = tag
        assert x in "01J" and y in "01" and z in "01J"
        others = {m: (0, 1) if c == "J" else (int(c),)
                  for m, c in ((198, x), (330, z))}
        yield path.stem, cut, int(y), others


def run(here=here, cases=cases):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    workers = int(sys.argv[3])
    assert workers >= 1 and sys.argv[4:] in ([], ["--fast"], ["--signed"])
    func = task
    if "--fast" in sys.argv:
        func = accelerate
    elif "--signed" in sys.argv:
        from all270.signed import task as func
    jobs, records = set(), {}
    for name, cut, address, others in cases(here):
        assert name not in records
        D = domain(cut)
        with gzip.open(here / (name + ".gz")) as f:
            cert = json.load(f)
        records[name] = cut, D, cert, address, others
        jobs.update(request(k, D, address) for k, _ in cert if k[0] == "p")
    assert set(records) == {p.stem for p in here.glob("*.gz")}
    jobs = sorted(jobs)
    print("files", len(records), "orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(func, jobs, chunksize=4)))
    margins = [
        check(name, c, D, cert, B, prices, address, extra)
        for name, (c, D, cert, address, extra) in records.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if "--fast" in sys.argv:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
if __name__ == "__main__":
    run()
