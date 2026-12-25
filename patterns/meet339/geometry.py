"""Cross-check 40 on the reduced period, independently of check.py."""

from collections import Counter
from itertools import product

heads = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
free = [i for i in range(720) if all(i % m != a for m, a in heads.items())]
targets = [b for b in range(40) if any(i % 40 == b and i % 16 == 2 for i in range(720))]
assert targets == [2, 10, 18, 26, 34]
for c in targets:
    r = next(i for i in range(80) if i % 5 == c % 5 and i % 16 == 10)
    assert all((i % 40 == c) == (i % 80 == r) for i in free)
stats = Counter()
for a, b in product(range(36), range(72)):
    left = {x for x in free if x % 36 == a}
    right = {x for x in free if x % 72 == b}
    if not left - right or not right - left:
        continue
    if a % 2 == 0 and (b % 2 == 0 or a % 4 == 2):
        continue
    key = a % 2, b % 2, b % 8 == 2
    stats[key] += 1
assert stats == {
    (0, 1, False): 36,
    (1, 0, False): 54,
    (1, 0, True): 18,
    (1, 1, False): 4,
}
print("Surviving 40 addresses, pairs", len(targets), sum(stats.values()))
print("PASS")
