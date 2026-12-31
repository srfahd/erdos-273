# Locating 420 when 396 is on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the exclusion of quarter 0](../end0CQ/README.md#quarter-0-is-impossible), with word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. Write $R_0,R_1$ for these two progressions and $H$ for the half of 28. Suppose 396 lies on $H$.

**The class at 420 lies in $R_0$ on $H$.**

## Proof

Use [the eight positions](../end0CQ/check.txt) after [quarter 0 has been excluded](../end0CQ/README.md#quarter-0-is-impossible). Requiring the half of 396 to be $H$ leaves `3CL01010`, `3CL02020`, `3DL01010` and `3FL01010`. By [the location of 420](../even420V/README.md) it occurs in one of the two progressions. Suppose it lies in $R_1$.

Write $x=2t$ on the large parity in transformed coordinates. By [the position of 352](../third352DV/README.md), its sixteenth $t\bmod16$ lies in quarter 3 of 88. Interchange the sibling eighths 3 and 7 if necessary and then the sibling sixteenths in eighth 3 to put it on sixteenth 3. This preserves eighth 0 of 112 and all other fixed positions, carrying all finer descendants along. No eighth of 336 or 400 is fixed.

Append the half $h=0,1$ of 420 to each tag. Use [the physical comparison with 180](../right240Q/README.md#physical-counts-and-prices) in $R_0$. The representatives for the two or three additions on $H$ still work since all new conditions there involve only the binary coordinate. At 240 use [membership in the progression of 30](../right3240Q/README.md#combined-replay) with no individual mark.

* Require $x\equiv6\bmod16$ in the price for 352. Add its individual condition at 11 in both progressions on $t\equiv3\bmod16$. The count stays at most six. Omit 352 from the [296 additional deductions](../all296DV/README.md).
* Require $x\equiv4+6h\bmod12$ at 420. In the high and pure terms of $R_1$ use 420 on half $h$ as [one additional event at 7](../half420Q/README.md#proof) after the grouped pair 70 and 210, without lift shortening. Retain the mark of 330, the rectangle of 462 and the mixed intersection calculation with the current counts. The ordinary mixed prices of 352 and 420 and the ordinary increment of 420 remain in force.

No ternary union or correction for overlapping thirds is used. All eight comparisons are positive. Thus 420 lies in $R_0$, necessarily on $H$ by [the half theorem](../quarter420DV/README.md).

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz), one for each group C or D/F and each half of 420. It recomputes 1,428 regional tests per mode. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The minimum floor at `3DL010100` is 820976095 in [fast mode](fast.txt) and 820976096 in [signed mode](signed.txt).

The [audit](audit.py) checks [96 placements, 251,776 projected addresses and 16,920 cells](audit.txt) as well as the deductions. The [price review](review.py) checks [7,755 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
