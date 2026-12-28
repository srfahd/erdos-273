"""Direct check of the seventy-two compressed rows without virtual depths."""

from math import lcm
import gzip, json, sys

from replay import (
    core,
    files,
    decode,
    histogram,
    A,
    J,
    mixed,
    strips,
    experiment,
    corrected,
)

if not __debug__:
    raise RuntimeError("Enable assertions")


def direct270(req):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert b >= 1
        if b == 1:
            # At each binary rank the outer 54 rows split into 9 and 45.
            assert n % 6 == 0
            events.append((n * den // 6, {m: t for m, t in active.items() if m != 70}))
            n = 5 * n // 6
        events.append((n * den, active))
    for b, a, n, active in strips(shape):
        assert 70 not in active
        if bands[b][a]:
            events.append((-n * int(bands[b][a] * den), active))
    gross = experiment(caps, 5, 0)(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -((-v) // den) for m, v in gross.items()}


def run():
    assert set(sys.argv[1:]) <= {"--fast"}
    seen = set()
    tests = 0
    for p in files("G270"):
        cut, key, _ = decode(p)
        for k, _ in json.load(gzip.open(p)):
            if k[0] != "p" or k[1] != 0:
                continue
            req, flag = core.request(cut, k, key)
            assert not flag
            tests += 1
            if req in seen:
                continue
            seen.add(req)
            direct = direct270(req)
            combined = corrected(req, flag, "G270", k[1:4])
            assert len(direct) == len(combined) == 517
            # Rounding the two endpoints first costs at most one unit per label.
            assert all(0 <= combined[m] - v <= 1 for m, v in direct.items())
        print(p.stem, tests, len(seen), flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
