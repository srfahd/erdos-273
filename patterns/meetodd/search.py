"""Optional solver for the private point conditions."""

import json, gzip, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from cut339.search import Search as Parent, out, np
from even339.search import Search as Whole


class Search(Parent):
    def __init__(self, m, limit, mode, region):
        super().__init__((11, mode), limit, m)
        self.z = region

    def cost(self, params, args):
        z = params[0]
        m = self.label
        if z != self.z:
            return Whole.cost(self, params, args)
        if m == 28 and params[-1]:
            return np.ones(len(args)) * 100
        args = np.append(args[args != self.ids[m]], np.int32(self.ids[m]))
        ans = Whole.cost(self, params, args).copy()
        ans[self.ids[m]] = 0
        return ans


def solve(n, parity, mode, z):
    m = 28 if n == 42 else 40
    a = Search(m, parity, mode, z)
    a.fix({n: z})
    a.init()
    a.branch_depth = 3
    res = a.branch({n: z}, 40)
    if n == 60 and a.opened:
        assert res[0] == 30
        res[1][z] = solve(30, parity, mode, z)
    assert '"open"' not in json.dumps(res)
    return res


if __name__ == "__main__":
    result = {}
    for n in (30, 42, 60):
        for parity in (0, 3):
            for b, r in ((35, 0), (0, 0), (0, 1)):
                key = f"{n}_{parity}_{b}_{r}"
                if len(sys.argv) > 2 and key not in sys.argv[2:]:
                    continue
                result[key] = solve(n, parity, b, r)
    with gzip.open(out, "wt") as f:
        json.dump(result, f, separators=(",", ":"), sort_keys=True)
