"""Compare the two mixed kernels, including caps at both endpoints."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
import gzip, json
from pathlib import Path
import random, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import domain, request
from loss0100.occupancy import task as reference, mixed
from loss0100.fast import task


def trials():
    rng = random.Random(570)
    actual = set()
    for path in sorted((here.parent / "joint0003").glob("*.gz")):
        tag, cut = path.stem.split("-")
        shape = domain(cut)
        actual.update(
            request(k, shape, tag) for k, v in json.load(gzip.open(path)) if k[0] == "p"
        )
    yield from rng.sample(sorted(actual), 20)
    shapes = [v[0] for v in domain("555T").values()]
    for _ in range(6):
        for caps in (
            (0, 0, 0),
            (800, 857, 909),
            (799, 857, 909),
            tuple(rng.randrange(i) for i in (801, 858, 910)),
        ):
            d = caps[0]
            denominator = 2 * (1000 - d)
            discounts = tuple(
                Q(rng.randrange(2 * (800 - d) + 1), denominator) for _ in range(4)
            )
            order = list(sorted(mixed))
            rng.shuffle(order)
            yield rng.choice(shapes), caps, tuple(order), discounts


def compare(req):
    a = reference(req)
    b = task(req)
    assert a == b
    return len(a)


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=int(sys.argv[1])) as pool:
        results = list(pool.map(compare, trials()))
    print("orders", len(results), "prices", sum(results))
    print("PASS")
