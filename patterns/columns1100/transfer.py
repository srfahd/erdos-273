"""Reprice the 25 certificates with 60 moved to the other region."""

from collections import defaultdict
from itertools import product
import json, gzip

from check import choose, fixed, grid, here, live


def main():
    variants = defaultdict(set)
    for case in product(live, live, live, live, live, (0, 3)):
        name = choose(*case)
        variants[name].add(fixed(name, case))
    print("leaf,original_floor,moved_floor")
    for name in sorted(variants):
        R = grid(name)
        cert = json.load(gzip.open(here / (name + ".gz")))
        ids = {m: j for j, m in enumerate(R.l)}
        tests, shapes = [], []
        for k, v in cert:
            if k[0] == "H":
                shapes.append((*k[1:], v))
            else:
                _, z, h, a, b, c, p, t, order = k
                assert h == 2 and k[0] == "p"
                tests.append(([z, a, b, c, p, t, [ids[m] for m in order]], v))
        floors = []
        for dest in (1, 0):
            limits = []
            for placement in sorted(variants[name]):
                loc = {
                    10: 0,
                    28: 0,
                    40: 0,
                    30: 0,
                    42: 1,
                    22: 3,
                    60: dest,
                    66: 1,
                    70: 0,
                    88: 0,
                    **dict(placement),
                }
                limits.append(R.check(loc, (tests, shapes, [])))
            floors.append(min(limits) * 10**15 // 1)
        assert floors[0] > 0
        print(name, *floors, sep=",", flush=True)


if __name__ == "__main__":
    main()
