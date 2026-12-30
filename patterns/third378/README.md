# Locating 378 from the two sets of quarters 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the sets $A,B$ of [witnessing quarters](../sixQuarters/README.md#conditional-theorem) are both `012`. This means neither set contains quarter 3, since their sizes sum to at least six.

**The class at 378 occurs in $R_1$.** Its ninth of $R_1$ may or may not be contained in the third of 126. No assumption on the digits of 70 and 210 at 5 or the locations of 280 and 420 is needed.

## Proof

Suppose 378 is absent or outside $R_1$. Allow a nominal small destination if absent. In [transformed coordinates](../routes389/README.md#proof) this forbids residue 4 modulo 6, with the other residues allowed in the mixed comparison. Require 150 at 0 and both 210 and [126](../force126T/README.md) at 4 modulo 6.

Use the [shortening on the two progressions](../powerPair/README.md#proof) with the same physical lengths, ordinary mixed prices, and binary rank-one averages. In particular retain the column of 126 on the first third of region 1. This is the same comparison with only one change to the tested exclusion. Instead of requiring one of 250, 270, 280 or 420 to be small, leave all four free and place 378 outside region 1. The proof does not use any of the four parity conclusions. All prices of 378 are combined before maximizing over its allowed residues modulo 18. Both comparisons give positive margins, contradicting coverage.

This argument also forbids local lists covering the two progressions under these support and multiplicity conditions. It does not show that 378 has a private point simply by deleting it. A redundant column might still help save the cell of 210 on a fibre in quarter 3.

## Verification

The [verifier](check.py) uses 309 regional tests. Both [fast](fast.txt) and [signed](signed.txt) methods give a minimum normalized floor of 5463095019 in units of $10^{-15}$ in `111`. The [audit](audit.txt) checks 62,944 residue projections, 83 physical profiles and the shortened binary supports. The integer weights were selected by linear programming. Use [the same external inputs](../choice389/README.md#replay) and [ordinary evaluators](../more198Z/README.md#replay) as in the four parity comparisons.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
