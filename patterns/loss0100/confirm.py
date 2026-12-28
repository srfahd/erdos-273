"""Independent whole-region replay for 0130100, with rank-zero discounts."""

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
from loss0100.occupancy import discounts, high_ratio, cylinder_discount, task


def request(row, D, sixty=0, extra150=False):
    shape, caps, order = original_request(row, D)
    return shape, caps, order, discounts(caps[0], row[1], sixty, extra150)


def check(word, cut, D, cert, B, prices, branch=None):
    assert (
        branch in ("N", "S", "J") if word in ("0000100", "0001100") else branch is None
    )
    extra150 = branch == "S"
    sixty = int(word[3])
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
        req = request(k, D, sixty, extra150)
        shape, pr = D[z]
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in req[1]]
        d = req[1][0]
        for m, cost in pr.items():
            factor = 1 - cylinder_discount(
                d, z, 1 if m % 4 == 2 else 0, sixty, extra150
            )
            F[m, z] += mul * factor * cost
        for m, cost in prices[req].items():
            F[m, z] += mul * cost
        for g in {g for _, g in tail}:
            factor = 1 - cylinder_discount(d, z, 0, sixty, extra150) if g % 5 else 1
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

    shared = {m: (0, 1) for m in (10, 28, 40, 70)}
    shared[22] = (3, 5)
    shared[88] = (0, 1)
    direct = {30: (0,), 42: (1,), 66: (1,), 60: (sixty,)}
    if branch:
        shared[22] = (0, 1)
        direct[42] = (0,)
        if branch == "S":
            direct[150] = (0,)
        if branch == "N":
            direct[150] = (1, 3, 5)
    elif word != "0130100":
        assert word in (
            "0100303",
            "0100503",
            "0100J03",
            "0101003",
            "0101303",
            "0101503",
            "0101J03",
            "0101300",
            "0101500",
            "0101J00",
        )
        shared[22], shared[88] = (0, 1), ((3, 5) if word[-1] == "3" else (0, 1))
        direct[66] = (3, 5) if word[4] == "J" else (int(word[4]),)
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
        cut if branch is None else branch + "-" + cut,
        gap * 10**15 // units,
        flush=True,
    )
    assert gap > 0
    return gap * 10**15 // units


def key(a, b, c, u, v, p):
    if b in (0, 1):
        return str(b) + (str(c) if c < 2 else "S")
    if a in (0, 1):
        return "LSX"
    if a != b:
        return str(a) + str(b) + "X"
    leaf = str(a) + str(b) + str(c)
    if c == 0:
        return leaf
    if u != 8 - a:
        return leaf + "B"
    if v != u:
        return leaf + "O"
    if a == c:
        return None  # The two binary parities are checked by quarters.
    return leaf + ("D" if p == 0 else "T")


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    counts = Counter(key(*t, p) for t in product(regions, repeat=5) for p in (0, 3))
    assert counts.pop(None) == 4 and sum(counts.values()) == 2044
    cuts = set(counts)
    assert len(cuts) == 31
    if len(sys.argv) > 4:
        chosen = set(sys.argv[4:])
        assert chosen and chosen <= cuts
        print("subset", len(chosen), "of", len(cuts))
        cuts = chosen
    else:
        assert {p.stem for p in here.glob("*.gz")} == cuts
    jobs, rows = set(), []
    for cut in sorted(cuts):
        D = domain(cut)
        cert = json.load(gzip.open(here / (cut + ".gz")))
        jobs.update(request(k, D) for k, v in cert if k[0] == "p")
        rows.append(("0130100", cut, D, cert))
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = [check(*row, B, prices) for row in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
