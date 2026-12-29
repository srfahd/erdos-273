"""Rational comparisons for 0100000 with optional regional deletion of 88."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import prod
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import (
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
    request,
    high_ratio,
    task,
    cuts,
)


def signed_floor(
    cut, D, cert, B, prices, label, omit=0, extra=None, order_cost=request
):
    assert omit in (0, 1) or (omit is None and label == "F")
    tag = label[0]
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
        req = order_cost(k, D, tag)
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
    # Omit 88 only where the other classes already cover every point.
    shared[88] = (0, 1) if omit is None else (1 - omit,)
    direct = {30: (0,), 42: (1,), 60: (0,), 66: (0,)}
    if tag != "J":
        # For the omission in region 1, use odd150Z as well.
        outside = (1,) if omit == 1 else (1, 3, 5)
        direct[150] = outside if tag == "N" else (0,)
    if tag in "CF":
        shared[250] = (3, 5) if tag == "C" else (0, 1)
    if label.startswith("F") and label != "F":
        direct[198] = tuple(map(int, label[1:]))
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

    if extra is not None:
        assert (label, omit) in (("F0", 1), ("F", None))
        for m, dest in extra.items():
            assert m not in direct and m not in shared and dest
            if m % 3 == 0:
                assert set(dest) <= set(regions)
                direct[m] = dest
            else:
                assert dest in ((0,), (3,))
                shared[m] = (0, 1) if dest == (0,) else (3, 5)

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

    return gap * 10**15 // units


def check(
    cut, D, cert, B, prices, label, omit=0, extra=None, name=None, order_cost=request
):
    floor = signed_floor(cut, D, cert, B, prices, label, omit, extra, order_cost)
    print("0100000", name or (label + "-" + cut), floor, flush=True)
    assert floor > 0
    return floor


def run(here=here, omit=0):
    assert omit in (0, 1)
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    jobs, rows, names = set(), [], set()
    for cut in sorted(cuts()):
        D = domain(cut)
        tags = {p.stem.split("-")[0] for p in here.glob(f"*-{cut}.gz")}
        if omit == 1:
            assert tags in ({"N", "C", "F1", "F35"}, {"N", "C", "F0", "F1", "F35"})
        elif cut in ("00", "01"):
            assert tags == {"J"}
        elif cut in ("333T", "555T", "333D", "555D"):
            assert tags == {"N", "C"}
        elif cut in ("0S", "551B"):
            assert tags == {"N", "C", "F"}
        elif cut.endswith(("O", "B")):
            assert tags == {"N", "C", "F035", "F1"}
        else:
            assert tags == {"N", "C", "F0", "F1", "F35"}
        for label in sorted(tags):
            name = label + "-" + cut
            names.add(name)
            cert = json.load(gzip.open(here / (name + ".gz")))
            jobs.update(request(k, D, label[0]) for k, v in cert if k[0] == "p")
            rows.append((cut, D, cert, label))
    assert {p.stem for p in here.glob("*.gz")} == names
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    worker = task
    if "--fast" in sys.argv:
        from loss0100.fast import task as worker
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(worker, jobs, chunksize=4)))
    margins = [check(c, D, cert, B, prices, label, omit) for c, D, cert, label in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
