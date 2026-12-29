"""Audit the two odd-quarter credits, allowing all coincidences on 125 points."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def residue(r, m):
    return sum(1 << x for x in range(r, 125, m))


# The digits of 10,30,60,40,100 are relabelled 0,1,2,3,4.
# The two children of 100 and 150 can then be called 4 and 9.
digits = tuple(residue(i, 5) for i in range(5))
children = (residue(4, 25), residue(9, 25))


def credit(parts):
    occupied = total = 0
    for part in parts:
        total += 8 * part.bit_count()
        occupied |= part
    return min(total - 8 * occupied.bit_count(), max(0, total - 800))


def odd(parts, y, d, same):
    # Of 27 equal rows, three belong to Y. Mark one row for 810
    # either within or outside Y, or leave 810 outside region 0.
    with_270 = parts + (digits[y],)
    value = 3 * credit(with_270) + 24 * credit(parts)
    if d >= 0:
        base = with_270 if same else parts
        value += credit(base + (digits[d],)) - credit(base)
    return value


# The exact available credit is linear in (b1,b3).
# The two minima in the desired bound have break rays at (12,13)
# and (10,13). Check these rays and the two coordinate axes.
rays = ((1, 0), (12, 13), (10, 13), (0, 1))
profiles = 0
for y in (3, 4):
    for d, same in [(-1, False), *product(range(5), (False, True))]:
        for a, b in product(range(125), repeat=2):
            fixed = digits[:3] + children + (1 << a, 1 << b)
            c1 = odd(fixed + (digits[3],), y, d, same)
            c3 = odd(fixed, y, d, same)
            for x1, x3 in rays:
                wanted = 3 * (96 * x1 + min(104 * x1, 96 * x3))
                if d >= 0:
                    wanted += 96 * x1 + min(104 * x1, 80 * x3)
                assert c1 * x1 + c3 * x3 >= wanted
            profiles += 1
assert profiles == 2 * 11 * 125**2
print("profiles", profiles, "inequalities", len(rays) * profiles)
print("PASS")
