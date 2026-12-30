# Locating 378 for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Let $A,B$ be the [sets of witnessing quarters](../sixQuarters/README.md#conditional-theorem) and suppose that each has exactly three elements.

**The class at 378 occurs in $R_1$.**

## Proof

Use [the comparison with 378 absent or outside the progression](../third378/README.md#proof). For the two shortened supports, retain 150 on $A$ and 210 on $B$, simultaneously. The removed quarters can differ because the two progressions are disjoint. Keep the column of [126](../force126T/README.md) on its third in $R_1$. No digit relation of 70 with 210 is needed. There is no additional restriction on 756.

Of the sixteen ordered pairs of triples, four are fixed by the simultaneous interchange of quarters 0 and 2, which preserves the quarter of 40. The remaining twelve give six pairs of equivalent cases. Use the same [ten representatives](../thirds33/check.py) per orientation. The case `012` on both sides was [checked separately](../third378/README.md). In each of the remaining eighteen comparisons, [both](fast.txt) [evaluations](signed.txt) give a positive lower bound on the deficit, which contradicts coverage. This argument also applies to the shortened local lists with the same support restrictions, independently of the maximality of either retained set.

## Verification

The [verifier](check.py) uses 2,713 regional tests. The minimum normalized floor is 903342681 in units of $10^{-15}$, at `111-013-013-378`. The [audit](audit.txt) checks 566,496 residue projections and 782 physical profiles. Use [the same external inputs](../choice389/README.md#replay) and [ordinary evaluators](../more198Z/README.md#replay).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
