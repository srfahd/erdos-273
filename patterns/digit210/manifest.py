"""Check all choices of 40, 60 and 100 and destinations of 198 and 270."""

from itertools import product
from collections import Counter


def files(here, grid="333T"):
    seen = Counter()
    for q40, h60, h100 in product(range(4), range(2), range(2)):
        side = q40 % 2
        for m198, m270 in product((0, 1, 3, 5), repeat=2):
            code = f"{side}{h60}{h100}"
            if code in ("101", "111"):
                code += str(min(m270, 3))
                if code == "1010":
                    code += "Y" if m198 == 1 else "N"
            else:
                code += "2"
            seen[grid + "-" + code] += 1
    assert len(seen) == 13 and sum(seen.values()) == 256
    paths = sorted(here.glob("*.gz"))
    assert {p.stem for p in paths} == set(seen)
    return paths
