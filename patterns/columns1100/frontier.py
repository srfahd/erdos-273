"""Reconcile both replays, count the remaining words and audit the 10/30 exchange."""

from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
import io
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent


def read(folder, name):
    text = (folder / name).read_text().splitlines()
    assert text[-1] == "PASS"
    return [s.split() for s in text[1:-2]]


def compare(folder):
    first = read(folder, "replay.txt")
    second = read(folder, "confirm.txt")
    counts = {}
    extra = {}
    if folder.name == "trim88":
        for tag, w, a, b, n, h, v in first:
            assert counts.setdefault(tag, (int(n), int(h))) == (int(n), int(h))
            extra[tag] = min(extra.get(tag, int(v)), int(v))
        checks = len(first)
        independent = {w + "-" + k: int(v) for w, k, v in second}
    else:
        counts = {k: (int(n), int(h)) for k, _, _, n, h, v in first}
        extra = {k: int(v) for k, *_, v in first}
        checks = sum(int(row[2]) for row in first)
        independent = {k: int(v) for w, k, v in second}
    assert len(second) == len(independent)
    assert counts.keys() == independent.keys() == {p.stem for p in folder.rglob("*.gz")}
    assert all(0 < extra[k] <= v <= extra[k] + 1 for k, v in independent.items())
    print(
        folder.name,
        len(counts),
        checks,
        sum(n for n, h in counts.values()),
        sum(h for n, h in counts.values()),
        min(extra.values()),
    )


def swap():
    # Every old residue of 10 or 30, and each potentially missing region.
    checked = 0
    for A, B, H in product(range(1, 10, 2), range(1, 30, 2), (3, 5)):
        if B % 6 not in (3, 5):
            continue
        new30 = next(r for r in range(30) if r % 10 == A and r % 6 == 8 - H)
        for x in range(30):
            if x == B or (x % 10 == A and x % 6 != H):
                assert x % 10 == B % 10 or x == new30 or x % 6 == 1
        checked += 1
    print("exchanges", checked)


print("folder files comparisons tests shapes minimum")
for name in ("trim88", "rows103", "columns1100"):
    compare(here.parent / name)
swap()
with redirect_stdout(io.StringIO()):
    previous = run_path(str(here.parent / "rows103" / "frontier.py"))["words"]
assert "0131100" in previous
words = previous - {"0131100"}
assert len(words) == 19 and {w for w in words if w.startswith("013")} == {"0130100"}
for w in words:
    if w[2] == "3":
        assert w[1] == "1" and w[3] == "0" and w[4] == "1" and w[6] == "0"
    if w[3] == w[1] or w[3] != "0" or w[1] == "0":
        assert w[2] == "0" and w[:2] + "3" + w[3:] not in words
print("remaining", len(words))
for code in ("00", "010", "013"):
    block = [w for w in sorted(words) if w.startswith(code)]
    print(code, len(block), *block)
print("PASS")
