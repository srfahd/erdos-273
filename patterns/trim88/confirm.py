"""Independent exact replay on the original grid of size 144, 1296 or 3888."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import chain, product
from math import gcd, lcm, prod
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "trim162"))
from trim162.confirm import (
    Q,
    S,
    P,
    pure,
    mixed,
    cells,
    experiment,
    tail,
    up,
    tables,
    forms,
    mass,
    high_total,
    group,
    high_profile,
    activities,
    revised,
)

regions = (0, 1, 3, 5)


def domain(cut):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    tags = (3, 5, 4, 1, 2, 0)
    cut = {"c35": "SS", "r0": "0", "r1": "1"}.get(cut, cut)
    if cut in ("0", "1"):
        removed, j, label = int(cut), 4, 162
    elif cut in ("S0", "S1"):
        removed, j, label = int(cut[1]), 5, 486
    else:
        assert cut == "SS"
        removed, j, label = None, 2, None
    mod = 16 * 3**j
    U = [x for x in range(mod) if all(x % m != r for m, r in head.items())]
    out = {}
    for z in regions:
        # Either large region is a full fibre modulo 6. Translation by
        # multiples of 6 in that fibre makes the omitted row arbitrary.
        V = [
            x
            for x in U
            if tags[3 * (x % 2) + x % 3] == z
            and not (z == removed and x % 3**j == (2 if z == 0 else 0))
        ]
        assert len(V) == (24, 24, 0, 4, 0, 6)[z] * 3 ** (j - 2) - 8 * (z == removed)
        widths = Counter(x % 3**j for x in V).values()
        # Represent every shape at one common resolution to share orders.
        same = [16 * n for n in widths for _ in range(3 ** (5 - j))]
        shape = (tuple(sorted(same, reverse=True)), 5)
        fees = {}
        for m in pure + [108]:
            if m == label:
                continue
            n = max(Counter(x % gcd(m, mod) for x in V).values())
            fees[m] = up(Q(n, lcm(m, mod)))
        out[z] = shape, fees
    return out


def request(row, D):
    tag, z, h, a, b, c, p, t, order = row
    assert tag == "p" and all(type(v) == int for v in row[1:-1])
    assert z in regions and h == 2 and (p, t) == (5, 0)
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (a, b, c)))
    assert all(type(m) == int for m in order) and sorted(order) == sorted(mixed)
    return D[z][0], (a, b, c), tuple(order)


def task(req):
    shape, caps, order = req
    return experiment(caps, 5, 0)(order, activities(shape))


def check(word, cut, D, cert, B, prices):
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
        req = request(k, D)
        shape, pr = D[z]
        required += Q(mul * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in req[1]]
        for m, cost in chain(pr.items(), prices[req].items()):
            F[m, z] += mul * cost
        for g in {g for _, g in tail}:
            R[g, z] += mul * prod(y for p, y in zip(P, gamma) if not g % p)
        for i in cells:
            ratio = prod(
                y if bit else (p - y) / (p - 1) for p, y, bit in zip(P, gamma, i[2:])
            )
            X[group(z, i)] += mul * ratio * mass(i) * high_profile(shape)[i[:2]]

    def charge(C, m, j):
        if j:
            return max(C[m, z] for z in regions)
        return max(C[m, 0] + C[m, 1], C[m, 3] + C[m, 5])

    shared = {m: (0, 1) for m in (10, 28, 40, 70)}
    shared[22] = (0, 1) if word[2] == "0" else (3, 5)
    shared[88] = (0, 1) if word[6] == "0" else (3, 5)
    direct = {
        30: (0,),
        42: (int(word[1]),),
        66: (int(word[4]),),
        60: (0, 1) if word[3] == "." else (int(word[3]),),
    }
    if cut.startswith("S") or cut == "c35":
        direct[162] = (3, 5)
    if cut == "SS":
        direct[486] = (3, 5)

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
    print(word, cut, gap * 10**15 // units, flush=True)
    assert gap > 0
    return gap * 10**15 // units


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows = set(), []
    for label, groups in (
        ("", ["000.103", "0001000"]),
        ("other", ["013.003", "013.300", "013.500"]),
        ("split", ["013.000", "013.303", "013.503", "0131103"]),
    ):
        cuts = ("0", "1", "S0", "S1", "SS") if label == "split" else ("c35", "r0", "r1")
        folder = here / label
        assert {p.stem for p in folder.glob("*.gz")} == {
            w + "-" + c for w, c in product(groups, cuts)
        }
        for word, cut in product(groups, cuts):
            D = domain(cut)
            cert = json.load(gzip.open(folder / (word + "-" + cut + ".gz")))
            jobs.update(request(k, D) for k, v in cert if k[0] == "p")
            rows.append((word, cut, D, cert))
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = [check(*row, B, prices) for row in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
