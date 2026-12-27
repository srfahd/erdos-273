"""Cross-check by omitting 40 on the narrow rows rather than changing a depth."""

from copy import deepcopy
import check


class Delete:
    def __init__(self, U, g, p, s):
        self.wide = check.Pair(U, g, p)
        self.labels = self.wide.labels
        h = deepcopy(g)
        del h[1][0][40]
        self.narrow = check.Pair(U, h, p)
        assert self.narrow.labels == {k: v for k, v in self.labels.items() if k != 40}
        assert self.narrow.f == self.wide.f
        # Construct the compressed narrow strip by enumerating the actual
        # columns of width W in the last row group, then grouping by ranks.
        A, B, *_ = map(max, zip(*self.labels.values()))
        W = sum(u % 6 == 0 and u % 9 == 6 for u in U)
        assert W == (3 if s == 1 else 27)
        W = W // 3 * 2 ** (A - 5)
        height = 3 ** (B - 2)
        strip = [0] * len(self.wide.f[0])
        for a, (l, r) in enumerate(check.rows.ranges(2, A, 1)):
            strip[a * (B + 1) + 1] = height * max(0, min(r, W) - l)
        self.narrow.f = (strip, *self.narrow.f[1:])
        self.wide.f = ([x - y for x, y in zip(self.wide.f[0], strip)], *self.wide.f[1:])
        assert min(self.wide.f[0]) >= 0

    def prices(self, z, delta, target, order):
        a = self.wide.prices(z, delta, target, order)
        if z != 0:
            return a
        b = self.narrow.prices(z, delta, target, [m for m in order if m != 40])
        return {m: a[m] + b.get(m, 0) for m in a}


if __name__ == "__main__":
    check.Split = Delete
    check.run()
