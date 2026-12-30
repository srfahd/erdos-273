"""Recheck the nine pair exclusions without the GPU, cuts or gain arithmetic.

The JSON only chooses a candidate integer weight vector. For each of the 63
comparisons we rebuild the physical placements and optimize the full cost over
the two restricted axes and every unrestricted address directly.
"""
from functools import partial
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from full420 import check as trial
from even280T import check as other

base = trial.base
core = base.core

# Direct restrictions in transformed coordinates. The two outside alternatives
# for 378 together include every position outside the progression of 42.
restrictions = {
    "240*": lambda r: r % 6 not in (0, 4),
    "2501": lambda r: r % 2 == 1,
    "270*": lambda r: r % 6 not in (0, 4),
    "280*": lambda r: r % 2 == 1,
    "378*": lambda r: r % 6 not in (0, 4),
    "3780": lambda r: r % 6 == 0,
}
pairs = tuple(product(("240*", "2501"), ("270*", "280*"))) + (
    ("270*", "280*"),
) + tuple(product(("270*", "280*"), ("378*", "3780")))


def domains():
    # Transport 88 with the quarter that is missing. All pair conditions above
    # depend only on region or parity, hence are invariant under 0 <-> 2.
    tags = set()
    for missing, q in product((0, 2, 3), range(4)):
        mask = set(range(4)) - {missing}
        if missing == 0 or (missing == 3 and q == 2):
            flip = (2, 1, 0, 3)
            mask = {flip[x] for x in mask}
            q = flip[q]
        tags.add("111-" + "".join(map(str, sorted(mask))) + "-" + str(q))
    assert len(tags) == 7
    return tags


def permit(q, pair, m, r, code, u, cut):
    # Derive the parent restrictions from the placement hypotheses, independently
    # of the transfer code and of the source of the selected weights.
    if m in (10, 22, 70):
        return r % 2 == 0
    if m == 28:
        return r % 4 == 0
    if m == 40:
        return r % 8 == 2
    if m == 60:
        return r % 12 == 6
    if m == 88:
        return r % 8 == 2*q
    if m == 100:
        return r % 4 == 2
    if m in (30, 150):
        return r % 6 == 0
    if m in (42, 66, 126, 210):
        return r % 6 == 4
    if m == 420:
        return r % 6 in (0, 4)
    for name in pair:
        if m == int(name[:3]):
            return restrictions[name](r)
    return True


def candidate(records, pair):
    def score(row):
        return row["base"] + sum(row["gain"][s[:3]][s[3:]] for s in pair)
    best = max(records, key=score)
    assert score(best) > 0
    return best["source"]


def run():
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    trial.install()
    bounds = core.revised(note, update)
    weights = base.certificates(trial.here, trial.tags)
    seeds = base.certificates(other.here, other.tags)
    data = json.loads((here / "cuts.json").read_text())
    assert set(data) == domains() and len(set(pairs)) == 9
    labels = set(core.mixed) | set(core.domain(trial.cut)[0][1])
    assert {240, 250, 270, 280, 378, 420} <= labels
    assert all((restrictions["378*"](r) + restrictions["3780"](r)) ==
               int(r % 6 != 4) for r in range(gcd(378, 144)))
    print("domain pair source tests direct-margin")
    floors = {}
    total = 0
    for tag in sorted(data):
        code = trial.code_for(tag)
        q = int(tag[-1])
        assert code[7:] == (1, 1, 1, q, tuple(map(int, tag[4:7])), (0, 1, 2, 3))
        prepared = {}
        for pair in pairs:
            src = candidate(data[tag], pair)
            if src not in prepared:
                cert = weights[src] if src == tag else seeds[src]
                # Reprice every test on the current two masks and quarter of 88.
                asks = []
                for key, v in cert:
                    if key[0] != "p":
                        continue
                    _, z, level, u, d, e, f, order = key
                    req = base.prev.request(key, code, trial.cut)
                    absent, depths, job = req
                    cells = range(u, 16, 2**(level - 1))
                    hits = sum(z == 1 or (z == 0 and t % 4 in code[-2]) for t in cells)
                    assert {150, 210} - set(absent) == ({(150, 210)[z]} if hits else set())
                    if hits:
                        assert sum(min(len(cells), 2**(5-i)) for i in depths) == len(depths)*hits
                    assert job[2] == tuple(m for m in order if m not in absent) + absent
                    asks.append(req)
                prepared[src] = cert, len(asks), {a: base.price(a) for a in set(asks)}
            cert, count, jobs = prepared[src]
            core.allowed = partial(permit, q, pair)
            # All other positions are free, including both halves in each of
            # the two regions for 420. Missing optional labels admit nominal
            # addresses outside the large regions.
            for m in labels:
                valid = {r for r in range(gcd(144, m))
                         if core.allowed(m, r, code, None, trial.cut)}
                assert valid
                if m == 420:
                    assert valid == {0, 4, 6, 10}
            n, floor = core.check(code, trial.cut, None, cert, bounds, jobs)
            assert n == count and floor > 0
            print(tag, "+".join(pair), src, n, floor, flush=True)
            floors[tag, pair] = floor
            total += n
        base.prev.prev.price.cache_clear()
        base.price.cache_clear()
    assert set(floors) == set(product(domains(), pairs)) and len(floors) == 63
    print("comparisons", len(floors), "tests", total, "minimum", min(floors.values()))
    print("PASS")


if __name__ == "__main__":
    run()
