"""Maximize the combined charges when 210 shares the progression of 30."""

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

from loss0100.occupancy import high_ratio, task
from agree.confirm import cuts
from functools import cache
from itertools import product


@cache
def discounts(d, z, region):
    if z >= 3:
        return (Q(),) * 4
    minimum = Q(1)
    low = Q(max(0, 200 + 200 * (z == 0) + 40 * (z == region) - d), 1000 - d)
    for r40, r60, r100 in product((1, 3, 5, 7), (1, 3), (1, 3)):
        total = Q()
        for x in (1, 3, 5, 7):
            count = 1 + (z == 0) + (x == r40) + (z == 1 and x % 4 == r60)
            length = min(800, count * 200 + 40 * (x % 4 == r100) + 40 * (z == region))
            total += Q(max(0, length - d), 1000 - d)
        minimum = min(minimum, total / 4)
    edge = 2 * minimum - low
    assert 0 <= low <= edge <= Q(800 - d, 1000 - d)
    return edge, low, low, low


def request(row, D, region):
    shape, caps, order = original_request(row, D)
    return shape, caps, order, discounts(caps[0], row[1], region)


def check(cut, region, D, cert, B, prices):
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
        req = request(k, D, region)
        shape, pr = D[z]
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in req[1]]
        edge, lo, _, _ = req[3]
        for m, cost in pr.items():
            factor = 1 - ((edge + lo) / 2 if m % 4 == 2 else lo)
            F[m, z] += mul * factor * cost
        for m, cost in prices[req].items():
            F[m, z] += mul * cost
        for g in {g for _, g in tail}:
            factor = 1 - lo if g % 5 else 1
            R[g, z] += mul * factor * prod(y for p, y in zip(P, gamma) if not g % p)
        refine = cut[0] in "35" and z >= 3
        Ftop = (refined_profile if refine else high_profile)(shape)
        for i in cells:
            ratio = high_ratio(i, gamma, req[3])
            X[group(z, i)] += mul * ratio * mass(i) * Ftop[i[:2]]

    def charge(C, m, j):
        if j:
            return max(C[m, z] for z in regions)
        return max(C[m, 0] + C[m, 1], C[m, 3] + C[m, 5])

    shared = {m: (0, 1) for m in (10, 22, 28, 40, 70, 88)}
    shared[100] = (0, 1)
    direct = {30: (0,), 42: (1,), 60: (1,), 66: (1,), 150: (region,), 210: (0,)}
    if region == 0:
        shared[250] = (3, 5)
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

    floor = gap * 10**15 // units
    print("0101100", f"{region}-{cut}", floor, flush=True)
    assert floor > 0
    return floor


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows = set(), []
    for cut in sorted(cuts()):
        D = domain(cut)
        for region in (0, 1):
            cert = json.load(gzip.open(here / f"{region}-{cut}.gz"))
            jobs.update(request(k, D, region) for k, v in cert if k[0] == "p")
            rows.append((cut, region, D, cert))
    assert {p.stem for p in here.glob("*.gz")} == {f"{r}-{c}" for c, r, _, _ in rows}
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    worker = task
    if "--fast" in sys.argv:
        from loss0100.fast import task as worker
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(worker, jobs, chunksize=4)))
    margins = [check(c, r, D, cert, B, prices) for c, r, D, cert in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
