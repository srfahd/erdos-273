"""Reoptimize by using ordinary tests with the original high bounds only."""

import gzip, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from halves339.search import Full, out


def old(path):
    with gzip.open(here.parent / "halves339" / "cert.json.gz", "rt") as f:
        node = json.load(f)[path[40]]
    while type(node[0]) == int:
        m, children = node
        node = children[str(path[m])]
    return node


tasks = [
    {40: 0, 30: 0, 42: 1, 60: 0, 66: 2},
    {40: 0, 30: 0, 42: 1, 60: 2, 66: 2},
    {40: 0, 30: 0, 42: 2, 60: 0, 66: 1},
    {40: 1, 30: 0, 42: 1, 60: 0, 66: 2},
    {40: 1, 30: 0, 42: 1, 60: 1},
    {40: 1, 30: 0, 42: 1, 60: 2},
    {40: 1, 30: 0, 42: 2, 60: 1},
]


class Search(Full):
    def high(self, *x):
        pass

    def highsep(self):
        pass

    def initial(self, path):
        self.setup(path[40], {k: z for k, z in path.items() if k != 40})
        for (tag, *args), v in old(path):
            if tag == "p":
                self.add(*args, False)
        self.opt.setOptionValue("dual_feasibility_tolerance", 2e-8)
        self.opt.setOptionValue("primal_feasibility_tolerance", 2e-8)

    def solve(self, path):
        self.initial(path)
        if self.refine(path, 12) <= 5.0e-5:
            raise RuntimeError(f"No certificate for {path}")
        leaf = self.dump()
        assert all(k[0] in ("p", "H", "d0", "d1") for k, v in leaf)
        return [path, leaf]


if __name__ == "__main__":
    data = [Search().solve(path) for path in tasks]
    with gzip.open(out, "wt") as f:
        json.dump(data, f, default=int, separators=(",", ":"))
