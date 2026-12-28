"""Reconstruct the remaining words and test the necessary placements."""

from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
earlier = run_path(str(here.parent / "trim88" / "frontier.py"))["words"]
assert "0130103" in earlier
words = earlier - {"0130103"}
assert len(words) == 20
assert {w for w in words if w.startswith("00")} == {"0000100", "0001100"}
assert {w for w in words if w.startswith("013")} == {"0130100", "0131100"}
for w in words:
    assert w[2] == "0" or w[6] == "0"
    if w[2] == "3" or w[1] == "0":
        assert w[4] == "1" and w[6] == "0"
    if w[6] == "3":
        assert w.startswith("010")
    if w[4] != "1":
        assert w.startswith("010")
    for i in [2, 4, 6]:
        deleted = w[:i] + "3" + w[i + 1 :]
        if i == 2 and (w[6] == "3" or w[4] != "1" or w[1] == "0"):
            assert deleted not in words
        if i in (4, 6) and (w[1] == "0" or w[2] == "3"):
            assert deleted not in words
print("remaining", len(words))
for code in ("00", "010", "013"):
    block = [w for w in sorted(words) if w.startswith(code)]
    print(code, len(block), *block)
print("PASS")
