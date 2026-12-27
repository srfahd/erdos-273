"""Audit using independent dummy labels distinct from all three original moduli."""

import gzip, json, itertools, sys
from pathlib import Path

src = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(src))
from choice389.check import Replay, Check, Pair, rows, rem, prices, core, update, free
from odd389.check import domain


class Alternate(Replay):
    def __init__(self, a, b, remap):
        U = free(a, b) if b is not None else domain()
        g = rows.enumerate_labels()
        del g[0][0][36]
        if b is not None:
            del g[0][0][72]
        for old, dummy in remap.items():
            for group, _ in g:
                group.pop(old, None)
            assert dummy % 3 and dummy > 10**6
            g[2][0][dummy] = (3, 0, 1, 1, 0)
        self.X = Check(U, g)
        self.pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pair[5].labels)
        for obj in self.pair.values():
            assert all(obj.labels[d] == obj.labels[280] for d in remap.values())
            assert set(obj.labels) == (set(self.l) - set(remap))
        assert len(self.l) == 517
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


core.K, core.E = prices.table(update, core)
for mode, slots in [("both", [28, 40]), ("m28", [28]), ("m40", [40])]:
    trees = json.load(gzip.open(src / "gaps389" / (mode + ".json.gz")))
    remap = {m: d for m, d in zip(slots, [2800000, 28000000])}
    for a, b in [
        (6, 10),
        (6, 66),
        (10, 34),
        (10, 6),
        (10, 3),
        (6, 3),
        (6, 22),
        (6, 30),
        (3, None),
    ]:
        key = f'{a}-{b if b else "x"}'
        r = Alternate(a, b, remap)
        tree = trees.pop(key)
        used = set()
        for u in itertools.product("0135", "0135", "03", "0135", "0135", "03", "03"):
            v = "".join(u)
            if b and not b % 2 and v[0] == "1":
                v = "".join(
                    str(1 - int(z)) if n % 3 == 0 and z in "01" else z
                    for z, n in zip(v, (30, 42, 22, 66, 60, 70, 88))
                )
            (p,) = [t for t in tree if v.startswith(t)]
            used.add(p)
        assert used == set(tree)
        for p in sorted(tree):
            fixed = {10: 0, **dict(zip((30, 42, 22, 66, 60, 70, 88), map(int, p)))}
            for m in [28, 40]:
                fixed[remap.get(m, m)] = 0 if m in remap else 3
            cert = tree[p]
            for k, v in cert:
                if k[0] == "p":
                    order = k[-1]
                    assert sorted(order) == sorted(
                        (set(r.l) - set(remap.values())) | set(remap)
                    )
                    k[-1] = [remap.get(m, m) for m in order]
            result = r.test(cert, fixed)
            print(mode, key, p or "*", *result, flush=True)
    assert not trees
