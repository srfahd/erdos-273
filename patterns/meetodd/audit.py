"""Recompute the region prices after deleting the specified label from the list."""

import check
from copy import deepcopy


class OmitPrice(check.prev.Pair):
    def __init__(self, U, g, p, m, r):
        super().__init__(U, g, p)
        self.m, self.region = m, r
        smaller = deepcopy(g)
        index = 2 if m == 28 else 1
        del smaller[index][0][m]
        self.short = check.prev.Pair(U, smaller, p)
        assert self.short.labels.keys() == self.labels.keys() - {m}
        assert self.short.powers == self.powers and self.short.area == self.area
        assert self.short.f == self.f

    def prices(self, z, delta, target, order):
        if z != self.region:
            return super().prices(z, delta, target, order)
        self.short.events.clear()
        self.short.f = self.f
        v = self.short.prices(z, delta, target, [n for n in order if n != self.m])
        v[self.m] = 0
        return v


if __name__ == "__main__":
    check.FinalPrice = OmitPrice
    check.run()
