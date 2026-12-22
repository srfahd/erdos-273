"""Recompute the discount using fixed period 5040 and direct charge sums."""

from fractions import Fraction
from heapq import nlargest

import replay
from degree.check import LIMIT, PRICE, TARGET, run


def penalty(weights):
    threshold = Fraction(1, 400000)
    flat = -((-replay.H * LIMIT * threshold) // 1)
    tables = []
    for divisor, raw in weights.items():
        q = replay.L // divisor
        # Round each contribution separately instead of grouping the sum.
        values = nlargest(LIMIT, raw)
        threshold_units = PRICE // 400000
        table = []
        for k in range(q + 1):
            subtotal = 0
            for w in values:
                num = k * w - threshold_units * q
                if num <= 0:
                    break
                subtotal += -((-num * replay.H) // (PRICE * q))
            table.append(subtotal)
        if table[-1]:
            tables.append((replay.cols(divisor), table))

    def charge(U):
        result = flat
        outside = ((1 << replay.L) - 1) ^ U
        for parts, row in tables:
            k = max((part & outside).bit_count() for part in parts)
            result += row[k]
        return result

    return charge


if __name__ == "__main__":
    weights, values = run()
    replay.check(values, TARGET, penalty(weights))
