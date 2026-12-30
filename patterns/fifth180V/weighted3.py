"""One additional weighted test for the small region 3 of 555T.

Install after the ordinary more198Z overrides. Only (3, 1, 3) is special.
The ordinary test (3, 1, 0) remains available with its original prices.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd, lcm
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

POS = (3, 1, 3)
SHAPE = ((35,) * 27, 5, "weighted3")
PROFILE = Counter({(2, 1): Q(3, 128), (2, 2): Q(3, 64), (3, 2): 1, (4, 2): 1})


def pure(m):
    """Price before upward rounding."""
    num = min(35, 256 // gcd(256, m)) * min(27, 243 // gcd(243, m))
    return Q(num, lcm(m, 256 * 243)) * (Q(67, 70) if m % 8 and m % 9 == 0 else 1)


@cache
def histogram(I, J):
    """Exact counts at the precision of the mixed prices."""
    assert I >= 9 and J >= 5
    h = {}
    for a in range(2, I + 1):
        width = 2 ** (I - a - (a < I))
        for b in range(1, J + 1):
            height = 2 * 3 ** (J - b - 1) if b < J else 1
            q = width * height
            used = q * PROFILE[min(a, 4), min(b, 2)]
            assert 0 <= used <= q and int(used) == used
            if used:
                h[a, b] = (int(used), q)
    assert sum(x for x, _ in h.values()) == 35 * 27 * 2 ** (I - 8) * 3 ** (J - 5)
    return h


def _histogram(old):
    def choose(shape, I, J):
        if shape == SHAPE:
            return histogram(I, J)
        return old(shape, I, J)

    return choose


def install(core):
    """Extend geometry, occupied fractions and mixed rank counts.

    The third entry of POS selects a test, not a binary residue.
    Every residue compatible with the original region is charged.
    """
    from row270 import sieve
    from trim162 import confirm

    geometry, grid, profile = core.geometry, core.grid, core.refined_profile

    @cache
    def new_geometry(z, l, u, cut):
        if (z, l, u) != POS:
            return geometry(z, l, u, cut)
        assert cut == "555T"
        return SHAPE, {m: core.up(pure(m)) for m in core.domain(cut)[3][1]}

    def new_grid(z, l, u):
        if (z, l, u) == POS:
            return grid(3, 1, 0)
        return grid(z, l, u)

    def new_profile(shape):
        if shape == SHAPE:
            return PROFILE
        return profile(shape)

    core.geometry = new_geometry
    core.grid = new_grid
    core.refined_profile = new_profile
    # The fast and signed paths import the histogram in different modules.
    # Preserve the ordinary call for every unmarked shape.
    sieve.histogram = _histogram(sieve.histogram)
    confirm.histogram = _histogram(confirm.histogram)
    if "all270.signed" in sys.modules:
        from all270 import signed

        signed.histogram = _histogram(signed.histogram)
