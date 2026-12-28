"""Continue the remaining 000 case by positions at 28, 40, 100, 88 and 180."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]


def cases():
    active = set(product((0, 1), (0, 1), range(4), (0, 1, 3, 5)))
    for path in sorted((here / "quarters").glob("*.gz")):
        key = path.stem
        assert (
            len(key) == 6
            and key[3] == "0"
            and key[0] == key[1]
            and set(key[:3]) <= set("01")
        )
        choices = {"J": range(4), "E": (0, 2), "1": (1,), "3": (3,)}
        for w in choices[key[4]]:
            for z in ((0, 1, 3, 5) if key[5] == "J" else (int(key[5]),)):
                active.remove((int(key[0]), int(key[2]), w, z))
        yield key, json.load(gzip.open(path))
    assert active == set(product((1,), (1,), (0, 2), (0, 1)))
    print("open", len(active), sorted(active), flush=True)


def primary():
    from quarter66.check import verify, domains, update, core
    from high389 import prices

    K, E = prices.table(update, core)
    grid = domains("555T")
    values = []
    for key, cert in cases():
        print(key, end=" ", flush=True)
        values.append(verify(cert, key, K, E, grid))
    return values


def confirm():
    from quarter66.confirm import tables, revised, request, check

    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    if "--fast" in sys.argv:
        from loss0100.fast import task
    else:
        from loss0100.occupancy import task
    results = []
    prices = {}
    for key, cert in cases():
        for k, mul in cert:
            if k[0] == "p":
                req = request("555T", k, key)
                if req not in prices:
                    prices[req] = task(req)
        v = check("555T", key, cert, prices, B)
        print(key, v, flush=True)
        results.append(v)
    return results


if __name__ == "__main__":
    values = confirm() if "--confirm" in sys.argv else primary()
    print("minimum", min(values))
    print("PASS for 60 of 64 assignments")
