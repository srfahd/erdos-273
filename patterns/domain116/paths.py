"""Enumerate the complete allocations before any symmetry reduction."""

from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
total = 0
for side in range(4):
    prefix = f"t{side}_"
    tree = {
        f.name.removeprefix(prefix).removesuffix(".json.gz")
        for f in here.glob(prefix + "*.json.gz")
    }
    used = set()
    n = 0
    for a, b, c, d, h in product(range(3), range(3), range(3), (0, 1, 2, 5), (0, 1)):
        path = f"{a}{b}{c}{d}"
        if path.replace("0", "").startswith("2"):
            path = path.translate(str.maketrans("12", "21"))
        hits = [k for k in tree if (path + str(h)).startswith(k)]
        assert len(hits) == 1, (side, path, hits)
        used.update(hits)
        n += 1
    assert used == tree
    total += n
    print("Halves", side // 2, side % 2, "leaves", len(tree), "allocations", n)
assert total == 864
print("PASS")
