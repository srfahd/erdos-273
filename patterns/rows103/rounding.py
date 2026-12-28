"""Reproduce the difference in rounding errors without repricing identical listed costs."""

from confirm import (
    Q,
    S,
    P,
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
    Counter,
    prod,
    json,
    gzip,
    Path,
    sys,
)
import confirm as first

B = 10**14


def charge(C, j, m):
    if j:
        return max(C[j, m, z] for z in first.regions)
    return max(C[j, m, 0] + C[j, m, 1], C[j, m, 3] + C[j, m, 5])


def ceil(x):
    return Q(-((-x * B) // 1), B)


def losses(cut, K):
    D = first.domain(cut)
    cert = json.load(gzip.open(first.here / (cut + ".gz")))
    X, RR, XC, RC = Counter(), Counter(), Counter(), Counter()
    demand, weight = Q(0), 0
    for k, v in cert:
        z = k[1]
        if k[0] == "H":
            for i, sign in forms[k[2]]:
                X[group(z, i)] += v * sign
                XC[group(z, i)] += mass(i) * ceil(v * sign / mass(i))
            continue
        shape = D[z][0]
        weight += v
        demand += Q(v * sum(shape[0]), 256 * 3 ** shape[1])
        gamma = [Q(1000, 1000 - a) for a in k[3:6]]
        for (j, g), t in tail.items():
            r = t * prod(y for p, y in zip(P, gamma) if not g % p)
            RR[j, g, z] += v * r
            RC[j, g, z] += v * Q(up(r), S)
        F = (refined_profile if cut[0] in "35" and z >= 3 else high_profile)(shape)
        for i in cells:
            r = (
                prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                * F[i[:2]]
            )
            X[group(z, i)] += v * mass(i) * r
            XC[group(z, i)] += v * mass(i) * ceil(r)
    diff = [
        demand - Q(demand * S // 1, S),
        sum(charge(RC, j, g) - charge(RR, j, g) for j, g in tail),
        sum(high_total(XC, *K)) - sum(high_total(X, *K)),
    ]
    total = sum(diff)
    print(
        cut, *(v * 10**21 // weight for v in diff), total * 10**21 // weight, flush=True
    )
    assert Q() <= total * 10**15 / weight < 1


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K = revised(note, update)
    print("scaled by 10^21 rounded down")
    print("tag demand tail high total")
    for path in sorted(first.here.glob("*.gz")):
        losses(path.stem, K)
    print("PASS")
