"""Independent exact replay of all assignments for 0131100."""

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
    refined_profile,
    activities,
    revised,
)

regions = (0, 1, 3, 5)


def domain(cut):
    # When 486 stays in the price list, its small-side restriction
    # affects the joint maximum but leaves all widths unchanged.
    if cut in ("35ES", "53ES"):
        return trimmed(cut[:2] + "XE")
    if cut.startswith(("3", "5")):
        return trimmed(cut)
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    tags = (3, 5, 4, 1, 2, 0)
    j = 2 if cut == "LSX" else 4 if cut.endswith("S") else 5
    removed = {} if j == 2 else {162: int(cut[0])}
    if j == 5:
        removed[486] = int(cut[1])
    mod = 16 * 3**j
    U = [x for x in range(mod) if all(x % m != r for m, r in head.items())]
    out = {}
    for z in regions:
        # Either large region is a full fibre modulo 6. A nested pair
        # of rows permits discarding an arbitrary additional row.
        r = 2 if z == 0 else 0
        V = [
            x
            for x in U
            if tags[3 * (x % 2) + x % 3] == z
            and not (z == removed.get(162) and x % 81 == r)
            and not (z == removed.get(486) and x % 243 == r + 6)
        ]
        omissions = (3 ** max(0, j - 4)) * (z == removed.get(162))
        omissions += z == removed.get(486)
        assert len(V) == (24, 24, 0, 4, 0, 6)[z] * 3 ** (j - 2) - 8 * omissions
        widths = Counter(x % 3**j for x in V).values()
        same = [16 * n for n in widths for _ in range(3 ** (5 - j))]
        shape = (tuple(sorted(same, reverse=True)), 5)
        fees = {}
        for m in pure + [108]:
            if m in removed:
                continue
            n = max(Counter(x % gcd(m, mod) for x in V).values())
            fees[m] = up(Q(n, lcm(m, mod)))
        out[z] = shape, fees
    return out


def trimmed(cut):
    # Work with rows modulo 243 even for a cut not involving 486.
    # Lift each column modulo 16 to 16 columns modulo 256.
    out = {}
    removed = {108: int(cut[0]), 162: int(cut[1])}
    if cut[2] != "X":
        removed[486] = int(cut[2])
    for z in regions:
        widths = {0: [128] * 81, 1: [128] * 81, 3: [48] * 27 + [16] * 27, 5: [48] * 54}[
            z
        ]
        for m, target in removed.items():
            if z == target:
                del widths[: 243 // gcd(m, 243)]
        # Suffixes specify the additional column deletions. The first
        # digit locates 108 even when 162 or 486 is in another region.
        vertical = {}
        if len(cut) == 4:
            target = int(cut[0])
            opposite = 8 - target
            if cut[3] == "E":
                vertical[96] = (target,)
            if cut[3] in "ODTUVW":
                vertical[96] = (opposite,)
            if cut[3] in "DT":
                vertical[192] = (opposite,)
            if cut[3] in "UV":
                vertical[192] = (target,)
            if cut[3] in "TVW":
                vertical[256] = (3, 5)
        loss = sum(
            256 // gcd(256, m) for m, regions in vertical.items() if z in regions
        )
        widths = [v - loss for v in widths]
        assert min(widths) > 0
        fees = {}
        for m in set(pure + [108]).difference(removed, vertical):
            n = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(m, 243)])
            fees[m] = up(Q(n, lcm(m, 256 * 243)))
        out[z] = (tuple(widths), 5), fees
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
            refine = cut[0] in "35" and z >= 3
            Ftop = (refined_profile if refine else high_profile)(shape)
            X[group(z, i)] += mul * ratio * mass(i) * Ftop[i[:2]]

    def charge(C, m, j):
        if j:
            return max(C[m, z] for z in regions)
        return max(C[m, 0] + C[m, 1], C[m, 3] + C[m, 5])

    shared = {m: (0, 1) for m in (10, 28, 40, 70)}
    shared[22] = (3, 5)
    shared[88] = (0, 1)
    direct = {30: (0,), 42: (1,), 66: (1,), 60: (1,)}
    if cut == "LSX":
        direct[108] = (0, 1)
        direct[162] = (3, 5)
    elif cut.endswith("S"):
        direct[486] = (3, 5)

    if len(cut) == 4:
        if cut[3] == "L":
            direct[96] = (0, 1)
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
    print(word, cut, gap * 10**15 // units, flush=True)
    assert gap > 0
    return gap * 10**15 // units


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    words = ("0131100",)

    def key(a, b, c, u, v, p):
        if b in (0, 1):
            return str(b) + (str(c) if c < 2 else "S")
        if a in (0, 1):
            return "LSX"
        leaf = str(a) + str(b) + ("X" if a != b else str(c))
        if a != b or a != c:
            return leaf
        if u < 2:
            return leaf + "L"
        if u == a:
            return leaf + "E"
        if u != v:
            return leaf + "O"
        return leaf + ("D" if p == 0 else "T")

    cuts = {key(*t, p) for t in product(regions, repeat=5) for p in (0, 3)}
    assert len(cuts) == 25 and {p.stem for p in here.glob("*.gz")} == cuts
    jobs, rows = set(), []
    for word, cut in product(words, sorted(cuts)):
        D = domain(cut)
        cert = json.load(gzip.open(here / (cut + ".gz")))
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
