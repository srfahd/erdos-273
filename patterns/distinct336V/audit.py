"""Reuse the physical checks of meet180V and audit the new address sets."""

from itertools import product
from math import gcd
from functools import cache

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
    assert code[7:] == (1, 1, 1, 3, p, tuple(map(int, a)), (0, 1, 2, 3))
    binary = {10: (2, 0), 22: (2, 0), 28: (4, 0), 40: (8, 2), 60: (4, 2),
              70: (2, 0), 88: (8, 6), 100: (4, 2), 112: (16, 2 * int(p[0])), 180: (4, 0),
              250: (2, 0), 280: (4, 0), 336: (16, 2 * int(p[5])), 396: (4, 2), 420: (4, 0)}
    if p[4] != '9':
        binary[280] = (8, 2 * int(p[4]))
    zero = {30, 60, 150, 180, 240, 420}
    one = {42, 66, 126, 198, 210, 270, 330, 336, 378, 396, 462}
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
            if p[6:] == '1':
                candidates = {i for i in candidates if i % 12 == 10}
        assert {i % g for i in candidates} == {
            i for i in range(g) if check.allowed(tag, m, i, code, None, check.cut)
        }, (tag, m)
        count += g
    return count



@cache
def physical(tag, z, t, j, k):
    mask, q, p = tag.split("-")
    y, v, H, r, s = k if z else (9, 9, 9, 9, 9)
    points = {10:(0,0), 22:(0,0), 28:(0,0), 30:(0,0), 40:(2,0), 42:(0,1),
              60:(2,0), 66:(0,1), 70:(0,0), 88:(6,0), 100:(2,0),
              112:(2*int(p[0]),0), 126:(0,1), 180:(0,0), 210:(0,1),
              250:(0,0), 270:(0,1+3*y), 330:(0,1), 336:(2*int(p[5]),1),
              378:(0,1+3*v), 420:(0,0)}
    if str(t % 4) in mask:
        points[150] = (0,0)
    if p[4] != "9":
        points[280] = (2*int(p[4]),0)
    if z:
        points[198] = (0,1+3*r)
        points[396] = (2*H,1+3*s)
    live = {m:gcd(m,385**3) for m,(x,w) in points.items()
            if (2*t-x) % gcd(m,32) == (z+3*j-w) % gcd(m,27) == 0}
    assert (330 in live) == (z==1)
    if 60 in live and 150 in live:
        del live[70]
    factors = list(live.values())
    a = sum(1000//x for x in factors if x in (5,25,125))
    assert a < 1000 and (not z or a <= 648)
    b = factors.count(7)
    assert b <= 6
    assert b <= 4 or z and {28,42} <= live.keys()
    n = min(6-min(4,b), factors.count(35))
    assert not z or n >= 2 and {70,210} <= live.keys()
    return a, min(4,b), factors.count(11), n, 0


def coverage():
    groups = {letter: set() for letter in "ECD"}
    for c, y, v, r, s in product(range(3), range(9), range(9), range(3), range(3)):
        if r == s:
            continue
        order = list(dict.fromkeys([c, y % 3, 0, 1, 2]))
        def f(i):
            return order.index(i % 3)
        orbit = (f(y), f(v) + 3 * (y != v and f(y) == f(v)), 1, f(r), f(s))
        groups["E"].add(orbit)
        groups["C" if c not in (r,s) else "D"].add(orbit)
    assert len(groups["E"]) == 48
    for tag in check.tags:
        p = tag.split("-")[2]
        assert set(check.choices(p)) == groups[p[1]]
    seen = set()
    left = set()
    for gap, e, i, q, k, region in product((0,2,3), range(0,8,2), range(0,8,2), (0,2), "CD", (0,1)):
        a = "012" if gap == 3 else "013"
        swap = gap == 0 or (gap == 3 and e % 4 == 2)
        def norm(t):
            t ^= 2 * swap if t % 2 == 0 else 0
            return t
        h = norm(e) % 4
        b = norm(i) % 4 + 4 * (e != i and e % 4 == i % 4)
        matches = {f"{a}-3-{h}{x}00{y}{b}{w}" for w in ("",str(region)) for x in ("E", k) for y in (norm(q), 9)} & set(check.tags)
        if matches:
            seen.update(matches)
        else:
            left.add((a,h,b,norm(q),k,region))
    assert seen == set(check.tags)
    assert left == {("013", 2, i, q, k, 0) for i in (0, 6) for q in (0, 2) for k in "CD"}
    print("remaining", sorted(left))


if __name__ == "__main__":
    previous.check = check
    previous.coverage = coverage
    previous.project = project
    previous.physical = physical
    previous.run()
