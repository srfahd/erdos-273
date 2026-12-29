"""Cross-check the location counts, source inventory and signed diagnostics."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root))
from odd150Z.routes import vector as parity_vector
from loc150Z.routes import vector as location_vector


def source(folder, name):
    tag, cut = name.split("-", 1)
    if folder == "odd150Z":
        assert tag == "Z"
        return parity_vector(cut)
    if folder == "loc150Z":
        return location_vector(cut, tag)
    return root / folder / (name + ".gz")


def inventory():
    files, used = set(), set()
    total = Counter()
    print("stage files applications tests min_integer min_rational")
    for folder in (
        "odd100Z",
        "odd150Z",
        "loc150Z",
        "odd250Z",
        "placeFZ",
        "odd198Z",
        "col88",
        "quarter0000",
        "second88",
        "expand88",
        "meet750",
    ):
        base = root / folder
        local = set(base.glob("*.gz"))
        files.update(local)
        scores = {}
        replay, confirm = [
            (base / (n + ".txt")).read_text().splitlines()
            for n in ("replay", "confirm")
        ]
        assert replay[-1] == confirm[-1] == "PASS"
        for row in confirm[1:-2]:
            if folder == "quarter0000":
                cut, digit, value = row.split()
                name = cut + "-2220J-" + digit
            else:
                word, name, value = row.split()
                assert word == "0100000"
            assert name not in scores and int(value) > 0
            scores[name] = int(value)
        assert confirm[-2] == f"minimum {min(scores.values())}"
        tests = 0
        left = {}
        for row in replay[int(folder != "quarter0000") : -2]:
            name, *cols = row.split()
            n = int(
                cols[1] if folder in ("quarter0000", "expand88", "meet750") else cols[2]
            )
            path = source(folder, name)
            data = json.load(gzip.open(path))
            assert n == sum(k[0] == "p" for k, v in data)
            used.add(path)
            assert name not in left
            left[name] = int(cols[-1])
            tests += n
        assert left.keys() == scores.keys()
        assert all(0 < left[k] <= scores[k] <= left[k] + 4 for k in scores)
        print(
            folder,
            len(local),
            len(scores),
            tests,
            min(left.values()),
            min(scores.values()),
        )
        total.update(files=len(local), comparisons=len(scores), tests=tests)
    assert files == used and len(files) == total["files"]
    print("total", total["files"], total["comparisons"], total["tests"])


def counts():
    # Coordinates 198, 210, 270, 330, 126 in the order of placeFZ.
    choices = (0, 1, 3, 5)
    after_four = set()
    for t, u, v, w, x in product(choices, repeat=5):
        if u == x == 1 and v in (0, 1) and w in (0, 1):
            after_four.add((t, u, v, w, x))
    after_five = {t for t in after_four if t[0] in (0, 1)}
    assert after_five == {(i, 1, j, k, 1) for i, j, k in product((0, 1), repeat=3)}
    print(
        "nominal initial after_four after_five",
        2048 * 4**5,
        2048 * len(after_four),
        2048 * len(after_five),
    )
    floors = {}
    for row in (here / "signed.txt").read_text().splitlines()[1:]:
        cut, digit, *values = row.split()
        assert len(values) == 4
        for (v, w), value in zip(product((0, 1), repeat=2), values):
            addr = cut, (int(digit), 1, v, w, 1)
            assert addr not in floors
            floors[addr] = int(value)
    assert set(floors) == set(product(("333D", "333T", "555D", "555T"), after_five))
    other = {}
    for row in (here / "confirm.txt").read_text().splitlines()[1:-1]:
        cut, digit, a, b, q = row.split()
        addr = cut, (int(digit), 1, int(a), int(b), 1)
        assert addr not in other
        other[addr] = int(q)
    assert other.keys() == floors.keys()
    assert all(
        floors[key] <= q < 0 and q - floors[key] <= 4 for key, q in other.items()
    )
    assert max(floors.values()) < 0
    print("signed trials", len(floors), "maximum floor", max(floors.values()))


if __name__ == "__main__":
    inventory()
    counts()
    print("PASS")
