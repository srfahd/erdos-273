def patch(rows):
    import joint_exact
    from collections import Counter

    def profiles(U, A, B):
        I, J, grid = rows.geom(U)
        assert A >= I and B >= J
        nx, ny = 2**A, 3**B
        sx, sy = nx // 2**I, ny // 3**J
        cnt = Counter((x % 2, x % (3**J)) for x in U)
        res = []
        for z in range(6):
            s, j = divmod(z, 3)
            widths = sorted([cnt[s, y] for y in range(j, 3**J, 3)], reverse=True)
            v = []
            for x0, x1 in rows.ranges(2, A, 1):
                for y0, y1 in rows.ranges(3, B):
                    v.append(
                        sum(
                            max(0, min(x1, w * sx) - x0)
                            * max(0, min(y1, (l + 1) * sy) - max(y0, l * sy))
                            for l, w in enumerate(widths)
                        )
                    )
            assert sum(v) == sum(widths) * nx * ny // grid
            res.append(tuple(v))
        return tuple(res)

    rows.profiles = joint_exact.profiles = profiles
