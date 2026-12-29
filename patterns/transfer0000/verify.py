"""Reprice the charged addresses of 66 and 88 without changing old vectors."""

from collections import Counter
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from joint0003.confirm import domain, request, S

if "--fast" in sys.argv:
    from loss0100.fast import task
else:
    from loss0100.occupancy import task


def change(folder, name, old):
    tag, g = name.split("-")
    D = domain(g)
    mode = "F" if len(tag) > 1 else tag
    addr = Counter()
    total = 0
    cert = json.load(gzip.open(root / folder / (name + ".gz")))
    for k, v in cert:
        if k[0] != "p":
            continue
        prices = task(request(k, D, mode))
        assert type(v) == int and v > 0
        total += v
        for m in (66, 88):
            addr[m, k[1]] += v * prices[m]
    assert total > 0
    if folder == "force66":
        places = (int(tag[0]),) if len(tag) > 1 else (3, 5)
        old66 = max(addr[66, z] for z in places)
        old88 = addr[88, 0] + addr[88, 1]
    else:
        old66 = addr[66, int(folder != "joint0003")]
        old88 = addr[88, 3] + addr[88, 5]
    delta = old66 + old88 - addr[66, 0] - addr[88, 0] - addr[88, 1]
    # The original scaled margin lies in [old,old+1).
    n = delta * 10**15
    d = total * S
    lower = old + n // d
    upper = old - ((-n) // d)
    assert lower <= upper <= lower + 1
    return lower, upper


def run():
    assert set(sys.argv[1:]) <= {"--fast"}
    all_bounds = []
    for folder, label, n in (
        ("joint0003", "0100003", 56),
        ("force66", "0100J00", 226),
        ("force126", "0100103", 58),
        ("force100", "0100103", 35),
    ):
        lines = (root / folder / "confirm.txt").read_text().splitlines()
        assert lines[0].startswith("orders ") and lines[-1] == "PASS"
        assert len(lines) == n + 3
        paths = set()
        bounds = []
        for row in lines[1:-2]:
            word, name, old = row.split()
            assert word == label and int(old) > 0
            paths.add(name)
            lo, hi = change(folder, name, int(old))
            print(folder, name, lo, hi, flush=True)
            bounds.append(hi)
        assert (
            paths == {p.stem for p in (root / folder).glob("*.gz")} and len(paths) == n
        )
        all_bounds += bounds
        print(
            "stage",
            folder,
            n,
            "max upper",
            max(bounds),
            "negative",
            sum(h < 0 for h in bounds),
            flush=True,
        )
    print(
        "total",
        len(all_bounds),
        "max upper",
        max(all_bounds),
        "negative",
        sum(h < 0 for h in all_bounds),
    )
    assert len(all_bounds) == 375 and max(all_bounds) < 0
    print("PASS")


if __name__ == "__main__":
    run()
