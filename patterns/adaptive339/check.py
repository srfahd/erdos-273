"""Adaptive 5,7,11 cap certificate for the 339 configuration."""

from functools import lru_cache
import sys, json, math
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from case375 import check as prev
from rows import F, SCALE as S, CELLS as T
import rows

HEAD = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}


class Verify(prev.Verify):
    def __init__(self):
        g = rows.enumerate_labels()
        domain = [x for x in range(144) if all(x % m != b for m, b in HEAD.items())]
        self.X = prev.Check(domain, g)
        assert self.X.ms == [21, 21, 21, 0, 0, 8]
        assert len(set(self.X.tags[:3])) == 1
        self.pairs = {p: prev.Pair(domain, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pairs[5].labels)
        self.zms = list(prev.rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        # As in the negative branch of case375, the inherited high verifier uses
        # ordinary pure prices. Our separate correction is in saving().
        self.code = "0"
        self.cap = None

    @lru_cache(None)
    def compute(self, z, a, b, c, p, t, x, y, o):
        self.pair = self.pairs[p]
        assert all(type(u) == int for u in (z, a, b, c, p, t, x, y, *o))
        assert z in (0, 1, 2, 5) and (p == 5 or not x + y) and t in (0, 1)
        assert 0 <= a <= 800 and 0 <= b <= b + y <= 857 and 0 <= c <= c + x <= 909
        assert x <= 90 and y <= 142 and (z != 5 or x == y == 0)
        assert sorted(o) == list(range(len(self.l)))
        order = [self.l[k] for k in o]
        if x + y:
            assert set(order[:3]) == {28, 40, 88}
        A, B, *_ = map(max, zip(*self.pair.labels.values()))
        caps = [(a, b, c), (a, b + y, c), (a, b + y, c + x)]
        old = self.pair.f
        v = dict.fromkeys(self.l, 0)
        for rank, (r, s, u) in enumerate(caps, 1):
            profile = [list(row) for row in old]
            for i in range(A * (B + 1)):
                if min(i // (B + 1) + 1, 3) != rank:
                    profile[z][i] = 0
            self.pair.f = profile
            self.pair.events.clear()
            part = self.pair.prices(z, {5: r, 7: s, 11: u}, t, order)
            for m in self.l:
                v[m] += part[m]
        self.pair.f = old
        val = [v[m] for m in self.l] + [w[z] for w in self.X.V.values()]
        for m in self.zms:
            val.append(
                prev.upper(
                    prev.rem[m]
                    * math.prod(
                        F(1000, 1000 - r)
                        for q, r in zip((5, 7, 11), caps[-1])
                        if m[1] % q == 0
                    )
                )
            )
        W = [rows.tailweights(self.X.f[z], *d) for d in caps]
        w = [prev.up(W[min(v[0], 3) - 1][i]) for i, v in enumerate(T)]
        assert all(w[i] == 0 for i in prev.neg)
        if z == 5:
            val[self.obs.index(60)] = 0
        return z, val, w

    def q(self, h):
        return self.compute(*self.data[h][0][:8], tuple(self.data[h][0][8]))

    def replay(self, f, entry):
        self.data, V, C = entry
        self.nrows += len(self.data)
        self.vary += sum(bool(r[6] or r[7]) for r, t in self.data)
        proof = [[[i, t] for i, (r, t) in enumerate(self.data)], V, C]
        assert f[28] == f[40] == 0
        assert f[88] == 0 or all(r[6] == 0 for r, t in self.data)
        margin = self.check(f, proof) + self.saving(f)
        assert margin > 0, (f, margin)
        return margin

    def saving(self, f):
        weight = [0] * 6
        for line, t in self.data:
            weight[line[0]] += t
        scale = math.lcm(3 * 256, 96, 162, 192, 486, 768)
        # The first four classes select only a binary address after restriction to one even region.
        P = (96, 192, 768, 256)
        Q = (162, 486)
        opts = {
            m: ([f[m]] if m in f else [0, 3] if m == 256 else [0, 1, 2, 5])
            for m in P + Q
        }
        value = lambda m, z: sum(
            weight[j] * self.X.V[m][j] for j in (range(z, z + 3) if m == 256 else [z])
        )
        costs = {m: {z: value(m, z) for z in opts[m]} for m in P + Q}
        prior = sum(max(v.values()) for v in costs.values())
        # With n in region z, the loss from a fixed m is 6/(m*n) or 2/(m*n).
        best = 0
        for a in opts[162]:
            for b in opts[486]:
                total = (costs[162][a] + costs[486][b]) * scale
                for m in P:

                    def price(z):
                        x = costs[m][z] * scale
                        for n, u in ((162, a), (486, b)):
                            if u < 3 and z == (0 if m == 256 else u):
                                factor = 2 if m == 256 else 6
                                assert scale * factor % (m * n) == 0
                                x -= weight[u] * S * (scale * factor // (m * n))
                        return x

                    total += max(map(price, opts[m]))
                best = max(best, total)
        assert best <= prior * scale
        return F(prior * scale - best, scale * sum(weight) * S)

    def tree(self, f, entry):

        if len(entry) == 3:
            return [self.replay(f, entry)]
        m, children = entry
        opts = [0, 1] if m == 42 else [0, 1, 2] if m == 60 else [0, 1, 2, 5]
        assert m not in f and m in self.X.labels and not m % 3
        assert sorted(map(int, children)) == opts
        if m == 42:
            assert {k: v for k, v in f.items() if not k % 3} == {30: 0}
        return [v for j in opts for v in self.tree({**f, m: j}, children[str(j)])]


if __name__ == "__main__":
    import gzip

    test = Verify()
    with gzip.open(here / "cert.json.gz", "rt") as fp:
        trees = json.load(fp)
    assert len(trees) == 2
    for z, tree in zip((0, 3), trees):
        test.nrows = test.vary = 0
        f = {10: 0, 22: 3, 28: 0, 30: 0, 40: 0, 88: z}
        values = test.tree(f, tree)
        print(
            "88 parity",
            z // 3,
            "leaves",
            len(values),
            "rows",
            test.nrows,
            "adaptive",
            test.vary,
            "margin floor at 10^15",
            int(min(values) * 10**15),
            flush=True,
        )
    print("PASS")
