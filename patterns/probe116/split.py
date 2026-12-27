"""Restrict a single 5-marker (40) to the two wide rows in region 0."""


def profile(rows, pair, side):
    A, B, *_ = map(max, zip(*pair.labels.values()))
    assert 2**A * 3**B == pair.area
    sx, sy = 2 ** (A - 5), 3 ** (B - 2)
    width = {1: (5, 1), 2: (13, 9)}[side]
    chunks = [[], []]
    for x0, x1 in rows.ranges(2, A, 1):
        for y0, y1 in rows.ranges(3, B):
            for i, (l, r) in enumerate(((0, 2 * sy), (2 * sy, 3 * sy))):
                chunks[i].append(
                    max(0, min(x1, sx * width[i]) - x0)
                    * max(0, min(y1, r) - max(y0, l))
                )
    assert tuple(sum(ij) for ij in zip(*chunks)) == tuple(pair.f[0])
    return chunks
