"""Reuse the physical checks of meet180V and audit the new address sets."""

from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from meet180V import audit as previous

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    a, q, p = tag.split("-")
    code = check.code_for(tag)
    assert code[7:] == (1, 1, 1, 3, "8E009", tuple(map(int, a)), (0, 1, 2, 3))
    binary = {10: (2, 0), 22: (2, 0), 28: (4, 0), 40: (8, 2), 60: (4, 2),
              70: (2, 0), 88: (8, 6), 100: (4, 2), 112: (4, 0), 180: (4, 0),
              250: (2, 0), 280: (4, 0), 336: (4, 0), 396: (4, 2), 420: (4, 0)}
    zero = {30, 60, 150, 180, 240, 336, 420}
    one = {42, 66, 126, 198, 210, 270, 330, 378, 396, 462}
    labels = set(check.core.mixed) | set(check.core.domain(check.cut)[0][1])
    assert zero | one | set(binary) | {600} <= labels
    count = 0
    for m in labels:
        d, r = binary.get(m, (1, 0))
        g = gcd(m, 144)
        candidates = set(range(r, 144, d))
        if m in zero | one:
            candidates &= set(range(4 * (m in one), 144, 6))
        if m == 600:
            candidates = {i for i in candidates if i % 6 == 0 or i % 12 == 10}
        assert {i % g for i in candidates} == {
            i for i in range(g) if check.allowed(tag, m, i, code, None, check.cut)
        }, (tag, m)
        count += g
    return count


def coverage():
    assert set(check.tags) == {"012-3-8E009", "013-3-8E009"}
    wanted = set()
    for c, y, v, r, s in product(range(3), range(9), range(9), range(3), range(3)):
        if r == s:
            continue
        order = list(dict.fromkeys([c, y % 3, 0, 1, 2]))
        def f(i):
            return order.index(i % 3)
        wanted.add((f(y), f(v) + 3 * (y != v and f(y) == f(v)), 1, f(r), f(s)))
    assert len(wanted) == 48 and wanted == set(check.choices("8E009"))


if __name__ == "__main__":
    previous.check = check
    previous.coverage = coverage
    previous.project = project
    previous.run()
