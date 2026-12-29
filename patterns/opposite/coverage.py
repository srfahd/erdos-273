"""Disjoint count of exclusions on 108, 162, 486, 96, 192, 256."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from more70.check import grids
from pairs550.cells import residual

locations = (0, 1, 3, 5)
ranges = [locations] * 5 + [(0, 3)]
extensions = ("311T", "315T", "511T", "513T", "515T", "535T")
last = ("313T", "353T")
vertical = ("331W", "333W", "335W", "551W", "553W", "555W")
pairs = ("333O", "555O", "333U", "555U", "333V")
short = ("330D", "550D")
latest = ("550T", "551D", "331D", "553D", "335D")
stages = {
    "by112": "350O 351O 530O 531O 330W 550W 330U 550U 335V 331V 555V 551V 553V 353V 355V 533V 535V 350D 351D 353D 355D 530D 531D 533D 535D 350T 351T 530T 531T 533T".split(),
    "zero192": "330O 331O 333O 335O 550O 551O 553O 555O".split(),
    "large192": "353O 355O 533O 535O".split(),
    "large256": "330O 331O 335O 551O 550O 553O 353O 355O 533O 535O".split(),
}


def grid(x, y, z, d, e, t):
    if y < 2:
        return str(y) + (str(z) if z < 2 else "S")
    if x < 2:
        return "LSX"
    if x != y:
        return f"{x}{y}X"
    prefix = f"{x}{y}{z}"
    if not z:
        return prefix
    return prefix + ("B" if d != 8 - x else "O" if e != d else "T" if t else "D")


def first(x, y, z, d, e, t):
    if y == 0 and z < 2:
        return "00/01"
    if y >= 3:
        if x == y and d != 8 - x:
            return "same"
        if x >= 3 and x != y and d < 2:
            return "small96"
        if x < 2:
            return "LSX"
        if d == x:
            return "opposite"
    else:
        if x < 2 or d < 2:
            return "large108"
        if d == x or e != d or z == 0:
            return "smallpair"
        if y == 0:
            return "smallpair"
        if t == 0:
            return "smallpair"
        assert x + d == 8 and e == d and y == 1 and t == 3
        return "extend355" if f"{x}{y}{z}T" in extensions else "fine70"
    assert x in (3, 5) and d == 8 - x
    prefix = f"{x}{y}{z}"
    if e == d and prefix + ("T" if t else "D") in latest:
        return "latest"
    if prefix + "D" in short and e == d and t == 0:
        return "short"
    if x == y == z and (e == 1 and t == 0 or e == x and (t == 0 or x == 3)):
        cut = prefix + ("O" if e == 1 else "V" if t else "U")
        assert cut in pairs
        return "pair"
    if e == 1 and t == 3 and prefix + "W" in vertical:
        return "vertical"
    if e == d and t == 3:
        if prefix == "353":
            return "fine70"
        if prefix == "355":
            return "355T"
        if prefix + "T" in extensions:
            return "extend355"
    for folder, cuts in stages.items():
        for cut in cuts:
            if cut[:3] != prefix:
                continue
            if folder == "zero192" and e != 0:
                continue
            if folder == "large192" and e >= 3:
                continue
            if folder == "large256" and t != 0:
                continue
            if {
                "O": e != d,
                "U": e == x,
                "W": e == 1 and t == 3,
                "V": e == x and t == 3,
                "D": e == d and t == 0,
                "T": e == d and t == 3,
            }[cut[3]]:
                return folder + "-" + cut[3]
    return None


def check_latest():
    # The five first partitions and their complementary cells.
    def checked(folder, name="replay"):
        lines = (root / folder / (name + ".txt")).read_text().splitlines()
        assert lines[-1] == "PASS"
        return [r.split() for r in lines[:-1]]

    extras = {g: set() for g in latest}
    for folder, g in [("third180", "551D")] + [
        ("next180/" + g, g) for g in ("331D", "553D", "335D")
    ]:
        for r in checked(folder):
            if r[0].startswith("E"):
                extras[g].add(("1010Y", r[0]))
    checked("mark336")
    extras["335D"].add(("1010Y", "ESS"))
    for folder in ("double1111", "lift331", "lift335", "lift1111"):
        for r in checked(folder):
            if r[0] in latest:
                extras[r[0]].add(("1111", r[1]))
    checked("odd180")
    extras["550T"].add(("1010Y", "ESS"))
    for r in checked("extra180"):
        if r[0].startswith("550T-1010Y-"):
            extras["550T"].add(("1010Y", r[0].split("-")[2]))
    for r in checked("pairs550", "finish"):
        if r[0] in ("1102", "1110Y") and len(r[1]) == 3:
            extras["550T"].add((r[0], r[1]))
    for r in checked("pairs550", "others"):
        if r[0] in latest:
            extras[r[0]].add(("1110Y", "ESL"))

    # plain.py checks each omitted set against the actual 168 cells.
    for g, n in zip(latest, (12, 6, 8, 7, 7)):
        assert len(extras[g]) == n and extras[g] == residual(g)
        rows = checked("pairs550/" + g)
        assert rows[-2][:2] == ["cells", str(168 - n)]
        assert {r[0] for r in rows[:-2]} == {
            path.stem for path in (root / "pairs550" / g).glob("*.gz")
        }
    return extras


def records():
    check_latest()
    for g in ("35", "53"):
        assert (root / "opposite" / g / "replay.txt").read_text().splitlines()[
            -1
        ] == "PASS"
    for folder, cuts in {**stages, "smallpair": ["33", "35", "53", "55"]}.items():
        assert len(set(cuts)) == len(cuts)
        for cut in cuts:
            for name in ("replay", "audit"):
                lines = (root / folder / cut / (name + ".txt")).read_text().splitlines()
                assert lines[-1] == "PASS"
                if name == "replay":
                    assert {
                        line.split()[0] for line in lines if line and line[0].isdigit()
                    } == {p.stem for p in (root / folder / cut).glob("*.gz")}
    for folder in ["t355", "t355/aligned"] + [
        "extend355/" + g for g in extensions + last + vertical + pairs + short
    ]:
        path = root / folder
        lines = (path / "replay.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        stems = {p.stem for p in path.glob("*.gz")}
        assert {
            line.split()[0] for line in lines if line and line[0].isdigit()
        } == stems
        if folder.startswith("extend355"):
            g = path.name
            count = {
                "313T": 165,
                "353T": 164,
                "333W": 166,
                "555W": 166,
                "330D": 163,
                "550D": 163,
            }.get(g, 168)
            assert (
                lines[0]
                == f"grid {g} files {len(stems)} orientation and address cases {count}"
            )
    assert (root / "t355/joint.txt").read_text().splitlines()[-1] == "PASS"
    assert (root / "t355/replay.txt").read_text().splitlines()[
        0
    ] == "verified partition excluding 1110Y-LSL 111 of 112"
    assert {p.stem for p in (root / "t355/aligned").glob("*.gz")} == {
        "355T-1110Y-ESL",
        "355T-1110Y-FSL",
    }
    for folder in ("m396", "fine70", "oct240"):
        path = root / folder
        lines = (path / "replay.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        stems = {p.stem for p in path.glob("*.gz")}
        if folder == "fine70":
            assert {
                tuple(line.split()[:2]) for line in lines if line and line[0] in "HG"
            } == {
                (d, p.stem)
                for d in ("G150", "G270", "H0", "H1")
                for p in (path / d).glob("*.gz")
            }
            assert sum(1 for line in lines if line and line[0] in "HG") == 24
        else:
            assert {
                line.split()[0] for line in lines if line and line[0].isdigit()
            } == stems
            if folder == "m396":
                assert {"313T-1111-ESL-" + v for v in ("N", "P", "I-N", "I-Y")} <= stems
    path = root / "fine70" / "W"
    lines = (path / "replay.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    assert {tuple(line.split()[:2]) for line in lines if line and line[0] in "HG"} == {
        (d, f"{g}-1010Y-{k}")
        for d in ("H0", "G270", "G150")
        for g in ("333W", "555W")
        for k in ("ESL", "ESS")
    }
    path = root / "fine70" / "D"
    lines = (path / "replay.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    assert {tuple(line.split()[:2]) for line in lines if line and line[0] in "HGQ"} == {
        (d, f"{g}-{key}-{k}")
        for g in short
        for key, branches, triples in (
            ("1010Y", ("H0", "G270", "G150"), ("ESL", "ESS")),
            ("1110Y", ("H1", "Q1", "Q3"), ("ELL", "ESL", "ESS")),
        )
        for d in branches
        for k in triples
    }
    counts = grids()
    counts.update({"333T": 1, "555T": 1})
    raw = list(product(*ranges))
    assert Counter(grid(*a) for a in raw) == counts
    result = {a: first(*a) for a in raw}
    counts = Counter(result.values())
    for name, n in zip(
        ("00/01", "same", "small96", "LSX", "large108", "opposite", "smallpair"),
        (256, 192, 128, 512, 576, 64, 186),
    ):
        assert counts[name] == n
    assert counts["355T"] == 1 and counts["extend355"] == 6
    assert counts["fine70"] == 2 and counts["vertical"] == len(vertical)
    assert counts["pair"] == 5
    assert counts["short"] == 2
    assert counts["latest"] == len(latest)
    return result


def run():
    data = records()
    alive = [a for a, r in data.items() if not r]
    assert all(
        x + d == 8 and x in (3, 5) and e != 0 and y != 0 for x, y, z, d, e, t in alive
    )
    assert set(alive) == {
        (x, x, z, 8 - x, 8 - x, t)
        for x, z, t in product((3, 5), locations, (0, 3))
        if (t == 0 and z == x) or (t == 3 and (z != 0 or x == 3))
    }
    print("first exclusion on each tuple")
    for key, n in sorted(Counter(v for v in data.values() if v).items()):
        print(key, n)
    print("remaining", len(alive), "of", len(data))
    print("nominal absence compatible with all destinations")
    for i, m in enumerate((108, 162, 486, 96, 192, 256)):
        rows = Counter(a[:i] + a[i + 1 :] for a in alive)
        print(m, sum(v == len(ranges[i]) for v in rows.values()))
    print("108 162 486 96 192 256")
    for row in alive:
        print(*row)
    print("PASS")


if __name__ == "__main__":
    run()
