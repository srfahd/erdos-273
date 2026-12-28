"""Check the word reduction and extract the unresolved placements."""

from contextlib import redirect_stdout
import io
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
with redirect_stdout(io.StringIO()):
    previous = run_path(str(here.parent / "whole389" / "audit.py"))["words"]
assert len(previous) == 37
removed = set()
for folder, cuts in [
    (here, {"r0", "r1", "c35"}),
    (here / "other", {"r0", "r1", "c35"}),
    (here / "split", {"0", "1", "S0", "S1", "SS"}),
]:
    groups = {}
    for path in folder.glob("*.gz"):
        group, suffix = path.stem.split("-")
        groups.setdefault(group, set()).add(suffix)
    for group, keys in groups.items():
        assert keys == cuts
        assert "." not in group or (group[3] == "." and group.count(".") == 1)
        leaves = {group.replace(".", h) for h in "01"}
        assert leaves <= previous and leaves.isdisjoint(removed)
        removed.update(leaves)
words = previous - removed
assert len(removed) == 16 and len(words) == 21
assert {w for w in words if w.startswith("00")} == {"0000100", "0001100"}
assert {w for w in words if w.startswith("013")} == {"0130100", "0130103", "0131100"}
assert {w for w in words if w.startswith("010")} == {
    "010" + h + b + "0" + c for h, b, c in product("01", "0135", "03")
}
if __name__ == "__main__":
    print("previous", len(previous), "removed", len(removed), "remaining", len(words))
    print("removed", *sorted(removed))
    for w in sorted(words):
        print(w)
    print("PASS")
