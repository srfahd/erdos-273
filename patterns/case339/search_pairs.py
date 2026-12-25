from itertools import product
from hunt import *


class PairHunt(Hunt):
    def highsep(self):
        return 0

    def __init__(self, U, g):
        Walk.__init__(self, U, g, False, 1000.0, {10: 0})
        self.Za = [z for z in self.Z if self.X.ms[z]]
        for m in self.labels:
            for z, k in self.lv[m].items():
                if len(self.lv[m]) > 2 and not self.X.ms[z]:
                    self.opt.changeColBounds(k, 0.0, 0.0)
        self.opt.setOptionValue("simplex_dual_edge_weight_strategy", 2)
        self.opt.setOptionValue("primal_feasibility_tolerance", 1e-7)
        self.opt.setOptionValue("dual_feasibility_tolerance", 1e-7)
        self.params = {
            z: [
                (z, *v)
                for v in sorted(
                    set(tuple(p[1:]) for a in self.Z for p in self.allparams[a][:3])
                )
            ]
            for z in self.Za
        }


def pairs():
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
    g = rows.enumerate_labels()
    for m in (36, 72):
        del g[0][0][m]
    free = set(x for x in range(144) if all(x % m != r for m, r in head.items()))
    profiles = {}
    for a, b in product(range(36), range(72)):
        X = free.intersection(range(a, 144, 36))
        Y = free.intersection(range(b, 144, 72))
        if not (X - Y and Y - X):
            continue
        U = sorted(free - set(range(a, 144, 36)) - set(range(b, 144, 72)))
        ff = list(zip(rows.profiles(U, 4, 2), *(rows.third(U, m) for m in g[0][0])))
        kk = tuple(tuple(sorted(t)) for t in (ff[:3], ff[3:]))
        profiles.setdefault(kk, (U, []))[1].append((a, b))
    print("profiles", len(profiles), flush=True)
    for j, (k, (U, pairs)) in enumerate(profiles.items()):
        if j % int(sys.argv[2]) != int(sys.argv[1]):
            continue
        print(j, pairs[0], len(pairs), [sum(ff[0]) for ff in k[0] + k[1]], flush=True)
        h = PairHunt(U, g)
        h.fix({22: 0, 28: 0, 40: 0})
        for m in (30, 42, 60):
            h.opt.changeColBounds(h.lv[m][5], 0.0, 0.0)
        h.prep()
        val = h.more(16)
        print(
            "SCORE",
            j,
            pairs[0],
            len(pairs),
            round(val, 6),
            len(h.keys),
            time.time() - start,
            flush=True,
        )
        if val > 0:
            h.dump("noW" + str(j))
        del h


if __name__ == "__main__":
    pairs()
