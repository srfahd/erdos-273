"""Whole-region second calculation using only the rederivation and numeric tables."""

from pathlib import Path
import gzip, json, sys
from itertools import chain
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from zipfile import ZipFile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "rederive339"))
from rebuild import tables, high_total, high_profile, mass, forms, group, task
from kernel import cells, Q, S, P, prod, Counter, listed, tail, pure, up, gcd, lcm


def revised(note, update):
    z = "Erdos-273-ridge-four-Sergio-Perez"
    with ZipFile(update / "packages" / "1-prices" / (z + ".zip")) as f:
        high = f.read(z + "/high.txt")
        local = f.read(z + "/profile.txt")
    assert (
        sha256(high).hexdigest()
        == "eb0a77a55721dbf3c83631fe9f6485ac009522b29179aab7bc4f238d7571aafd"
    )
    assert (
        sha256(local).hexdigest()
        == "5c7704ddc381cb25acd29f62ce3495320ee683801978a3096e62997f0254d7e0"
    )

    def read(data):
        return [tuple(map(int, s.split())) for s in data.splitlines()]

    early = read((note / "early/early.txt").read_bytes())[1:]
    outer = read(high)[1:]
    (scale, e), *d = read(local)
    assert scale == S and e == 64 and len(early) == len(outer) == len(d) == 96
    out = {}
    for n, (i, a, b, (j, t)) in enumerate(zip(cells, early, outer, d)):
        assert a[:5] == i == b[:5] and n == j
        out[i] = t + a[-2] - a[-1] + b[-2] - b[-1]
    assert sum(out.values()) + e == 1063892636665223
    return out, e


def domain(a, b):
    # Stay on the original grid. Only relabel comparison regions.
    H = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    if b is None:
        del H[72]
    U = [x for x in range(144) if all(x % m != r for m, r in H.items())]
    tags = (3, 5, 4, 1, 2, 0)
    out = {}
    for z in range(6):
        V = [x for x in U if tags[x % 2 * 3 + x % 3] == z]
        w = tuple(
            sorted(
                [n for n in Counter(x % 9 for x in V).values() for _ in range(3)],
                reverse=True,
            )
        )
        fees = {}
        for m in pure + ([72, 108] if b is None else [108]):
            v = max(Counter(x % gcd(m, 144) for x in V).values(), default=0)
            fees[m] = up(Q(v, lcm(m, 144)))
        out[z] = w, fees
    assert {z for z in out if out[z][0]} == {0, 1, 3, 5}
    if b is not None and not b % 2:
        assert out[0] == out[1]
    return out


def request(row, D):
    _, z, h, a, b, c, p, t, seq = row
    assert h == 2 and z in (0, 1, 3, 5) and p in P and t in (0, 1)
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (a, b, c)))
    return D[z][0], (a, b, c), p, t, tuple(seq)


def check(D, fixed, cert, B, prices, *, placements=None):
    required, units = Q(0), 0
    F, R, X = Counter(), Counter(), Counter()
    for k, mul in cert:
        assert type(mul) == int and mul > 0
        z = k[1]
        if k[0] == "H":
            assert z in (0, 1, 2, 3, 5) and 0 <= k[2] < len(forms)
            for i, sign in forms[k[2]]:
                X[group(z, i)] += mul * sign
            continue
        assert k[0] == "p"
        units += mul
        req = request(k, D)
        shape, pr = D[z]
        required += Q(mul * sum(shape), 432)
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

    def charge(C, n, j):
        if j:
            return max(C[n, z] for z in range(6))
        return max(sum(C[n, z] for z in zs) for zs in (range(3), range(3, 6)))

    # A tuple lists every region in which that class can contribute.
    # An empty tuple means the label is absent on the tested domain.
    if placements is None:
        placements = {10: (0, 1), 28: (3, 5), 40: (3, 5)}
    assert all(n % 3 == 0 and z in (0, 1, 3, 5) for n, z in fixed.items())

    allowed = {**placements, **{n: (z,) for n, z in fixed.items()}}
    labels = set(listed) | set(D[0][1])
    assert not set(fixed).intersection(placements) and allowed.keys() <= labels
    cost = sum(
        sum(F[n, z] for z in allowed[n]) if n in allowed else charge(F, n, n % 3 == 0)
        for n in labels
    )
    rem = sum(t * charge(R, g, j) for (j, g), t in tail.items())
    assert units > 0
    gap = required - Q(cost, S) - rem - sum(high_total(X, *B))
    assert gap > 0
    return gap * 10**15 // units


def run():
    note, update = map(Path, sys.argv[1:3])
    original = tables(note)
    alt = revised(note, update)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    jobs = set()
    rows = []
    for a, b in [
        (6, 10),
        (6, 66),
        (10, 34),
        (10, 6),
        (10, 3),
        (6, 3),
        (6, 22),
        (6, 30),
    ]:
        D = domain(a, b)
        branch = forest.pop(f"{a}-{b}")
        expected = {"0", "3", "5"}
        if b % 2:
            expected.add("1")
        if (a, b) == (10, 3):
            expected = {"all"}
        assert set(branch) == expected
        for key in sorted(expected):
            cert = branch[key]
            jobs.update(request(k, D) for k, v in cert if k[0] == "p")
            rows.append((a, b, D, -1 if key == "all" else int(key), cert))
    assert not forest and len(rows) == 23
    jobs = sorted(jobs, key=lambda r: r[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for a, b, D, r, cert in rows:
        B = alt if (a, b) in ((6, 3), (6, 22), (6, 30)) else original
        print(a, b, r, check(D, {} if r < 0 else {30: r}, cert, B, prices), flush=True)


if __name__ == "__main__":
    run()
