# Locating 198 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 250](../left250T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 270 lies in $R_0$, the class at 198 occurs in $R_1$ and has a private point.**

## Proof

Use [the placement of 330](../left330T/README.md). Suppose 198 is absent or outside $R_1$, using a nominal even address if absent. In transformed coordinates this excludes residue 4 modulo 6 at 198. Require residue 4 modulo 6 at 330.

Keep [the same physical comparison and normalizations](../left330T/README.md#proof) with the nine choices of the quarter $r=0,1,3$ of 88 and the region and half $vh=00,10,11$ of 420. Leave the quarter of 280 free. Place 270 on ninth zero of region 0.

* For `e` use only the mixed prices at 330.
* For `h` also mark 330 at 11 in region 1.
* For `0-00` and `0-11` keep that mark and split according to 378. In `p` require 378 absent or outside $R_1$, excluding transformed residue 4 modulo 6. In `k`, `a` and `b` require this residue and add one to $7b$ on the ninth of 378 in region 1.
* In `0-00` with 378 in $R_1$, distinguish transformed residue 0 modulo 8 at 112 (`a`) from all other residues (`b`), allowing absence in `b`. This distinction constrains only the mixed prices. In `0-11` with 378 in $R_1$, use `k` without prescribing 112.

The [joint bound](../halves02/README.md#one-pair-and-additional-marks) applies with $7b+n\le6$. Where 378 is counted physically in region 1, any mark for 420 in that region lies on the half opposite 28. No other physical contribution varies within a third there. Use the maximum high and pure coefficients and minimum intersection savings over ninths 0, 1, 2 of 378, as in [the ninth comparison](../right270T/README.md#proof). The sorted bands at 5 are independent of this choice. The audit checks all nine ninths.

Retain the full intersection saving as well as the [singleton excess of 48](../left330T/README.md#proof). All twelve margins are positive. For example, in `0-00-b` the excess alone gives a negative floor of $-2685070491$, while including the intersections gives $1832534289$ in units of $10^{-15}$ in both arithmetic modes.

For privacy apply [the deletion argument](../right270T/README.md#proof) at 198. Removing a redundant class of type 11 can only enlarge the grid to be covered in region 1. Its witnesses still occupy all four quarters. Region 0 is unchanged. The resulting absence is impossible by these comparisons.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,159 regional tests including 310 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3-10-e` and is 1556700867 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 377,664 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
