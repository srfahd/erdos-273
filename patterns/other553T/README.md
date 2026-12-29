# Enlarging the union in 553T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `553T`](../loss0100/README.md#geometry). Suppose 70 has no private point in the progression of 30 modulo 6. **The digits of 70 and 210 agree modulo 5 and differ modulo 7.**

## Proof

Use [the enlarged union comparison](../other0100/README.md) with its seven unrestricted orientations, three subdivisions of `111`, and the same required positions. The placement theorems used there hold for every geometry. The individual lengths in each large region remain unchanged. The two large diagrams still have 81 full rows each. Thus the enlarged union, mixed charges in the large regions and the overlap correction in case R apply as before.

Use the actual [small-region diagrams](../columns1100/README.md#simultaneous-rows-and-columns) and charges for `553T`. The extra removed row from 486 now belongs to region 3. Region 3 has 26 rows of width 35 and 27 rows of width 3. Region 5 has 42 rows of width 47. As in `555T`, none of 96, 108, 162, 192, 256 or 486 remains in the price list. Reuse seven files of multipliers from `555T`, with new files for `010`, `011` and X. Recompute every inequality on `553T`.


The [audit](audit.txt) checks 314,720 projections and the physical bounds on 35,964 cells with multiplicity. There are 1,149 tests, 988 shape inequalities, 2,040 increment inequalities and 1,038 slope records. The minimum normalized floors in units of $10^{-15}$ are 7576490079 in the [fast replay](fast.txt) and 7576490082 in the [signed replay](signed.txt), both for `100`. Both minima are positive, contradicting the nonpositive comparison required for a cover with distinct residues of 70 and 210 modulo 5. Their residues differ modulo 7 by [disjointness](../near0100/README.md#consequences-at-210) and their common parity.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
