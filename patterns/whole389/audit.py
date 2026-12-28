"""Count whole-region exclusions after the preceding comparisons."""

import gzip
import json
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
routes = here.parent / "routes389"
codes = ("035", "0135", "03", "0135", "0135", "03", "03")
words = {"".join(row) for row in product(*codes)}
assert len(words) == 1536
for file in ("paths.gz", "extra.gz"):
    for prefix in json.load(gzip.open(routes / file)):
        removed = {w for w in words if w.startswith(prefix)}
        assert removed
        words -= removed
assert len(words) == 65
halves = json.load(gzip.open(routes / "split.gz"))
words = {
    w
    for w in words
    if not all(w + "-" + a + b in halves for a, b in product("01", repeat=2))
}
assert len(words) == 63
# The previous quarter proof eliminates exactly the remaining small-parity 70.
assert {w for w in words if w[5] == "3"} == {"0100130"}
assert {p.stem[1:] for p in (here.parent / "quarter70").glob("*.gz")} == {
    "000",
    "001",
    "010",
    "011",
    "100",
    "10s",
    "10e",
    "110",
    "11s",
    "11e",
}
words.remove("0100130")
assert len(words) == 62 and sum(w.startswith("00") for w in words) == 30
leaves = set(json.load(gzip.open(here / "whole.gz")))
assert len(leaves) == 21 and leaves <= words
assert {w for w in words if w.startswith("003")} <= leaves
print("previous", len(words), "new exclusions", len(leaves))
words -= leaves
assert len(words) == 41
equal = sorted(w for w in words if w.startswith("00"))
assert len(equal) == 9
print("remaining", len(words), "with equal regions at 30 and 42", len(equal))
for w in equal:
    assert w[2] == w[5] == "0"
    if w[3] == "0":
        assert w[4] in "01"
        if w[4] == "0":
            assert w[6] == "0"
    if w[4] in "35":
        assert w[3] == "1" and w[6] == "0"
    if w[6] == "3":
        assert w[4] in "01" and (w[3] == "1" or w[4] == "1")
    print(w)
print("All remaining words")
for w in sorted(words):
    print(w)
print("PASS")
