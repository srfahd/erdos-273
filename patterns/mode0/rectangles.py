def odd(mask):
    return 32 - (mask >= 64), 27 - (mask // 16 % 4 == 3)


def shape(mask):
    assert 0 <= mask < 128 and (mask < 64 or mask % 16 < 8)
    code, mask = divmod(mask, 16)
    u, v, w, t = ((mask >> i) & 1 for i in range(4))
    if code & 4:
        t = 2
    # half of 96, 108, 192, 256
    W = (
        (64 - (t == 0), 64 - (t == 0) - 4 * (w == 0), 64 - (t == 0) - 8 * (u == 0)),
        (48 - (t == 1), 48 - (t == 1) - 4 * (w == 1), 48 - (t == 1) - 8 * (u == 1)),
    )
    # The location of 486 is region 2, 0, 1, or odd.
    z = (2, 0, 1, 5)[code % 4]
    H = tuple(
        (81 - (z == 0), 78 - (z == 1), 81 - (z == 2) - 9 * (v == s)) for s in (0, 1)
    )
    return W, H


def domain(mask, rows):
    W, H = shape(mask)

    w, h = odd(mask)

    def keep(x):
        z = x % 3
        if x % 2:
            return x % 8 == 7 and x % 256 // 8 < w and x % 9 == 8 and x % 243 // 9 < h
        s = x // 2 % 2
        k = x % 256 // 4
        if s:
            if k % 4 == 0:
                return False
            k = k - 1 - k // 4
        return k < W[s][z] and x % 243 // 3 < H[s][z]

    return rows.Domain([x for x in range(62208) if keep(x)], 8, 5)


def bound(mask, rows, g, X, halves):
    W, H = shape(mask)
    F = rows.F

    def rect(w, h, a, b):
        return min(F(1), F(w * 2**a, 256)) * min(F(1), F(h * 3**b, 243))

    for m, (a, b, *_) in g[0][0].items():
        assert m == 2**a * 3**b
        for s, B in enumerate(halves + [X]):
            prices = []
            for z in range(3):
                values = [
                    rect(W[d][z], H[d][z], a, b) for d in ((s,) if s < 2 else (0, 1))
                ]
                prices.append(rows.up((max(values) if a > 1 else sum(values)) / m))
            prices.extend([0, 0, rows.up(rect(*odd(mask), a, b) / m)])
            assert all(x >= y for x, y in zip(prices, B.V[m]))
            B.V[m] = tuple(prices)
