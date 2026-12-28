"""Audit the two replays. Run python3 -B audit.py NOTE25 UPDATE [--fast]."""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

whole = Path(__file__).resolve().parent
quarters = whole.parent / "quarter66"
sys.path[:0] = [str(whole.parent), str(quarters)]
from quarter66.check import harmonics
from quarter66.confirm import factors, request as quarter_request
from joint0003.confirm import domain, request as whole_request

live = "0135"


def geometry(x, y, z, a, b, c):
    """Return the cut and the destinations still fixed in its price comparison."""
    # The arguments are the destinations of 108, 162, 486, 96, 192, 256.
    if y in "01":
        return (y + z, ()) if z in "01" else (y + "S", (z,))
    if x in "01":
        return "LSX", (x, y)
    if x != y:
        return x + y + "X", ()
    prefix = x + y + z
    if z == "0":
        return prefix, ()
    other = "5" if x == "3" else "3"
    if a != other:
        return prefix + "B", (a,)
    if b != other:
        return prefix + "O", (b,)
    return (prefix + "D", (c,)) if c == "0" else (prefix + "T", ())


def whole_cases():
    files = {f.stem for f in whole.glob("*.gz")}
    counts, checks = Counter(), defaultdict(set)
    deferred = []
    for case in product(live, live, live, live, live, "03"):
        cut, fixed = geometry(*case)
        for w, r, n, p, d in product("35", live, live, "03", "03"):
            # 66 and 198, then the successive decisions for 150, 100, 250.
            if n != "0":
                tags = ["N"]
            elif p != "0":
                tags = ["A"]
            elif d != "0":
                tags = ["C"]
            elif cut in ("333D", "333T", "555D", "555T"):
                deferred.append((cut, w, r))
                continue
            else:
                tags = ["F", w + "F", w + ("y" if r == "1" else "x")]
            matches = [t for t in tags if f"{t}-{cut}" in files]
            assert len(matches) == 1, (cut, tags)
            tag = matches[0]
            key = f"{tag}-{cut}"
            counts[key] += 1
            # 198 is fixed only in files distinguishing x from y. Other
            # omitted decisions are free in that branch or fixed by its name.
            checks[key].add((fixed, w, n, r if tag[-1] in "xy" else None))
    assert len(set(deferred)) == len(deferred) == 32
    assert sum(counts.values()) + len(deferred) == 2048 * 16 * 2 * 4
    assert set(counts) == files
    print("whole tuples", sum(counts.values()), "deferred", len(deferred))
    return counts, {k: len(v) for k, v in checks.items()}, deferred


def quarter_cases(deferred):
    files = {f.stem for f in quarters.glob("*.gz")}
    counts, orientations = Counter(), set()
    for cut, w, r in deferred:
        # Physical halves at 28, 60 and 100 and physical quarter at 40.
        for a, b, h, p in product(range(2), range(4), range(2), range(2)):
            digits = f"{b % 2 ^ a}{h ^ a}{p ^ a}"
            matches = [
                name
                for name in files
                if name.startswith(cut + "-")
                and name[8] == w
                and name[9] in ("J", "I" if r == "1" else "N")
                and all(x in (y, "2") for x, y in zip(name[5:8], digits))
            ]
            assert len(matches) == 1, (cut, w, r, digits)
            name = matches[0]
            counts[name] += 1
            orientations.add((name[5:8], a, b, h, p))
    assert set(counts) == files and sum(counts.values()) == 32 * len(deferred)
    print("quarter tuples with orientations", sum(counts.values()))
    return orientations


@cache
def strips(z, level, u, key, d):
    """Clear denominators and list the discounts from inner to outer."""
    values = factors(z, level, u, key, d)
    assert harmonics(z, level, u, d, key) == values
    scaled = [2 * (1000 - d) * x for x in values]
    assert all(x.denominator == 1 and 0 <= x <= 2 * (800 - d) for x in scaled)
    outer, mid, inner = map(int, scaled)
    return (inner, mid, outer, outer)[: 2 ** (3 - level)]


