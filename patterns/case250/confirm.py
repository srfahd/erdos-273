"""Rational verification for 0100103 with the positions of 100 and 126 fixed."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import prod
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate210.confirm import (
    Q, S, P, mixed, cells, tail, tables, forms, mass, high_total, group,
    high_profile, refined_profile, revised, regions, domain, high_ratio, task,
    cuts, request,
)


def check(cut, D, cert, B, prices, tag):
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
        req = request(k, D, "V")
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

    shared = {m: (0, 1) for m in (10, 22, 28, 40, 70, 100)}
    shared[88] = (3, 5)
    direct = {30: (0,), 42: (1,), 60: (0,), 66: (1,), 126: (1,)}
    shared[250] = (3, 5)
    direct[150] = (0,)
    direct[210] = (1,)
    direct[198] = (1, 3, 5)
    if tag in "XKZ":
        direct[330] = (1,)
        direct[270] = (0, 1)
        shared[280] = (0, 1)
        direct[198] = (3, 5) if tag == "X" else (1,)
    if tag in "RKZ":
        direct[dict(R=330, K=378, Z=396)[tag]] = (0, 3, 5)
    if tag == "H":
        direct[270] = (3, 5)
    if tag == "L":
        shared[280] = (3, 5)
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
    print("0100103", tag + "-" + cut, floor, flush=True)
    assert floor > 0
    return floor


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows, names = set(), [], set()
    for cut in sorted(cuts()):
        D = domain(cut)
        tags = {p.stem[0] for p in here.glob(f"?-{cut}.gz")}
        assert tags == set("RHLXKZ")
        for tag in sorted(tags):
            name = tag + "-" + cut
            names.add(name)
            cert = json.load(gzip.open(here / (name + ".gz")))
            jobs.update(request(k, D, "V") for k, v in cert if k[0] == "p")
            rows.append((cut, D, cert, tag))
    assert {p.stem for p in here.glob("*.gz")} == names
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    worker = task
    if "--fast" in sys.argv:
        from loss0100.fast import task as worker
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(worker, jobs, chunksize=4)))
    margins = [check(c, D, cert, B, prices, t) for c, D, cert, t in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
