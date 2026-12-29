"""Locate 600 for code 001 and 750 in region 0 using the same two marks."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from move600Y.verify import verifier, shapes, key, compare


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    files, results = set(), []
    for x in (-2, 10, 12, 13, 11):
        ps = range(0, 8, 2) if x == -2 else range(1, 8, 2) if x == 11 else (-2,)
        for p in ps:
            for j in ((0, 2, 4, 6) if p >= 0 else (-1,)):
                if x == -2:
                    name = "even2" if p % 4 == 2 else "even0-" + str(j % 4)
                else:
                    name = str(x)
                    if p >= 0:
                        name += "-" + str(p % 4)
                path = here / (name + ".gz")
                files.add(path)
                cert = json.load(gzip.open(path))
                out = compare("001", cert, j, p, x)
                print(x, p, j, *out, flush=True)
                results.append(out)
    assert files == set(here.glob("*.gz")) and len(files) == 8
    print(
        "files",
        len(files),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
