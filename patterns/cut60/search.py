"""Optional proposal generator for the 60 restriction in signature (0,11)."""

import gzip, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from cut339.search import Search as Parent, out


class Search(Parent):
    branch_depth = 4

    def shallow_weight(self, z):
        return 2 if z == 0 else 1


def build(z):
    a = Search((0, 11), z, 60)
    a.init()
    root = a.branch({}, 44)

    def refine(node, path):
        if node == "open":
            b = Search((0, 11), z, 60)
            b.init()
            b.fix(path)
            test = b.branch(path, 36)
            assert test != "open"
            return test
        if len(node) == 3:
            return node
        m, ch = node
        return [m, {j: refine(c, {**path, m: j}) for j, c in ch.items()}]

    return refine(root, {})


if __name__ == "__main__":
    data = {z: build(z) for z in (0, 3)}
    with gzip.open(out, "wt") as f:
        json.dump(data, f, separators=(",", ":"))
