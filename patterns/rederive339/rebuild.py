"""Reconstruction from a tree of multipliers and raw tables. No reference checker."""

import argparse, gzip, hashlib, json
from itertools import combinations
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from kernel import (
    Q,
    cache,
    Counter,
    prod,
    gcd,
    product,
    P,
    S,
    geometry,
    points,
    descriptor,
    low,
    listed,
    pure,
    profile,
    tail,
    cells,
    up,
)

if not __debug__:
    raise RuntimeError("Enable assertions")
focus = {40: 1, 30: 0, 42: 1, 60: 0, 66: 1}


def leaves():
    source = Path(__file__).resolve().parent.parent / "halves339" / "cert.json.gz"
    assert (
        hashlib.sha256(source.read_bytes()).hexdigest()
        == "c8eeecb0d9aa8214ef33a448394148cda7ae9e8744c1bcdee20d5eeaf9a025dd"
    )
    trees = json.load(gzip.open(source))

    def visit(path, node):
        if type(node[0]) != int:
            yield path, node
            return
        n, kids = node
        assert n in (30, 42, 60, 66, 96) and n not in path
        touched = any(z < 2 for m, z in path.items() if m != 40)
        assert set(kids) == ({"0", "1", "2"} if touched else {"0", "2"})
        for key, sub in kids.items():
            yield from visit({**path, n: int(key)}, sub)

    assert len(trees) == 2
    for h, root in enumerate(trees):
        yield from visit({40: h}, root)


@cache
def region(z, h):
    assert z in (0, 1, 2, 5) and h in (0, 1, 2) and (z != 5 or h == 2)
    return descriptor(points(z, h))


def job(key):
    _, z, h, i, j, k, p, t, order = key
    caps = i, j, k
    assert (
        t in (0, 1)
        and p in P
        and all(0 <= c * q <= 1000 * (q - 1) for c, q in zip(caps, P))
    )
    return region(z, h)[0], caps, p, t, tuple(order)


def task(item):
    return low.__wrapped__(*item)


def prepare(choices, workers):
    jobs = sorted(
        {job(k) for _, node in choices for k, v in node if k[0] == "p"},
        key=lambda x: x[1:],
    )
    if workers == 1:
        return dict(zip(jobs, map(task, jobs)))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return dict(zip(jobs, pool.map(task, jobs, chunksize=3)))


def base(i, a=None, b=None):
    return (i[0] if a is None else a, i[1] if b is None else b, *i[2:])


def mass(i):
    a, b, c, d, e = i
    return Q(
        (4, 2, 1, 1)[a - 1] * (6, 2, 1)[b] * (4, 1)[c] * (6, 1)[d] * (10, 1)[e], 55440
    )


def differences():
    for dim in (1, 2):
        for axes in combinations(range(5), dim):
            for i in cells:
                v = []
                for flags in product((0, 1), repeat=dim):
                    j = list(i)
                    for a, t in zip(axes, flags):
                        j[a] += t
                    if tuple(j) not in cells:
                        break
                    v.append((tuple(j), (-1) ** (dim - sum(flags))))
                else:
                    yield v


forms = list(differences())


@cache
def high_profile(shape):
    hist = profile(shape, 4, 3)
    return {
        (a, b): max(
            Q(hist[a, j], (4, 2, 1, 1)[a - 1] * (18, 6, 2, 1)[j])
            for j in range(4)
            if min(j, 2) == b
        )
        for a, b in product(range(1, 5), range(3))
    }


