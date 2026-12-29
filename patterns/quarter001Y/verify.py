"""Restrict 240, 396, 400 and 600 for code 001 in 333T-1110Y-ESL."""

from pathlib import Path
from itertools import product
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from short240Y.verify import verifier, shapes, key, compare
from move600Y.verify import compare as simple


def cases():
    for v in (1, 5):
        yield "b1-0.-2.-2", -1, -2, -2, -1, v
    for j, p, x in product((0, 2, 4, 6), (1, 3, 5, 7), (0, 1, 2)):
        a = p % 4
        if x == 0:
            tag = "v00"
        elif x == 1:
            tag = "p00"
        elif a == 1 and j % 4 == 0:
            tag = "p00"
        else:
            tag = "p20"
        yield f"{tag}.{a}.{x}", j, p, x, 0, -2
        for v in (3, 7):
            if x == 0 and a == 3 and p != v:
                continue
            if x == 2:
                continue
            tag = "z3" if x == 0 and a == 3 else "b7" if a == 3 and p != v else "b3"
            yield f"{tag}-0.{a}.{x}", j, p, x, 1, v


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    used, results = set(), []
    for name, j, p, x, h, v in cases():
        path = here / (name + ".gz")
        used.add(path)
        cert = json.load(gzip.open(path))
        ans = (
            simple("001", cert, j, p, x, 0, h)
            if v == -2
            else compare("001", cert, j, p, x, h, v, "X" if v % 4 == 1 else "B")
        )
        print(j, p, x, h, v, name, *ans, flush=True)
        results.append(ans)
    assert used == set(here.glob("*.gz")) and len(used) == 13
    assert len(results) == 106
    print(
        "files",
        len(used),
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
