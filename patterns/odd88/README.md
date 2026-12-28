# When 60 lies in the progression of 42

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

For the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem), write $R_0,R_1$ for the distinct progressions of 30 and 42 [modulo 6](../agree/README.md). **If 60 lies in $R_1$, the class at 66 is odd and has a private point.** If 66 is absent or even, 60 must lie in $R_0$ and [88 is odd with a private point](../even66/README.md). In this last case [22 has a private point in each large progression](../loss0100/README.md).

The [case of even or missing 88](../even66/README.md) already excludes `0101303` and `0101503`. We exclude `0101300` and `0101500` here. These are precisely the other possibilities with 60 in $R_1$ and 66 even or absent. A redundant 66 could be deleted, preserving the placement of 60. This proves the theorem. The word `0101000` still allows 66 in $R_0$ when 60 lies in $R_1$.

## Comparison

Use the [same 35 geometries and discount formula for 60 in region 1](../even66/README.md#proof-of-exclusion). On the transformed grid charge 10, 22, 28, 40, 70 and **88 on both large regions**. Charge 30 in region 0, and 42 and 60 in region 1. The prefix of a filename gives the small region for 66, with `J` denoting a common comparison for both destinations. There are 16 common comparisons and 19 pairs of separate files. The maxima in each test combination retain the same address for any one label across all the tests.

The [first replay](replay.txt) covers 4,096 tuples by 128 comparisons with 3,898 regional tests. Both it and the [independent calculation](confirm.txt) give a least normalized lower bound of $1217896811/10^{15}$ at `5-555T`.

## Reproduction

Use the [same external inputs](../choice389/README.md#replay) and run here. The first command accepts `--fast` after the worker count. The last line is an optional search using the [numerical dependencies](../priorities/README.md#replay).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 5
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new-odd88 --odd88 5-555T J-LSX
~~~
