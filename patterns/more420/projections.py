"""Projection bounds for the private points of 420 after ternary row deletions."""

from collections import Counter
from fractions import Fraction as Q
import gzip, json
from pathlib import Path
from functools import cache
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from more420.check import files, here, expand, core
from more70 import check as omission

if not __debug__:
    raise RuntimeError("Enable assertions")


def scores():
    root = here.parent / "third420"
    for folder in (root, root / "555T"):
        lines = (folder / "replay.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        floors = {row.split()[0]: int(row.split()[1]) for row in lines[1:-2]}
        assert set(floors) == {p.stem for p in folder.glob("*.gz")}
        assert len(floors) == 14
        for name, value in floors.items():
            yield name, value, json.load(gzip.open(folder / (name + ".gz")))
    lines = (here / "replay.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    floors = {row.split()[0]: int(row.split()[1]) for row in lines[2:-2]}
    assert set(floors) == {p.stem for p in files()}
    for path in files():
        yield path.stem, floors[path.stem], expand(path)


def other_scores():
    root = here.parent / "half70"
    for folder in (root, root / "555T"):
        lines = (folder / "replay.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        for row in lines[2:-2]:
            name, _, value, _ = row.split()
            yield name, int(value), json.load(gzip.open(folder / (name + ".gz")))
    for mode in ("full", "rows"):
        lines = (omission.here / (mode + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        for row in lines[1:-2]:
            name, _, _, value = row.split()
            yield name, int(value), omission.expand(
                omission.here / mode / (name + ".gz")
            )


def project(name, cert, value, only70=False):
    cut = name.split("-")[0]
    assert value > 0
    budget = Counter()
    W = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, l, u, i, j, d, order = k
        W += v
        if only70 and not (z == 0 and l > 1 and u % 2 == 0):
            continue
        for q in range(4):
            if q % (2 ** (l - 1)) == u:
                budget[z, q] += Q(v * 10**6, (1000 - i) * (1000 - j))
    bounds = {}
    for z in (0, 1, 3, 5):
        weights = core.geometry(cut, z, 1, 0)[0][0]
        width = Q(len(weights), 81) if z < 2 else Q(12 * sum(weights), 256 * 243)
        for h in range(2):
            peak = max(budget[z, h], budget[z, h + 2])
            # Use two as a marker for an impossible position if the peak vanishes.
            target = Q(420 * W * value, 10**15)
            ratio = target / peak if peak else Q(2)
            maximum = width * (budget[z, h] + budget[z, h + 2]) / 2
            bounds[z, h] = (ratio, target > maximum)
    return bounds


PLACES = tuple((z, h) for z in (0, 1, 3, 5) for h in range(2))


@cache
def partial():
    moved = {}
    original = {}
    for name, value, cert in other_scores():
        moved[name] = project(name, cert, value)
        original[name] = project(name, cert, value, only70=True)[0, 0]
    assert len(moved) == len(original) == 490
    return moved, original


@cache
def datasets():
    nested = {name: project(name, cert, value) for name, value, cert in scores()}
    moved, original = partial()
    assert nested.keys() == moved.keys() == original.keys()
    return nested, moved, original


def masks():
    """For each orientation, return all excluded (region,half) positions for 420."""
    nested, moved, original = datasets()
    return {
        name: {
            k
            for k in PLACES
            if nested[name][k][1] or moved[name][k][1] or original[name][1]
        }
        for name in nested
    }


def run():
    nested, moved, original = datasets()
    union = masks()
    print("files", len(nested))
    print("region half joint_ppm case nested moved either including_70")
    for k in PLACES:
        ratio, case = min(
            (max(nested[name][k][0], moved[name][k][0]), name) for name in nested
        )
        assert 0 < ratio <= 1
        counts = [
            sum(nested[name][k][1] for name in nested),
            sum(moved[name][k][1] for name in nested),
            sum(nested[name][k][1] or moved[name][k][1] for name in nested),
            sum(k in parts for parts in union.values()),
        ]
        print(*k, int(ratio * 10**6), case, *counts)
    for mode, cases in (
        (
            "nested",
            [name for name in nested if all(nested[name][k][1] for k in PLACES)],
        ),
        ("moved", [name for name in nested if all(moved[name][k][1] for k in PLACES)]),
        ("original 70", [name for name in nested if original[name][1]]),
        ("union", [name for name in union if len(union[name]) == len(PLACES)]),
    ):
        print("fully excluded", mode, len(cases), *sorted(cases))
    print("PASS")


if __name__ == "__main__":
    run()
