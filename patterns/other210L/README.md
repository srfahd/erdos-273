# Binary comparisons in the other 34 geometries when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42. Suppose 210 lies in $R_0$. Outside [the excluded geometry `555T`](../last270/README.md#elimination-of-the-branch), **the only possibilities left by this comparison and the joint ninths comparison are `333T`, `333D`, `555D` and `335T`, all with 270 in $R_0$ and all with 40, 60 and 100 differing from 28 modulo 4.**

## Division into cases

By [the placement of 270](../chain462L/README.md) it is in one of the two regions. Use the same positions and [binary orientations](../end270L/README.md#proof) as for `555T`. Denote the three bits of 40, 60 and 100 by `shp`. Use the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, with the same pure deletions and restrictions on the remaining labels as in the [row calculation](../more198Z/README.md#row-deletions-and-compression). Drop `555T` here.

* For all seven orientations other than `111`, and all 34 geometries, the files `Jshp` charge 270 on either large region, taking the larger total price over its possible addresses. Omit its additional physical discount everywhere.
* In orientation `111` use the same rule for all but seven geometries. In these seven the [joint ninths comparison](../other270/README.md) already excludes 270 in region 1.
* For three of the seven, `330`, `550` and `553T`, use `0111`. Charge 270 in region 0 and retain its physical length on ninth zero there. This is independent of the third of 126 and the ninth of 378 in region 1.

These are $34\cdot7+27+3=268$ comparisons. In all cases omit the additional discounts from 88, 112, 198 and 396. Keep their usual mixed prices. Use the [bound on digits outside the common digit](../end270L/README.md#proof) throughout, including for `111`.

## Deletions

In each large region let $d$ be the number of deleted rows out of 81, at most four. Each retained row has full binary width. Sort the binary weights as in [the ninth comparison](../ninth555T/README.md#compression-and-verification). In a fixed binary band let $v_1\le\cdots\le v_9$ be the nine values, each repeated nine times before deletion. For the high factors take $v_9$ inside and the following upper bound outside.

$$
\frac{9\sum_{i=1}^6 v_i-dv_1}{54-d}.
$$

Indeed after keeping the top 27 of the surviving entries, the bottom $54-d$ have sum bounded by that of the largest $54-d$ among the original bottom 54. The total is thus bounded even if the inner weights are unequal. For the pure terms use the maximum when 9 divides the modulus. Otherwise use the mean with $d$ copies of the minimum removed from the original 81. For the mixed discount at 5 take the minimum inside and the mean of the largest 54 entries with $d$ copies of the maximum removed outside. These are lower bounds on the discount by the reversed argument. In the [physical intersection saving](../pair555T/product.md), subtract $d$ times the largest row saving from the full sum before minimization over the ninth of 378. This does not assume the same deleted rows are extremal for distinct bounds.

The long and short rows of each small region use the ordinary compressed profiles, without extra physical discounts. All prices and test masses use the actual geometry.

## Verification

The [independent audit](audit.txt) enumerates 2,048 raw geometry assignments and their binary positions and choices of region for 270. Out of 131,072 nominal choices, these files handle 130,716. The other 356 consist of 64 in `555T`, 276 in the seven comparisons for 270 in region 1 and 16 for 270 in region 0. The audit checks the allowed residues for 146,446 label occurrences and recomputes 718 distinct regional comparisons of physical factors. Over 13,269 regional tests the minimum normalized floors are **71665848** in the [fast run](fast.txt) and **71665849** in the [signed run](signed.txt), in units of $10^{-15}$. All are positive, proving the exclusions.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" 3 "--$mode" | diff -u "$mode.txt" -
done
~~~
