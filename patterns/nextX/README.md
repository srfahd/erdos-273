# Locating 396 when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the placement of 198](../loc198X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let 150 lie in the progression of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 270 has even residue.

**Both 198 and 396 lie in $R_1$ and have private points there. Their residues differ modulo 198.** In transformed coordinates, if 88 is in the quarter of 40, then **270 lies in region 5 and 540 lies outside region 3**.

## Reductions

Use [the placement of 198 in region 1](../loc198X/README.md) with its normalization, [fourteen restrictions](../supportX60V/signed.txt) and the additional restrictions on 280, 420 and 462. In particular 270 lies in region 3 or 5. All of 270, 396 and 540 have [private points](../supportX60V/README.md). Every private point on the small parity has [transformed residue 3 modulo 4](../gridDV/README.md#the-small-parity).

The support table allows residues $0,3,4,5,9,10,11$ modulo 12 for 396. The two small regions require 3 modulo 4, excluding addresses 5 and 9 modulo 12. The two addresses 4 and 10 give $R_1$. This leaves exactly three alternatives to exclude.

Write $q$ for the quarter of 88 and $i$ for the eighth of 112. By [the large-side symmetries](../markX60V/README.md#proof) the pairs $(q,i)$ are $(0,0),(0,2),(1,0),(3,0)$. They preserve the quarter of 40, numbered 1. In region 1 the third containing 126 has index 0. Take the third $y$ occupied by 198 to be 0, 1 or 2. A tag has form `qXLiky`, with $k$ given by this table.

| $k$ | Pair | Label | Region tested | Transformed address | Regional tests | Smallest fast floor |
|---|---|---:|---:|---|---:|---:|
| D | All | 396 | 0 | 0 modulo 12 | 1,113 | 8912009886 |
| E | All | 396 | 3 | 3 modulo 12 | 1,224 | 4489194199 |
| F | All | 396 | 5 | 11 modulo 12 | 1,032 | 5291287797 |
| A | $(1,0)$ | 270 | 3 | 3 modulo 6 | 402 | 6285952013 |
| C | $(1,0)$ | 540 | 3 | 3 modulo 12 | 477 | 10607282034 |

## Comparison

In each case restrict the address of the indicated label and keep the other labels free within their known restrictions. In the [comparison for 198](../loc198X/README.md#proof), replace the contrary assumption on 198 by its established placement in $R_1$. There it contributes one compulsory individual count at 11 in third $y$, since $198=2\cdot9\cdot11$. The price maximum for 198 retains every address in $R_1$. Count 112 on eighth $i$, leaving 280, 336, 378 and 420 without physical marks. Use the marks of 330 and 462 in $R_1$ as before. In particular the individual count at 7 is at most four before the two grouped targets, and the count at 11 has room for 462. The same clipping applies in quarter 1 of region 0. Use the ordinary prices on all of region 5 without shortening any mixed support.

All 42 comparisons give strictly positive margins. This excludes every entry of the table. The classes at 198 and 396 cannot agree modulo 198 since 396 would have no private point.

There is also a direct check on C using A. If 540 were in region 3, put 270 on the projection of that class modulo 270. Put 540 on the old class of 270 restricted to transformed residue 3 modulo 4. This is a single class since $\operatorname{lcm}(270,4)=540$. It covers all free points of the old class of 270 on the small parity, while the new 270 covers the whole old 540. The frame, geometry, orientation, placements of 150 and 210 and quarter of 88 are unchanged. The new 270 still has even original residue but is now in region 3, contrary to A.

## Verification

The [verifier](check.py) uses [fourteen integer lists](weights.gz), each applied to all three thirds of 198. There are 4,248 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `1XL0E0` and is 4489194199 in [fast mode](fast.txt) and 4489194200 in [signed mode](signed.txt). The [audit](audit.py) checks [1,321,824 address projections and 90,666 physical cells](audit.txt). The [price check](review.py) integrates [25,850 prices](review.txt) over 50 distinct clipped tests. The [direct check](direct.py) covers [10,800 possible exchanges](direct.txt) in original coordinates over the twelve frames, all 64 initial binary placements and 12,096 physical cells before sorting.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B direct.py | diff -u direct.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
