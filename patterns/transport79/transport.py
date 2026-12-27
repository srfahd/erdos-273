"""Find and certify the exact number of templates for unreserved whole-region tests."""

import csv
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import permutations, product, combinations
from math import gcd, isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
cuts = (0, 1, 2, 4, 8)
# Zero-based target indices. Every member is tested as a necessary challenge,
# and the same set is used to exhibit a cover of the 176 input rows.
panel = (
    3,
    5,
    0,
    2,
    4,
    12,
    11,
    15,
    14,
    17,
    18,
    22,
    24,
    19,
    21,
    23,
    35,
    36,
    30,
    31,
    38,
    39,
    50,
    51,
    40,
    41,
    45,
    48,
    47,
    56,
    57,
    60,
    61,
    62,
    63,
    65,
    68,
    69,
    72,
    73,
    75,
    79,
    80,
    82,
    83,
    92,
    93,
    94,
    95,
    96,
    100,
    101,
    105,
    109,
    108,
    110,
    111,
    116,
    117,
    113,
    114,
    115,
    122,
    123,
    124,
    126,
    128,
    125,
    133,
    136,
    138,
    134,
    155,
    156,
    157,
    159,
    161,
    160,
    166,
)
assert len(set(panel)) == len(panel) == 79


def read(files):
    cases, targets = map(Path, files)
    assert (
        sha256(cases.read_bytes()).hexdigest()
        == "d3afc5d14f63c0db3547e16acf752c66929e96ebc1f50037b63c33a3f69f8a88"
    )
    assert (
        sha256(targets.read_bytes()).hexdigest()
        == "84a485a747371292dd40e0bd43f9d124b32c4bb9425d1a9355e1cfc235d90660"
    )
    data = {int(r["once"]): r for r in csv.DictReader(cases.read_text().splitlines())}
    entries = [tuple(map(int, l.split()[1:])) for l in targets.read_text().splitlines()]
    assert len(entries) == len(set(entries)) == 176
    parities = [
        (int(data[s]["a10"]) + 1 - int(data[s]["a6"])) % 2 for g, s, a, b in entries
    ]
    return entries, [shape(data[s], a, b, g) for g, s, a, b in entries], parities


def shape(row, a, b, g):
    shift = 1 - int(row["a6"])
    parity = (int(row["a10"]) + shift) % 2
    rules = {m: (int(row["a" + str(m)]) + shift) % m for m in (4, 6, 12, 16, 18)}
    rules.update({36: a, 72: b})
    free = [v for v in range(144) if all(v % m != k for m, k in rules.items())]
    assert sum(5 - int(v % 2 == parity) for v in free) == g
    groups = tuple(
        tuple(
            tuple(v for v in free if v % 2 == s and v % 9 == r) for r in range(j, 9, 3)
        )
        for s in (parity, 1 - parity)
        for j in range(3)
    )
    return groups


def divisors():
    pure = {2**a * 3**b for a in range(1, 20) for b in range(13)}
    pure = {
        m
        for m in pure
        if m <= 10**6
        and m not in (2, 4, 6, 12, 16, 18, 36, 72)
        and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))
    }
    ds = sorted({gcd(m, 144) for m in pure})
    assert ds == [16, 18, 36, 48, 72, 144]
    return ds


ds = divisors()


@cache
def widths(rows):
    return tuple(sorted(map(len, rows), reverse=True))


@cache
def peaks(rows):
    return tuple(
        max(Counter(x % d for row in rows for x in row).values(), default=0) for d in ds
    )


@cache
def rank(w):
    a, b, c = w
    # Sizes of all upper sets in the product of the two rank chains.
    return tuple(
        min(a, top) + min(b, lower) + min(c, lower)
        for top in cuts
        for lower in cuts
        if lower <= top
    )


@cache
def possible(p, q):
    # Relaxed rule for the lower bound. Keep any widths, including all of q.
    if sum(p) == 0:
        return (p,)
    candidates = []
    for a in range(q[0] + 1):
        for b in range(min(q[1], a) + 1):
            for c in range(min(b, q[2]) + 1):
                w = a, b, c
                if sum(w) >= sum(p) and all(
                    t * sum(p) <= s * sum(w) for s, t in zip(rank(p), rank(w))
                ):
                    candidates.append(w)
    return tuple(candidates)


def compatible(t, u):
    # One permutation per triple, taking the parity of 10 first.
    return all(
        any(
            all(possible(widths(t[i]), widths(u[j])) for i, j in zip(group, order))
            for order in permutations(group)
        )
        for group in (range(3), range(3, 6))
    )


@cache
def retain(P, Q):
    p, q = widths(P), widths(Q)
    for w in sorted(possible(p, q), key=lambda w: w != p):
        if sum(w) != sum(p):
            continue
        for counts in sorted(set(permutations(w))):
            if any(k > len(row) for row, k in zip(Q, counts)):
                continue
            for sub in product(*(combinations(row, k) for row, k in zip(Q, counts))):
                if all(i <= j for i, j in zip(peaks(sub), peaks(P))):
                    assert widths(sub) == w
                    return sub
    return None


def exact(t, u):
    chosen = []
    for group in (range(3), range(3, 6)):
        for order in permutations(group):
            sub = [retain(t[i], u[j]) for i, j in zip(group, order)]
            if None not in sub:
                chosen.extend(zip(order, sub))
                break
        else:
            return None
    return chosen


def run():
    entries, profiles, parities = read(sys.argv[1:])
    lower = Counter()
    for t in profiles:
        hits = [i for i in panel if compatible(t, profiles[i])]
        lower[len(hits)] += 1
    assert max(lower) == 1
    print("relaxed matches per candidate", sorted(lower.items()))
    used = Counter()
    moves = set()
    for i, u in enumerate(profiles):
        for j in panel:
            t = profiles[j]
            if not compatible(t, u):
                continue
            witness = exact(t, u)
            if witness is None:
                continue
            assert parities[i] == parities[j]
            used[j] += 1
            keep = 0
            for source, (z, selected) in zip(t, witness):
                p, w = widths(source), widths(selected)
                if p != w:
                    moves.add((p, w))
                assert sum(p) == sum(w) and all(
                    v <= a for v, a in zip(rank(w), rank(p))
                )
                assert all(set(r) <= set(h) for r, h in zip(selected, u[z]))
                keep += sum(1 << x for row in selected for x in row)
            print(
                i,
                entries[i],
                "via",
                j,
                entries[j],
                "".join(str(z) for z, _ in witness),
                f"{keep:036x}",
            )
            break
        else:
            raise AssertionError(i)
    print("changes", sorted(moves))
    print("targets", sum(used.values()), "templates", len(used))
    assert set(used) == set(panel)


if __name__ == "__main__":
    run()
