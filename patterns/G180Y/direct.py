"""Insert 70 directly after support compression, without mixing two kernels."""

from pathlib import Path
import gzip, json, sys
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from G180Y.verify import core, verifier, grids, key, prices, shapes, Mark
from row270.sieve import histogram, A, J, mixed, strips, experiment
from functools import cache


@cache
def direct(req, l, u):
    shape, caps, order, bands = req
    rows = len(shape[0])
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    selected = 0
    assert rows in (80, 81)
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        nob = {m: t for m, t in active.items() if m != 70}
        count = 0
        if u % 2 == 0 and a >= 2:
            if b == 1:
                assert n % (rows - 27) == 0
                count = 27 * (n // (rows - 27))
            else:
                assert b >= 2
                count = n
        if count:
            events.append((count * den, active))
        if count < n:
            events.append(((n - count) * den, nob))
        selected += count
    assert selected == (
        0 if u % 2 else 54 * min(64, 256 >> l) * 2 ** (A - 8) * 3 ** (J - 5)
    ), (selected, l, u, shape, histogram(shape, A, J))
    for b, a, n, active in strips(shape):
        assert 70 not in active
        if bands[b][a]:
            events.append((-n * int(bands[b][a] * den), active))
    gross = experiment(caps, 5, 0)(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -(-v // den) for m, v in gross.items()}


assert set(sys.argv[3:]) <= {"--fast", "--paired"}
verifier.start(*map(Path, sys.argv[1:3]))
seen = set()
tests = 0
for g in grids:
    shapes(g)
    for flags in ("ELL", "ELS", "ESL", "ESS"):
        name = f"{g}-{key}-{flags}.gz"
        f = next(
            d / name
            for d in (here, here.parent / "G270Y", here.parent / "digit1110Y")
            if (d / name).exists()
        )
        for k, _ in json.load(gzip.open(f)):
            if k[0] != "p" or k[1] != 0:
                continue
            for t in (0, 1):
                req, flag = core.request(g, k, key, physical=Mark(-1, 0, 0, t, -1))
                assert not flag and len(req[0][0]) == 81 - int(g == "330T")
                tests += 1
                seen.add(req)
                simple = direct(req, *k[2:4])
                other = prices(req, flag, tuple(k[1:4]), rows=54)
                assert len(simple) == len(other) == 517
                assert all(0 <= other[m] - v <= 1 for m, v in simple.items())
    print(g, tests, len(seen), flush=True)
print("PASS")
