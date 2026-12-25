"""Exploratory rounding experiments. Run probe.py NOTE25 1, 2 or 3.
No outcome of this floating-point program is used as a proof.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
case_number = int(sys.argv[2])

from halves339 import search as h


def instances(case):
    a, b, c = {1: (11, 0, 35), 2: (11, 35, 8), 3: (11, 6, 35)}[case]
    h.head.update({36: a, 72: b, 108: c})
    h.U = h.rows.Domain(
        [u for u in range(432) if all(u % m != v for m, v in h.head.items())], 4, 3
    )
    h.C = h.jf.FastCheck(h.U, h.g)
    j = 0 if case == 2 else 1
    return {30: j, 42: j + 1, 60: j, 66: j + 1}


def main(case):
    fixed = instances(case)
    search = h.Full()
    search.setup(1, fixed, even96=False)
    print("head", h.head, "regions", fixed, "halves", {28: 0, 40: 1, 60: 0}, flush=True)
    locked = {}
    for step in range(13):
        v = search.refine(fixed, 6 if locked else 14)
        if v > 0.00005:
            print("positive search objective")
            return
        if step == 12:
            break
        for m in sorted(h.C.labels):
            if m in locked or m > 580:
                continue
            opts = []
            for z in ([0, 1, 2, 5] if m % 3 == 0 else [0, 3]):
                for side in ([0, 1] if m % 4 == 0 and z < 3 else [2]):
                    t = float(search.prop(z, side, m))
                    if t > 0.00001:
                        opts.append((round(t, 6), z, side))
            if len(opts) > 1:
                break
        else:
            break
        t, z, s = max(opts)
        print("fix", m, z, s, t, flush=True)
        search.fix({m: z})
        if s != 2:
            search.opt.changeColBounds(search.os[z][m], 1 - s, 1 - s)
        locked[m] = (z, s)
    print("no certificate found", locked)


if __name__ == "__main__":
    main(case_number)
