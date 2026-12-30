# Four odd classes for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**The classes at 250, 270, 280 and 420 all occur and are odd.** Thus 270 and 420 must each be in $R_0$ or $R_1$.

## Proof

Use [the four parity comparisons for two sets `012`](../powerPair/README.md#proof). For the remaining nine pairs of representatives per orientation, keep the same hypotheses on the addresses of 126, 150 and 210. Take the four labels one at a time and require the tested label to be absent or even, assigning a nominal even address if absent. Leave the other three free. The argument does not require the location of 378.

Retain 150 in the three quarters of $A$ in region 0 and 210 in those of $B$ in region 1. In their respective omitted quarters apply [the two independent local replacements](../sixQuarters/README.md#five-retained-quarters). Use the same physical column of 126 and [the same strip averages](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for the shortened labels at binary depth one. At larger depth use the intersection with the actual retained quarters. The positive deficits contradict the tested placements. A class of 270 or 420 in the progression already covered by 6 could simply be deleted without changing either test, which also excludes this possibility.

## Verification

The [verifier](check.py) uses 10,998 regional tests in 72 comparisons. The [audit](audit.txt) covers 120 positions before the symmetry of 0 and 2, 2,265,984 projected residues, 728 strip averages and 2,782 physical profiles. The smallest final floors in units of $10^{-15}$ are 332851498 in [fast](fast.txt) and 332851499 in [signed](signed.txt) arithmetic for `111-013-013-250`. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
