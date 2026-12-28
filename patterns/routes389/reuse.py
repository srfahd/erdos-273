"""Reprice selected whole-region comparisons at each remaining complete word."""

import os
from collections import Counter
import gzip, json, sys
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update
from high389 import prices

if not __debug__:
    raise RuntimeError("Enable assertions")

seq = (30, 42, 22, 60, 66, 70, 88)
core.K, core.E = prices.table(update, core)
certs = json.load(gzip.open(here / "paths.gz"))
all_whole = os.environ.get("INCLUDE_WHOLE") == "1"
if all_whole or os.environ.get("INCLUDE_EXTRA") == "1":
    certs.update(json.load(gzip.open(here / "extra.gz")))
words = [
    "".join(w)
    for w in product("035", "0135", "03", "0135", "0135", "03", "03")
    if not "".join(w).startswith(tuple(certs))
]
assert 0 < len(words) <= 115
if all_whole:
    more = here.parent / "whole389"
    for filename in ("whole.gz", "extra.gz"):
        block = json.load(gzip.open(more / filename))
        assert set(block) <= set(words) and certs.keys().isdisjoint(block)
        certs.update(block)
    words = [w for w in words if w not in certs and w[5] == "0"]
    assert len(certs) == 72 and len(words) == 37


class Reprice(Replay):
    def check(self, fixed, cert):
        gap = super().check(fixed, cert)
        terms, _, _ = cert
        total = sum(v for k, v in terms)
        costs = Counter()
        for k, v in terms:
            z, prices0, _ = self.make(*k[:6], tuple(k[6]))
            for m in seq:
                costs[m, z if m % 3 == 0 else 3 * (z // 3)] += (
                    v * prices0[self.obs.index(m)]
                )
        initial = sum(
            costs[m, fixed[m]] if m in fixed else max(costs[m, z] for z in range(6))
            for m in seq
        )
        self.alternatives = {}
        for word in words:
            new = sum(costs[m, int(d)] for m, d in zip(seq, word))
            self.alternatives[word] = gap + core.F(initial - new, core.S * total)
        return gap


r = Reprice(10, 6)
best = {}
for path, rows in certs.items():
    r.test(rows, {10: 0, 28: 0, 40: 0, **dict(zip(seq, map(int, path)))})
    for w, x in r.alternatives.items():
        best[w] = max(best.get(w, (x, path)), (x, path))
print("word,best_floor,source")
for w, (x, k) in sorted(best.items()):
    print(w, x * 10**15 // 1, k, sep=",")
