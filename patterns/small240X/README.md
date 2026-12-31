# Four placements under a small or absent 240

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class of 150 lies in the progression $R_0$ of 30 modulo 6 and the class of 210 lies in the progression $R_1$ of 42. Suppose 240 has even residue or is absent. Write $H$ for the half of 28.

**The classes at 198, 336, 378 and 462 occur in $R_1$ and have private points. The class at 336 lies on $H$.**

## Reductions

The common digit at 70 and 210 is that of 60. The [small 250 comparison](../small250V/README.md) requires 250 to have odd residue in this case. Likewise [the comparison with even 112](../even112DV/README.md) and [the half restriction](../half112DV/README.md) require 112 to occur on $H$. By [the large 250 comparison in case X](../parity60V/README.md), 270 occurs with odd residue and is outside the classes covered in full by 6, 10 and 30. The [location theorem for 330](../odd330X/README.md) places it in $R_1$.

Use the sixteen four-character prefixes of the [same comparison](../odd330X/README.md#proof). They record the quarter of 88, case B, C, D or F at 270, the large parity at 250 and the eighth of 112. Impose even transformed parity at 280 and the set of transformed residues $0,4,10$ modulo 12 at 420. Require odd transformed parity at 240, with absence included by nonnegativity. All individual counts, singleton credits and clipped prices in $R_0$ are unchanged.

## Two stages

In stage A take the [mark for 330](../exterior60V/README.md#two-steps) at 11 in the high and pure terms throughout $R_1$. This uses the [same extension to 648 thousandths](../even112DV/README.md#six-simultaneous-requirements). Keep the grouped marks at 7 for 70 and 210.

Use the [simultaneous inequality](../fiveFV/README.md#one-inequality) to force transformed residue 4 modulo 6 at each of 198, 378 and 462. For quarters 1 and 3 of 88 include the requirement of residue 4 modulo 12 at 336, except in `3BL0` and `3CL0`. For each requirement take the difference between the maximum price and the maximum over violations, including absence since all prices checked are nonnegative. At least one violation would improve the bound by at least the minimum of the listed differences. The resulting margins are positive.

In stage B use those ten prefixes with 336 still unrestricted. Enforce the three conclusions at 198, 378 and 462 in the price maxima. Keep 198 and 378 unmarked. Add the [rectangle at 462](../restore112DV/README.md#three-comparisons) for the high and pure terms in $R_1$, using the ordinary domains of stage S there. Require residue 4 modulo 12 at 336 by testing the complementary addresses, now with just one difference column. Again the margins are positive. Removing any redundant one of the four classes would preserve the original hypotheses and contradict these requirements.

## Verification

The [verifier](check.py) uses [thirteen integer lists](weights.gz) in 26 comparisons with 3,806 regional tests per mode. Reuse each B list for C and each D list for F with the appropriate physical counts and prices. Normalize the base, credit and each difference separately by total regional weight, rounding down in units of $10^{-15}$. Add the minimum difference to the base and credit. The smallest final floor is 270114511 in `3DL0A`, in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [818,272 projected addresses and 69,156 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [the individual prices on 238 clipped tests](review.txt).

With [the external inputs and evaluators](../even420V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
