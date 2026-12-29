"""The half of 196 in both codes and the half of 396 in 110."""

import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from move600Y.verify import verifier, shapes, compare


def cases():
    for code in ("001", "110"):
        for v in (-1, 1):
            yield code, v, -1, here / f"{code}-{'small' if v<0 else 'odd'}.gz"
    yield "110", 0, 0, here / "110-even.gz"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    finished = set()
    results = []
    for code, v, h, path in cases():
        cert = json.load(gzip.open(path))
        ans = compare(code, cert, -1, -2, -2, v, h)
        assert ans[-1] > 0
        print(code, v, h, *ans, flush=True)
        finished.add(path)
        results.append(ans)
    assert finished == set(here.glob("*.gz")) and len(finished) == 5
    print(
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
