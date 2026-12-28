"""Reconcile the exact replays and recompute the frontier of the twelve pairs."""

from collections import Counter
import gzip, json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]


def compare(name, tuples):
    path = root / name
    first, second = [
        (path / (n + ".txt")).read_text().splitlines() for n in ("replay", "confirm")
    ]
    assert first[-1] == second[-1] == "PASS"
    left, right = {}, {}
    counts = Counter()
    checks = raw = 0
    for line in first[:-2] if name == "quarters0100" else first[1:-2]:
        if name == "quarters0100":
            key, _, tests, _, terms, _, value = line.split()
            checks += 1
        else:
            key, size, cases, tests, H, value = line.split()
            raw += int(size)
            checks += int(cases)
        assert key not in left
        left[key] = int(value)
        coeffs = json.load(gzip.open(path / (key + ".gz")))
        C = Counter(k[0] for k, v in coeffs)
        assert C["p"] == int(tests)
        if name == "quarters0100":
            assert len(coeffs) == int(terms)
        else:
            assert C["H"] == int(H) and set(C) == {"p", "H"}
        counts.update(C)
    for line in second[1:-2]:
        *word, key, value = line.split()
        if name == "agree":
            key = word[0][3] + "-" + key
        if name in ("even66", "even66b", "odd88"):
            key = word[0][4] + "-" + key
        assert key not in right
        right[key] = int(value)
    assert raw == tuples
    assert left.keys() == right.keys() == {p.stem for p in path.glob("*.gz")}
    assert all(0 < u <= right[k] <= u + 1 for k, u in left.items())
    print(
        name,
        len(left),
        checks,
        *(counts[t] for t in ("p", "H", "D", "eq")),
        min(left.values()),
        min(right.values())
    )
    return Counter(files=len(left), checks=checks, **counts)


def run():
    old = (root / "columns1100/frontier.txt").read_text().splitlines()
    initial = {
        w
        for line in old
        if line.startswith(("00 ", "010 ", "013 "))
        for w in line.split()[2:]
    }
    assert len(initial) == 19
    print("folder files checks tests H D eq minimum1 minimum2")
    total = Counter()
    for name, n in zip(
        ("loss0100", "quarters0100", "even66", "even66b", "agree", "odd88"),
        (2044, 0, 4096, 6144, 16384, 4096),
    ):
        total.update(compare(name, n))
    print("total", *(total[t] for t in ("files", "checks", "p", "H", "D", "eq")))
    gone = set(["0130100", "0000100", "0001100"])
    for name in ("even66", "even66b", "odd88"):
        rows = (root / name / "confirm.txt").read_text().splitlines()[1:-2]
        for w, cut, v in map(str.split, rows):
            gone.update([w.replace("J", z) for z in "35"])
    assert len(gone) == 10 and gone <= initial
    remaining = initial - gone
    print("excluded", len(gone), *sorted(gone))
    print("remaining", len(remaining), *sorted(remaining))
    assert all(w.startswith("010") for w in remaining)
    assert all(w[4] in "01" for w in remaining if w[3] == "1" or w[-1] == "3")
    assert all(w[4] == "1" for w in remaining if w[3] == "1" and w[-1] == "3")
    print("PASS")


if __name__ == "__main__":
    run()
