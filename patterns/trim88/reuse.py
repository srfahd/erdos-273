"""Reprice 107 weight systems on the untrimmed grid with both 162 and 486 small."""

from collections import Counter
import gzip, json, sys
from frontier import here, words

sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update
from high389 import prices

core.K, core.E = prices.table(update, core)
R = Replay(10, 6)
seq = (30, 42, 22, 60, 66, 70, 88)
certs = {}
for fn in ("routes389/paths", "routes389/extra", "whole389/whole", "whole389/extra"):
    data = json.load(gzip.open(here.parent / (fn + ".gz")))
    assert certs.keys().isdisjoint(data)
    certs.update(data)
assert len(certs) == 72
for path in here.rglob("*.gz"):
    certs[path.stem] = json.load(gzip.open(path))
assert len(certs) == 107


def reprice(cert):
    costs = Counter()
    tests, shapes = [], []
    ids = {m: i for i, m in enumerate(R.l)}
    for k, v in cert:
        assert type(v) == int and v > 0
        if k[0] == "H":
            shapes.append((*k[1:], v))
            continue
        tag, z, h, a, b, c, p, t, order = k
        assert tag == "p" and h == 2
        codes = tuple(ids[m] for m in order)
        tests.append(([z, a, b, c, p, t, list(codes)], v))
        _, fees, _ = R.make(z, a, b, c, p, t, codes)
        for m in (*seq, 162, 486):
            costs[m, z if m % 3 == 0 else 3 * (z // 3)] += v * fees[R.obs.index(m)]
    # The reference gap bills all seven at 0. Put each of 162 and 486
    # at its most expensive small destination for this system of weights.
    fixed = {10: 0, 28: 0, 40: 0, **dict.fromkeys(seq, 0)}
    for m in (162, 486):
        fixed[m] = max((3, 5), key=lambda z: costs[m, z])
    base = R.check(fixed, (tests, shapes, []))
    scale = core.S * sum(v for k, v in tests)
    for word in words:
        diff = sum(costs[m, 0] - costs[m, int(d)] for m, d in zip(seq, word))
        yield word, base + core.F(diff, scale)


best = {}
for tag, cert in sorted(certs.items()):
    for w, x in reprice(cert):
        best[w] = max(best.get(w, (x, tag)), (x, tag))
print("word,best_floor,source")
for w, (x, tag) in sorted(best.items()):
    print(w, x * 10**15 // 1, tag, sep=",")