def discounts(orientations):
    total = 0
    for key, a, b, h, p in sorted(orientations):
        # Exchange halves to put 28 in half 0. Flip the third digit only
        # inside the half of 40 if necessary to put it in quarter 0 or 1.
        def address(q):
            return (q ^ a) ^ (b & 2 if q % 2 == b % 2 else 0)

        assert sorted(map(address, range(4))) == list(range(4))
        assert address(b) < 2
        for z, level in product(range(2), (1, 2, 3)):
            lengths = []
            for q in range(4):
                n = 1000 // 5 + 1000 // 125  # 10 and 250
                if z == 0:
                    n += 1000 // 5 + 1000 // 25  # 30 and 150
                    if q % 2 == h:
                        n += 1000 // 5  # 60
                if q == b:
                    n += 1000 // 5  # 40
                if q % 2 == p:
                    n += 1000 // 25  # 100
                lengths.append(min(800, n))
            step = 2 ** (level - 1)
            for u in range(step):
                row = sorted(lengths[q] for q in range(4) if address(q) % step == u)
                for d in range(801):
                    physical = [2 * max(0, n - d) for n in row]
                    target = strips(z, level, u, key, d)
                    assert len(physical) == len(target)
                    # These prefixes end at binary rank boundaries. The
                    # outer two quarters in a whole test share rank one.
                    for size in (1, 2, 4):
                        if size <= len(row):
                            assert sum(physical[:size]) >= sum(target[:size])
                    # The first and last prefix checks also give the minimum
                    # and the mean for the pure and tail comparisons.
                    total += 1
    print("distinct discounts", strips.cache_info().currsize, "physical tests", total)


def reconcile(path, tuples=None, checks=None):
    """Check each file against both logs, including distinct pricing requests."""
    full = path == whole
    first = (path / "replay.txt").read_text().splitlines()
    second = (path / "confirm.txt").read_text().splitlines()
    assert first[-1] == second[-1] == "PASS"
    left, right, jobs, totals = {}, {}, set(), Counter()
    if full:
        assert first.pop(0) == "leaf tuples checks tests H floor"
    for line in first[:-2]:
        key = line.split()[0]
        assert key not in left
        with gzip.open(path / (key + ".gz")) as stream:
            cert = json.load(stream)
        counts = Counter(k[0] for k, v in cert)
        assert counts["p"] > 0
        if full:
            assert set(counts) <= {"p", "H"}
            prefix = [key, tuples[key], checks[key], counts["p"], counts["H"]]
            totals["checks"] += checks[key]
            tag, cut = key.split("-")
            mode = tag if len(tag) == 1 else "F"
            grid = domain(cut)
            jobs.update(whole_request(k, grid, mode) for k, v in cert if k[0] == "p")
        else:
            assert set(counts) <= {"p", "H", "D", "eq"}
            prefix = [key, "tests", counts["p"], "terms", len(cert), "margin"]
            totals["checks"] += 1
            cut, code = key.split("-")
            jobs.update(quarter_request(cut, k, code) for k, v in cert if k[0] == "p")
        assert line.split()[:-1] == list(map(str, prefix)), key
        left[key] = int(line.split()[-1])
        totals.update(counts)
    label = "orders" if full else "jobs"
    assert second[0] == f"{label} {len(jobs)}"
    for line in second[1:-2]:
        *word, key, floor = line.split()
        assert word == (["0100J00"] if full else []) and key not in right
        right[key] = int(floor)
    assert left.keys() == right.keys() == {f.stem for f in path.glob("*.gz")}
    # Observed rounding differences in these certificates, in units of 10^-15.
    assert all(0 < x <= right[k] <= x + (2 if full else 3) for k, x in left.items())
    summary = f"tests {totals['p']} checks {totals['checks']} " if full else ""
    assert first[-2] == summary + f"minimum {min(left.values())}"
    assert second[-2] == f"minimum {min(right.values())}"
    print(
        path.name,
        len(left),
        *(totals[t] for t in ("checks", "p", "H", "D", "eq")),
        len(jobs),
        min(left.values()),
        min(right.values()),
    )


def run():
    counts, checks, deferred = whole_cases()
    orientations = quarter_cases(deferred)
    discounts(orientations)
    print("folder files checks tests H D eq jobs minimum1 minimum2")
    reconcile(whole, counts, checks)
    reconcile(quarters)
    old = (whole.parent / "joint0003/audit.txt").read_text().splitlines()
    assert old[-1] == "PASS"
    (line,) = [row for row in old if row.startswith("remaining ")]
    _, n, *words = line.split()
    gone = {"0100300", "0100500"}
    assert int(n) == len(set(words)) == len(words) == 8 and gone <= set(words)
    remaining = set(words) - gone
    assert all(w[4] in "01" for w in remaining)
    assert all(w[4] == "1" for w in remaining if w[-1] == "3")
    print("excluded", len(gone), *sorted(gone))
    print("remaining", len(remaining), *sorted(remaining))
    print("PASS")


if __name__ == "__main__":
    run()