def tables(root):
    K = Counter()
    error = 0
    for name, digest in [
        (
            "early/early.txt",
            "79a759d87d62c584ddc5b01aa74db81646076386caa2e9ef9c80c37f16706054",
        ),
        (
            "outerx/high.txt",
            "2171904e855702a92229ad649a637dc9c9502e417ce94f0e53290888eb8bf576",
        ),
    ]:
        data = (root / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest
        (scale, *_, err), *rows = [
            tuple(map(int, t.split())) for t in data.splitlines()
        ]
        error += err
        assert scale == S and [i[:5] for i in rows] == cells
        for row in rows:
            K[row[:5]] += row[5] - row[6]
    assert (
        min(K.values()) >= 0
        and sum(K.values()) == 1102085273405307
        and error == 281437906704
    )
    return K, error


def group(z, i):
    # All charges at b=0 are shared by parity.
    return (3 * (z // 3) if i[1] == 0 else z), i


def combine(node, prices):
    # Coefficients multiply conditional charges, not cell masses times charges.
    X, D = Counter(), Counter()
    L, R = Counter(), Counter()
    weight, demand = 0, Q()
    for key, v in node:
        tag, *data = key
        assert type(v) == int
        if tag == "W":
            continue
        if tag == "H":
            z, t = data
            assert v >= 0 and 0 <= z <= 5 and z != 4 and 0 <= t < len(forms)
            for i, s in forms[t]:
                X[group(z, i)] += v * s
        elif tag in ("d0", "d1"):
            z, m, n = data
            side = int(tag[-1])
            v *= (-1) ** side
            assert z in (0, 1, 2) and v >= 0 and 24 <= n < 96
            j = cells[n]
            D[side, group(z, j)] += v * mass(j)
            if m is not None:
                assert 24 <= m < 96 and all(a <= b for a, b in zip(cells[m], j))
                D[side, group(z, cells[m])] -= v * mass(j)
        else:
            assert tag == "p" and v > 0
            z, h = data[:2]
            detail = job(key)
            shape, pr = region(z, h)
            demand += v * Q(sum(shape), 432)
            weight += v
            for n, t in prices[detail].items():
                L[z, h, n] += v * t
            for n, t in zip(pure, pr):
                L[z, h, n] += v * up(t)
            gamma = [Q(1000, 1000 - c) for c in detail[1]]
            for g in {g for _, g in tail}:
                R[z, h, g] += v * prod(x for p, x in zip(P, gamma) if not g % p)
            for i in cells:
                r = prod(
                    x if j else (p - x) / (p - 1) for p, x, j in zip(P, gamma, i[2:])
                )
                f = v * high_profile(shape)[i[:2]] * r * mass(i)
                if h == 2:
                    X[group(z, i)] += f
                elif f:
                    assert i[0] > 1
                    X[group(z, base(i, a=1))] += f
                    D[h, group(z, i)] += f
    for z, i in {g for side, g in D}:
        slope = max(D[0, (z, i)], D[1, (z, i)])
        X[z, i] += slope
        X[z, base(i, a=1)] -= slope
    assert weight > 0
    return weight, demand, L, R, X


@cache
def compatible(n, r):
    return [
        (z, h)
        for z in (0, 1, 2, 5)
        for h in range(3)
        if (z != 5 or h == 2)
        and any(
            (x - r) % gcd(12, n) == 0
            and (x % 2) * 3 + x % 3 == z
            and (h == 2 or x // 2 % 2 == h)
            for x in range(12)
        )
    ]


def low_total(path, L, R):
    def benefit(n):
        best = 0
        for r in range(gcd(n, 12)):
            if (
                n in (10, 22, 28, 30, 40, 42, 60, 66, 96)
                and r % 2
                or n in (28, 60)
                and r % 4 != 0
                or n == 40
                and r % 4 != 2 * path[40]
                or n in path
                and n != 40
                and r % 3 != path[n]
            ):
                continue
            best = max(best, sum(L[z, h, n] for z, h in compatible(n, r)))
        return best

    def rate(j, g):
        t = 4 * 3**j
        return max(sum(R[z, h, g] for z, h in compatible(t, r)) for r in range(t))

    return (
        Q(sum(benefit(n) for n in listed), S),
        sum(t * rate(j, g) for (j, g), t in tail.items()),
    )


def high_total(X, K, E):
    # Decompose X into the two parity baselines and positive specific excesses.
    shared = Counter()
    for (z, i), x in X.items():
        shared[z // 3, base(i, b=0)] += x
    rates = Counter()
    for i in cells:
        if i[1]:
            a = max(0, *(X[z, i] for z in range(6)))
            rates[i] += a / mass(i)
            for s in (0, 1):
                shared[s, base(i, b=0)] -= a
    for i in cells:
        if not i[1]:
            rates[i] = max(0, shared[0, i], shared[1, i]) / mass(i)
    body = sum(rates[i] * K[i] for i in cells)
    error = max(rates.values()) * E
    return Q(body, S), Q(error, S)


def check(path, node, prices, K, E):
    weight, demand, L, R, X = combine(node, prices)
    fee, rem = low_total(path, L, R)
    body, err = high_total(X, K, E)
    net = demand - fee - rem - body - err
    value = net * 10**15 // weight
    if path == focus:
        first, a = next((k, v) for k, v in node if k[0] == "p")
        assert first[:-1] == ["p", 1, 2, 248, 310, 381, 5, 0] and first[-1][:5] == [
            10,
            22,
            42,
            70,
            126,
        ]
        price = prices[job(first)][126]
        assert a == 1025991533940 and price == up(Q(1577, 933984)) == 16884657553021
        print("price at 126, scaled by 10^16", price)
        assert not any(k[0] == "W" for k, v in node)
        print("weight", weight, "tests", sum(k[0] == "p" for k, v in node))
        for label, x in zip(
            ("demand", "listed", "remainder", "cells", "error", "margin"),
            (demand, fee, rem, body, err, net),
        ):
            print(
                label,
                "normalized x 10^18, enclosing integers",
                x * 10**18 // weight,
                -((-x) * 10**18 // weight),
            )
    print(path, value, flush=True)
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tables", type=Path)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    geometry()
    choices = [(path, node) for path, node in leaves() if args.all or path == focus]
    assert len(choices) == (38 if args.all else 1)
    K, E = tables(args.tables)
    if args.all:
        raw = json.load(gzip.open(Path(__file__).with_name("replacement.json.gz")))
        alt = {
            tuple(sorted((int(m), z) for m, z in path.items())): node
            for path, node in raw
        }
        assert len(alt) == len(raw) == 7
        assert all(k[0] != "W" for node in alt.values() for k, v in node)
    else:
        alt = {}
    prices = prepare(choices + [(None, n) for n in alt.values()], args.workers)
    values = []
    positive = tests = 0
    for path, node in choices:
        before = check(path, node, prices, K, E)
        if before <= 0:
            node = alt.pop(tuple(sorted(path.items())))
            print("replacement", end=" ")
            before = check(path, node, prices, K, E)
        else:
            positive += 1
        assert before > 0
        values.append(before)
        tests += sum(k[0] == "p" for k, v in node)
    assert not alt
    print("positive before replacement", positive, "of", len(values))
    print("final tests", tests, "minimum without assignments", min(values))


if __name__ == "__main__":
    main()
