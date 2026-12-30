# The digit of 270 when 88 lies in the quarter of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding two possible digits](../row270T/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `111`, the witness sets are `023` and `0123`, and 270 lies in the progression $R_1$ of 42.

**If 88 and 40 agree modulo 8, then 270 and 30 agree modulo 5.**

## Proof

By [the two-digit restriction](../row270T/README.md), it suffices to exclude agreement of 270 and 100 modulo 5. Suppose they agree. Use the same physical counts, supports and marks as in [the repeated row argument](../row270T/README.md#proof) with quarter 1 of 88. In addition require [336 and 462 in region 1](../alsoRightT/README.md) in the mixed prices.

On the ninth of 270 in region 1, each odd eighth contains both the row of 270 and the lift of 100 inside that row. Thus on exactly those fibres we can delete the lift when constructing the physical measure. This replaces the repeated row adjustment in the earlier proof. There is no adjustment for the row of 40.

The compulsory singleton length $a$ before the adjustment is $648/1000$ in quarter 1 and $448/1000$ in quarter 3. Use $a'=a-1/25$ for all physical bounds and add the credit
```math
h_5(a)-h_5(a'),\qquad h_5(x)=\gamma_5(x-\delta_5)_+.
```
Indeed, the singleton length $A$ of the full physical list decreases by $1/25$, the pair widths can only decrease and the loss saved is at least the displayed difference by convexity. This is [the same argument](../row270T/README.md#counting-the-duplicated-row-once) with one lift in place of one row. Retain the original mixed prices on prefixes.

Use the same [simultaneous comparison over the ninths](../half280T/README.md#simultaneous-ninths) of 270 and 378. The positive margin excludes the proposed agreement.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 95 regional tests including 19 grouped tests. The floor in units of $10^{-15}$ is 6363545207 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 31,472 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the singleton credit.

Use the [same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
