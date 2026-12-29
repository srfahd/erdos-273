"""Summary of the seven conditional comparisons for the two remaining words."""
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
steps = {
    "0100100": ("near0100", "trace100", "lifts100"),
    "0101100": ("odd100L", "point70L", "odd150L", "odd210L"),
}


def stage(name):
    folder = here.parent / name
    lines = (folder / "audit.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    keys = lines[1].split()
    data = dict(zip(keys, map(int, lines[2].split()), strict=True))
    files = sorted(folder.glob("*.gz"))
    assert len(files) == data["files"] == 35
    tests = 0
    for f in files:
        with gzip.open(f) as stream:
            tests += sum(k[0] == "p" for k, _ in json.load(stream))
    assert tests == data["tests"]
    assert min(data["minimum1"], data["minimum2"]) > 0
    return len(files), data["checks"], tests


if __name__ == "__main__":
    total = [0, 0, 0]
    print("word files checks tests")
    for word, names in steps.items():
        record = [sum(v) for v in zip(*(stage(name) for name in names))]
        total = [a + b for a, b in zip(total, record)]
        print(word, *record)
    print("total", *total)
    for check in ("check", "direct", "real"):
        assert (here / (check + ".txt")).read_text().splitlines()[-1] == "PASS"
    print("PASS")
