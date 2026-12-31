# The quarters of 88 and 40 when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 396](../nextX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The residues of 88 and 40 differ modulo 8.**

## The eighteen comparisons

Suppose these residues agree. Use the normalization in [the proof at 396](../nextX/README.md). Then 88 is in quarter 1 and 112 on eighth 0. Keep the [fourteen restrictions](../supportX60V/signed.txt) and those on 280, 420 and 462. The classes at 198 and 396 are in $R_1$. We allow either small region for 270 and use only the original support table at 540. The further restrictions A and C of that proof can be dropped.

Take the third of 126 to be 0 in $R_1$. For each of the eighteen tags `1XL0hyw`, the half $h=0,1$ of 396 gives its transformed residue $2h$ modulo 4. The thirds $y,w=0,1,2$ give the transformed residues $1+3y,1+3w$ of 198 and 396 modulo 9. Use the specified half of 396 and the region of both classes for price maxima. The other price restrictions are unchanged.

Use the [same individual lengths and marks](../loc198X/README.md#proof). Add one individual count at 11 in third $y$ for 198 and one more in half $h$ on third $w$ for 396. Keep the rectangle of 462, the common mark of 70 and 210 and the mark of 330. Include the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) in $R_1$ with these counts. There the individual length at 5 is at most 448 thousandths, the count at 7 is at most four before the two grouped targets and the count at 11 is at most five before the mark of 330. The saving is subtracted on the full physical list before compression. In $R_0$ retain the [clipped prices in quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0).

### When the thirds differ

If $y=w$, use the ordinary mixed comparison with the grouped pair 70 and 210 in $R_1$. If $y\ne w$, change the mixed prices only in tests wholly within half $h$ of $R_1$. Both classes cover the full binary width of such a test on their respective thirds. Apply [the union of disjoint ternary supports](../union198T/README.md#combining-disjoint-ternary-supports) before forming the mixed prefixes. The union gives one indicator for a single requirement at 11 on two thirds. Its digit can depend on the fibre. The physical restrictions and their intersection saving are unchanged. Assign the mixed price to the compulsory 198, placing 396 last at price zero.

In this region 270 has no contribution. All prescribed lengths at 5 are constant along the ternary direction at fixed binary position, so both sorted bands at 5 coincide. All other compressed indicators are constant on the outer two thirds at fixed binary rank. The union occupies the entire inner third and half of that outer strip. For **each prefix**, its integral is the arithmetic mean of the two integrals using ternary depths 2 and 1 for the indicator at 198, with its binary depth 1 unchanged. This also holds for every successive difference. We round both lists upwards and then round their mean upwards.

### Margins

The [four lists](weights.gz) distinguish the half of 396 and whether the thirds agree. Each of the eighteen comparisons uses the actual pair of thirds, with the integrated saving rounded down separately. In all six cases of equal thirds the base lower bound alone is negative. With the saving, every margin is positive. The minimum normalized lower bound is 5056935280 in units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic. This proves the claim.

## Verification

The [verifier](check.py) uses 3,870 regional tests with multiplicity. The [audit](audit.py) checks [566,496 projected addresses and 71,118 physical cells](audit.txt) and integrates the intersection saving on its three intervals. The [price review](review.py) checks [18,095 combined prices and 15,510 clipped prices](review.txt) directly. Each upward discrepancy is one unit in the price scale.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
