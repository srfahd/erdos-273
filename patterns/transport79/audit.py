"""Audit the listed masks afresh via Hall tests on rank atoms."""

from pathlib import Path
from math import gcd, isqrt
from collections import Counter
import csv, sys, re
from itertools import product
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")


def classes(cases, targets):
    with open(cases) as h:
        records = {int(r["once"]): r for r in csv.DictReader(h)}
    data, entries, parities = [], [], []
    for line in Path(targets).read_text().splitlines():
        t, gap, s, u, v = line.split()
        assert t == "target"
        g, s, u, v = map(int, (gap, s, u, v))
        entries.append((g, s, u, v))
        r = records[s]
        off = 1 - int(r["a6"])
        left = [
            x
            for x in range(720)
            if x % 36 != u
            and x % 72 != v
            and all(
                (x - off) % m != int(r["a" + str(m)]) for m in (4, 6, 10, 12, 16, 18)
            )
        ]
        assert len(left) == g
        parity = (off + int(r["a10"])) % 2
        parities.append(parity)
        data.append(
            tuple(
                frozenset(x % 144 for x in left if (x % 2 != parity) * 3 + x % 3 == j)
                for j in range(6)
            )
        )
    assert len(data) == 176
    return data, entries, parities


@cache
def diagram(U):
    w = sorted(Counter(x % 9 for x in U).values(), reverse=True)
    return tuple((w + [0, 0, 0])[:3])


atoms = list(product(range(1, 5), (1, 2)))


@cache
def count(w):
    # Rank 4 and 2, respectively, stand for their upper tails.
    freq = Counter(
        (4 - x.bit_length(), 2 - int(y != 0)) for y, n in enumerate(w) for x in range(n)
    )
    assert sum(freq.values()) == sum(w)
    return tuple(freq[t] for t in atoms)


def subsets(n):
    for bits in range(1, 1 << n):
        yield tuple(i for i in range(n) if bits >> i & 1)


def neighbours(S):
    return tuple(
        j
        for j, (a, b) in enumerate(atoms)
        if any(a >= atoms[i][0] and b >= atoms[i][1] for i in S)
    )


hall = [(S, neighbours(S)) for S in subsets(8)]


@cache
def flow(p, w):
    # Each selected point demands |p| copies. Each template point supplies
    # |w| copies and can serve any point of coordinatewise lower ranks.
    left, right = count(w), count(p)
    for S, N in hall:
        if sum(left[i] for i in S) * sum(p) > sum(right[i] for i in N) * sum(w):
            return False
    return True


@cache
def fit(p, q):
    # All triples before sorting, without a monotonicity assumption.
    return any(
        sum(w) >= sum(p) and flow(p, tuple(sorted(w, reverse=True)))
        for w in product(*(range(d + 1) for d in q))
    )


@cache
def match(P, Q):
    # A second Hall test gives the matching of triples.
    return all(
        sum(any(fit(P[i], q) for i in S) for q in Q) >= len(S) for S in subsets(3)
    )


def ok(P, Q):
    return match(P[:3], Q[:3]) and match(P[3:], Q[3:])


@cache
def pure(U):
    # Check every pure modulus explicitly using gcd fibres.
    ans = []
    for m in labels:
        d = gcd(m, 144)
        ans.append(max(Counter(x % d for x in U).values(), default=0))
    return ans


labels = []
for n in range(4, 10**6 + 1, 2):
    if n in (4, 6, 12, 16, 18, 36, 72):
        continue
    k = n
    while k % 2 == 0:
        k //= 2
    while k % 3 == 0:
        k //= 3
    if k == 1 and all((n + 1) % p for p in range(2, isqrt(n + 1) + 1)):
        labels.append(n)


def run():
    data, entries, parities = classes(*sys.argv[1:3])
    cases = [tuple(diagram(r) for r in p) for p in data]
    seen = set()
    panel = set()
    swaps = Counter()
    for line in Path(sys.argv[3]).read_text().splitlines():
        if " via " not in line:
            continue
        row = [int(x) for x in re.findall("[0-9]+", line.rsplit(" ", 1)[0])]
        i, j = row[0], row[5]
        assert len(row) == 11 and 0 <= j < 176
        assert tuple(row[1:5]) == entries[i] and tuple(row[6:10]) == entries[j]
        assert parities[i] == parities[j]
        key, mask = line.split()[-2:]
        assert (
            i not in seen
            and len(key) == 6
            and sorted(key[:3]) == list("012")
            and sorted(key[3:]) == list("345")
        )
        seen.add(i)
        panel.add(j)
        retained = set(x for x in range(144) if int(mask, 16) >> x & 1)
        assert retained <= set().union(*data[i]) and int(mask, 16) < 2**144
        for P, k in zip(data[j], key):
            V = frozenset(data[i][int(k)] & retained)
            assert len(V) == len(P)
            assert flow(diagram(P), diagram(V))
            assert all(a <= b for a, b in zip(pure(V), pure(P)))
            if diagram(P) != diagram(V):
                assert pure(V) == pure(P)
                swaps[diagram(P), diagram(V)] += 1
    assert seen == set(range(176))
    hist = Counter(sum(ok(t, cases[k]) for k in panel) for t in cases)
    print("Template and target counts", len(panel), len(seen))
    print("Pure labels", len(labels))
    print("No witnesses require a parity swap")
    print("Width changes", sorted(swaps.items()))
    print("Relaxed hits per candidate", sorted(hist.items()))
    assert len(panel) == 79 and max(hist) == 1
    print("PASS")


if __name__ == "__main__":
    run()
