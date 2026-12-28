"""Placement F replay for 0101000 and 0101103 with 60 in region 1."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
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
    up,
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

sys.path.insert(0, str(here))
from sieve import task, saving, high_ratio, accelerate


def saving_on_grid(d, z, half, address, shape):
    """For n rows retain at least n-72 of the original nine rows of 270."""
    bands, pure, excess = saving(d, z, half, address)
    if z > 1:
        return bands, pure, excess
    widths, j = shape
    assert j == 5 and len(widths) in (78, 80, 81) and set(widths) == {128} and excess == 0
    if len(widths) == 81:
        return bands, pure, excess
    lo, hi = bands
    floor, avg = pure
    k = 81 - len(widths)
    adjusted = tuple(
        (5 * k * x + (54 - 6 * k) * y) / (54 - k) for x, y in zip(lo, hi)
    )
    mean = tuple(
        (8 * k * x + (81 - 9 * k) * y) / (81 - k) for x, y in zip(floor, avg)
    )
    return (lo, adjusted), (floor, mean), excess


def request(row, D, half, address):
    shape, caps, order = original_request(row, D)
    return shape, caps, order, saving_on_grid(caps[0], row[1], half, address, shape)[0]


def check(word, cut, D, cert, B, prices, half, address, fixed198, fixed126=False):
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
        req = request(k, D, half, address)
        shape, pr = D[z]
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in req[1]]
        d = req[1][0]
        bands, pure, extra = saving_on_grid(d, z, half, address, shape)
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1]) * extra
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

    assert word in ("0101000", "0101103")
    shared = {m: (0, 1) for m in (10, 22, 28, 40, 70, 100, 250)}
    shared[88] = (0, 1) if word == "0101000" else (3, 5)
    direct = {30: (0,), 42: (1,), 66: (int(word[4]),), 60: (1,), 150: (0,)}
    if fixed126:
        direct[126] = (1,)
    if address != 4:
        direct[270] = {0: (0,), 1: (1,), 3: (3, 5), 5: (1, 3, 5)}[address]
    if fixed198 != "J":
        direct[198] = (3, 5) if fixed198 == "S" else (int(fixed198),)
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
    print(
        word,
        cut,
        half,
        address,
        fixed198,
        gap * 10**15 // units,
        flush=True,
    )
    assert gap > 0
    return gap * 10**15 // units


def verify_cases():
    space = set(product(regions, regions, (0, 1)))
    for p in sorted(here.glob("*.gz")):
        w, tag = p.stem.split("-")
        assert w == "0101000"
        fixed, k, r = tag
        h = int(r) if r != "J" else 2
        addr = {"0": 0, "1": 1, "S": 3, "J": 4, "X": 5}[k]
        x = (3, 5) if fixed == "S" else (int(fixed),)
        y = {0: (0,), 1: (1,), 3: (3, 5), 4: regions, 5: (1, 3, 5)}[addr]
        for point in product(x, y, (0, 1) if h == 2 else (h,)):
            space.remove(point)
        yield w, "555T", domain("555T"), json.load(gzip.open(p)), h, addr, fixed
    assert space == {(0, 0, 0)}
    print("open", len(space), sorted(space))


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    assert workers >= 1 and sys.argv[4:] in ([], ["--fast"])
    func = accelerate if sys.argv[4:] else task
    cases = list(verify_cases())
    jobs = sorted(
        {
            request(k, D, h, addr)
            for w, c, D, cert, h, addr, f in cases
            for k, v in cert
            if k[0] == "p"
        }
    )
    print("files", len(cases), "orders", len(jobs), flush=True)
    if workers == 1:
        prices = dict(zip(jobs, map(func, jobs)))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            prices = dict(zip(jobs, pool.map(func, jobs, chunksize=8)))
    margins = [
        check(w, c, D, cert, B, prices, h, addr, f)
        for w, c, D, cert, h, addr, f in cases
    ]
    print("minimum", min(margins))
    print("PASS for 31 of 32 assignments")


if "--fast" in sys.argv:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
if __name__ == "__main__":
    run()
