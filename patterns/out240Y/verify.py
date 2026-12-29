"""All placements of 240 outside region 0 in code 001."""

import gzip, json, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from short240Y.verify import verifier, shapes, compare


def cases():
    for v in (-1, *range(10, 18)):
        for p in (1, 3):
            for j in (0, 2, 4, 6):
                yield "001", j, p, -2, -1, v, "X"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    paths = set()
    results = []
    for code, j, p, x, h, v, dig in cases():
        label = 15 if v == 15 and p == 1 else v if v <= 14 else v - 4
        path = here / ("small.gz" if v == -1 else f"{label}.gz")
        cert = json.load(gzip.open(path))
        ans = compare(code, cert, j, p, x, h, v, dig)
        print(code, j, p, x, h, v, dig, *ans, flush=True)
        results.append(ans)
        paths.add(path)
    assert paths == set(here.glob("*.gz")) and len(paths) == 7
    assert len(results) == 72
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
