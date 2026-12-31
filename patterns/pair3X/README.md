# Separating 270 and 540 in the first small region

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 396](../nextX/README.md#conditional-theorem). Work in word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 270 has even residue.

**The classes at 270 and 540 cannot both lie in transformed region 3.**

## Two alternatives for 180

Assume both classes are there. Each has a private point by the [support theorem](../supportX60V/README.md). Their transformed residues must be 3 modulo 6 for 270 and 3 modulo 12 for 540, since all [free points on the small parity](../gridDV/README.md#the-small-parity) are 3 modulo 4.

Use [the placement of 198 and 396](../nextX/README.md) with its normalization, address restrictions and individual counts. In particular both classes lie in region 1. Since 270 is assumed in region 3, case A of that proof already excludes quarter 1 of 88. Take the quarter and eighth of 88 and 112 to be $(0,0),(0,2)$ or $(3,0)$. As before the third $y$ of 198 in region 1 ranges over 0, 1 and 2, with 126 on third 0. Keep the mark of 198 at 11 in that third. Charge 396 in region 1 without a physical mark. No restrictions on the two small-region tests beyond the ordinary and weighted domains of the preceding comparison are needed.

Let $H$ be the half of 28. Split each pair into two comparisons according to the position of 180.

* In O the class at 180 is outside $R_0\cap H$, so its transformed address differs from 0 modulo 12. Use the same physical counts as before.
* In H its transformed address is 0 modulo 12. Put 180 on third 0 of region 0, carrying the finer ternary digits along. No other prescribed address in this region uses a ternary digit beyond the region, and the normalization is independent of the thirds in region 1. Add 200 thousandths to the individual length at 5 on this third and half. The length there increases from 448 to 648 thousandths. Both lengths use the ordinary unsaturated comparison with the single mark of 70. Keep the full mixed price of 180 and use no deletion credit.

The [clipped prices](../small280V/README.md#clipping-on-quarter-1-of-region-0) in quarter 1 of region 0 are unaffected, since that quarter is outside $H$. Region 1 retains the [marks of 330 and 462](../loc198X/README.md#proof) with the grouped pair 70 and 210. No hypothesis about agreement between the two small classes at 5 or modulo 27 enters either comparison.

In each tag `qXLiky` take the list indexed by the first five characters, with `k` denoting O or H. All eighteen margins are positive. The minimum normalized floor is 627185210 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) and 2,823 regional tests counting multiplicity. The [audit](audit.py) checks [566,496 address projections and 55,458 cells](audit.txt). The [price review](review.py) checks [13,442 prices on 26 distinct clipped tests](review.txt) by direct integration.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory after reproducing the support table.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
