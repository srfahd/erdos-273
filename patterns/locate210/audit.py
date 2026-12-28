"""Independently enumerate physical placements and audit both price calculations."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions


def counts():
    sizes = Counter()
    for choice in product(*(regions,) * 5, (0, 3)):
        cut = key(*choice)
        if cut is None:
            cut = str(choice[0]) * 3 + ("T" if choice[-1] else "D")
        sizes[cut] += 1
    assert len(sizes) == 35 and sum(sizes.values()) == 2048
    return sizes


def partition():
    files = Counter()
    deferred = Counter()
    for cut, n in counts().items():
        cases = {p.stem[0] for p in here.glob(f"?-{cut}.gz")}
        assert cases in [set(s) for s in ("TNV", "TMBUV", "TMBPV")]
        for x, y, z in product(regions, regions, (0, 3)):
            possible = {
                "T": y >= 3,
                "N": x != 0,
                "M": x >= 3,
                "B": (x, z) == (1, 3),
                "P": (x, z) == (1, 0),
                "U": (x, y, z) == (1, 0, 0),
                "V": (x, y, z) == (0, 0, 3),
            }
            first = next((t for t, ok in possible.items() if ok and t in cases), None)
            if first is not None:
                files[f"{first}-{cut}"] += n
            else:
                branch = {(0, 1, 3): "C", (1, 1, 0): "P",
                          (0, 0, 0): "F0", (0, 1, 0): "F1"}[x, y, z]
                deferred[cut, branch] += n
    assert sum(files.values()) + sum(deferred.values()) == 65536
    return files, deferred


def reconcile(folder, files):
    assert files.keys() == {p.stem for p in folder.glob("*.gz")}
    values, checks = [], Counter()
    for name in ("replay", "confirm"):
        lines = (folder / (name + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        scores = {}
        for line in lines[1:-3] if name == "replay" else lines[1:-2]:
            if name == "replay":
                tag, n, cases, tests, shapes, result = line.split()
                assert int(n) == files[tag]
                cert = json.load(gzip.open(folder / (tag + ".gz")))
                stats = Counter(k[0] for k, v in cert)
                assert stats == {"p": int(tests), "H": int(shapes)}
                checks.update(stats)
                checks.update(cases=int(cases))
            else:
                word, tag, result = line.split()
                assert word == "0100103"
            assert tag not in scores and int(result) > 0
            scores[tag] = int(result)
        assert scores.keys() == files.keys()
        values.append(scores)
    assert all(0 <= values[1][k] - values[0][k] <= 4 for k in files)
    print("files checks tests H minimum1 minimum2")
    print(len(files), checks["cases"], checks["p"], checks["H"],
          *(min(s.values()) for s in values))


def pricing():
    from locate210.check import bounds
    from locate210.confirm import saving

    checked = 0
    for t, d, z in product("TNMBPUVGXRHKZ", range(801), (0, 1)):
        base = dict(T="T", N="N", M="M", B="B", P="P", U="U", V="V", G="V").get(t, "P")
        outer, inner = bounds(base, z, d)
        assert saving(d, z, t) == (outer, inner, inner, inner)
        factor = 2 * (1000 - d)
        assert all((v * factor).denominator == 1 for v in (outer, inner))
        a, b = int(inner * factor), int(outer * factor)
        assert 0 <= a <= b <= 2 * (800 - d)
        target = [a] * 4 + [b] * 4
        for r, h, k in product(range(1, 8, 2), (1, 3), (1, 3)):
            physical = []
            for x in range(1, 16, 2):
                v = 200 + 200 * (z == 0) + 200 * (x % 8 == r)
                v += 200 * (z == 0 and x % 4 == h) + 40 * (x % 4 == k)
                v += 40 * ((z == 0 and base == "V") or (z == 1 and base in "BPU"))
                v += 8 * (base in "PU")
                physical.append(2 * max(0, min(800, v) - d))
            ordered = sorted(physical)
            for n in (1, 2, 4, 8):
                assert sum(ordered[:n]) >= sum(target[:n])
                checked += 1
            for stride in (1, 2, 4, 8):
                for i in range(stride):
                    part = physical[i::stride]
                    assert sum(part) >= (sum(target) if stride == 1 else a * len(part))
                    checked += 1
    print("binary inequalities", checked)


if __name__ == "__main__":
    pricing()
    files, deferred = partition()
    print("excluded", sum(files.values()), "deferred", sum(deferred.values()))
    for t in ("P", "C", "F0", "F1"):
        print(t, sum(v for (c, x), v in deferred.items() if x == t))
    reconcile(here, files)
    print("PASS")
