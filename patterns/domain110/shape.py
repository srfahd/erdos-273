def domain(rows):
    def keep(x):
        z = x % 3
        k = x % 256 // 4
        y = x % 243 // 3
        if x % 2:
            return x % 4 == 3 and x % 9 == 8 and x % 243 // 9 < 18
        s = x // 2 % 2
        if s:
            if k % 4 == 0:
                return False
            k = k - 1 - k // 4
        if z in (1, 2):
            return k < (47 if s else 64)
        return y < 77 and k < (38 if s else (60 if y < 50 else 28))

    return rows.Domain([x for x in range(62208) if keep(x)], 8, 5)


def labels(rows):
    g = rows.enumerate_labels()
    for m in (36, 72, 108, 96, 162, 192, 256, 486, 768):
        del g[0][0][m]
    return g


def original_prices(rows, Check, g, X, B):
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}
    A = rows.Domain(
        [u for u in range(432) if all(u % m != v for m, v in head.items())], 4, 3
    )
    X.V = Check(A, g).V
    for side, part in enumerate(B):
        part.V = Check(rows.Domain([u for u in A if u // 2 % 2 == side], 4, 3), g).V
