"""The remaining quarter-3 tests of 240 for code 001."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from short240Y.verify import verifier, shapes, compare


def cases():
    for j in (0, 2, 4, 6):
        for p in (1, 3, 5, 7):
            for v in (3, 7):
                if p % 4 == 3 and p != v:
                    for a810 in (0, 1):
                        yield j, p, 0, -1, v, a810, f"zero-{a810}"
                yield j, p, 2, 1, v, 2, "second-1" if p % 4 == 1 else "second"
                if p % 4 == 3 and p != v:
                    yield j, p, 3, -1, v, 2, "third-7"
                else:
                    yield j, p, 3, -1, v, -1, f"third-{p%4}"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    paths = set()
    results = []
    for j, p, x, h, v, a810, label in cases():
        path = here / (label + ".gz")
        cert = json.load(gzip.open(path))
        ans = compare("001", cert, j, p, x, h, v, "X", a810)
        print(j, p, x, h, v, a810, *ans, flush=True)
        results.append(ans)
        paths.add(path)
    assert paths == set(here.glob("*.gz")) and len(paths) == 7
    assert len(results) == 80
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
        "minimum",
        min(x[2] for x in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
