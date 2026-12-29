# A private point of 70 in 553T under orientation 111 with 250 on the large parity

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `553T`](../loss0100/README.md#geometry). Use [orientation `111`](../traceOneFull/README.md#proof) with the class at 250 present on the large parity. **Then 70 has a private point in each of the progressions of 30 and 42 modulo 6.**

## Proof

Write $R_0,R_1$ for these progressions respectively. The [private point](../near0100/README.md) in $R_1$ is already known. Suppose there is none in $R_0$. Apply [agreement at 5](../other553T/README.md) and [the location of 270](../demand553/README.md), both for `553T`. Thus 70 and 210 have distinct residues at 7 on the same digit at 5, with 210 in $R_1$. Also 270 is in $R_0$ or $R_1$.

Use [the 21 comparisons for `111`](../close270/README.md), retaining both full large regions. The ternary cases are R with 270 in $R_0$, L0 with 270 in the third of 126 in $R_1$, and L1 with 270 in a different third of $R_1$. Cross these with S, H1, H3 and Q0 through Q3 for 112 and 88. Use exactly the same normalizations, individual lengths and allowed mixed addresses. In R only, include the [overlap correction](../more198Z/README.md#the-overlap-correction). Use the [two small diagrams for `553T`](../other553T/README.md#proof) and compute the actual masses and charges in this geometry for each comparison. The [verifier](check.py) uses fourteen new files of multipliers, one for each binary case in R and one shared between L0 and L1 for each binary case. Each use of a shared file recomputes the physical bounds for the indicated ninth of 270.

The [audit](audit.txt) covers 1,152 nominal placements, 660,912 projections and 70,740 physical cells with multiplicity. There are 2,584 tests with multiplicity, including 575 omissions of 70 in region 0 and 678 grouped prices in region 1. Both the [fast replay](fast.txt) and the [signed replay](signed.txt) give a minimum normalized floor of 39717694247 in units of $10^{-15}$ in RQ3. Thus every comparison is positive, contradicting the nonpositive comparison required for a cover. This proves the claimed private point in $R_0$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Run with assertions enabled in this directory. Omit `--paired` to use the Python grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
