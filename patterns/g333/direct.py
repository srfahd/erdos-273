"""Price the 54 rows of 70 directly after the binary and ternary omissions."""

from pathlib import Path
import gzip, json, sys
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "g333"))
from same import prices, core, verifier, Fixed
from row270.sieve import histogram, A, J, mixed, strips, experiment


def direct(req, l, u):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    selected = 0
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        nob = {m: t for m, t in active.items() if m != 70}
        count = 0
        if u % 2 == 0 and a >= 2:
            if b == 1:
                assert n % 2 == 0
                count = n // 2
            else:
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
for flags in ("ELL", "ESL", "ESS"):
    for k, _ in json.load(gzip.open(root / "g333" / f"J-{flags}-00.gz")):
        if k[0] != "p" or k[1] != 0:
            continue
        req, flag = core.request("333D", k, "1111", physical=Fixed(-1, 0, 0, 0))
        assert not flag
        tests += 1
        seen.add(req)
        simple = direct(req, *k[2:4])
        other = prices(req, flag, k[1:4])
        assert len(simple) == len(other) == 517
        assert all(0 <= other[m] - v <= 1 for m, v in simple.items())
    print(flags, tests, len(seen), flush=True)
assert tests == 66 and len(seen) == 45
print("PASS")
