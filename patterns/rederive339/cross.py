"""Cross-check all leaves with the earlier half test verifier."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from halves339.check import visit, check_domains

tasks = json.load(gzip.open(here / "replacement.json.gz"))
replacements = {
    frozenset((int(n), z) for n, z in path.items()): entry for path, entry in tasks
}
assert len(replacements) == len(tasks) == 7


def apply(path, node):
    if type(node[0]) == int:
        m, children = node
        return [
            m,
            {z: apply({**path, m: int(z)}, entry) for z, entry in children.items()},
        ]
    key = frozenset(path.items())
    if key in replacements:
        out = replacements.pop(key)
        assert all(k[0] != "W" for k, v in out)
        return out
    return [[k, v] for k, v in node if k[0] != "W"]


check_domains()
trees = json.load(gzip.open(here.parent / "halves339" / "cert.json.gz"))
assert len(trees) == 2
allstats = []
for side in range(2):
    branch = apply({40: side}, trees[side])
    stats = list(visit(branch, {}, {28: 0, 60: 0, 40: side}))
    print(
        "half",
        side,
        len(stats),
        sum(b for a, b, c in stats),
        int(min(a for a, b, c in stats) * 10**15),
        flush=True,
    )
    allstats += stats
assert not replacements and all(c == 0 for a, b, c in allstats)
print(
    "PASS",
    len(allstats),
    sum(b for a, b, c in allstats),
    int(min(a for a, b, c in allstats) * 10**15),
)
