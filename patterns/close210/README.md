# Locating 210 in the progression of 42

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6.

**The class at 210 must belong to $R_1$. Both 70 and 210 have private points there.** In particular neither residue agrees with that of 42 modulo 7. The two residues differ modulo 70, and both differ from that of 10 modulo 10.

The [location table](../locate210/README.md) already forces an odd class at 210 with a private point. The [placement of 150](../close150/README.md) excludes `P`. Of the three other cases only `F0` permits 210 in $R_0$. The computation below excludes `F0`.

To prove the assertion about 70, work in the original coordinates. If it has no private point in $R_1$, its private points can only be in $R_0$, since 6 covers the other odd progression. Put 70 over the old 210 and put 210 over the intersection of the old 70 with $R_0$. This is a class modulo 210 by the Chinese remainder theorem. The new 70 covers all points of the old 210, including any points shared with the old 70. All other points of the old 70 outside $R_0$ are covered by unchanged classes. This gives another cover with 210 in $R_0$, preserving the frame and 88, a contradiction. Each claimed difference of residues now follows by testing these private points. In particular within $R_1$ any agreement modulo 7 with 42 gives agreement modulo 42.

## Exhaustion

In `F0` the [preceding quarter calculation](../close150/README.md#exhaustion) changes as follows. Keep 150 and 210 in region 0, and 100 and 250 on the large parity. Keep 126 in region 1. Leave 198, 330, 378 and 396 free. In addition to the earlier grids include all `B` geometries, where 96 cannot be in the small region opposite the first digit. There are 2,048 tuples on 35 grids.

Use the same digits $s,h,p$ for the quarter of 40 and the halves of 60 and 100. For `101` and `111` distinguish three cases for 270. A final 0 or 1 places it in that large region, while 3 allows either small region, including nominal placement for absence. For the other six orientations the last digit 2 allows all four destinations. Thus $2048\cdot8\cdot4=65536$ extensions are covered by $35\cdot12=420$ certificates.

## Prices and verification

In the [price formulas](../close150/README.md#prices) count the 40 thousandths from 150 in region 0 instead of 1. The ordinary length becomes

```math
 A_q=208+240[z=0]+200[q=s]+200[z=0,\ q\equiv h\bmod2]+40[q\equiv p\bmod2].
```

Keep the extra 200 on $n-72$ rows only when the last digit is 0 or 1 and equals the region. The excess in quarter 1 of `1110` is now 88 thousandths on those rows. This is the only nonzero excess. In particular `1010` puts 60 and 40 in opposite halves. All destinations are maximized using a single residue per label after combining the tests.

The [integer calculation](replay.txt) and the [independent rank calculation](confirm.txt) give minima 722226418 and 722226419 at scale $10^{15}$ in `555T-1010`. The [audit](audit.txt) covers 25,256 tests and 8,417 distinct discount calculations.

Use the [external inputs](../choice389/README.md#replay) and the optional accelerators as for [the preceding comparison](../close150/README.md#verification).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~

## Trying the same certificates in F1

Keep the 420 comparisons fixed and change only the destination of 210 to region 1. Its binary valuation is one, so it meets every binary test of its new region. This is the only change in cost in these comparisons. The [diagnostic](transfer.py) adds the floor of the normalized saving to the floor of the original margin, in units of $10^{-15}$. The sum is within two units of the margin computed with the same rounded prices. All 420 [results](transfer.txt) are negative, ranging from $-937980643516$ to $-236208970166$. This rules out direct reuse with these prices. It gives no conclusion about other weights or actual covers.

The [whole-region obstruction](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving) for `555T` also has 210 in region 1, as checked by [both evaluations of the point](../quarters1103/barrier.py). It applies to the specific whole-region tests there.

~~~sh
python3 -Bu transfer.py "$NOTE25" "$UPDATE" 2
~~~
