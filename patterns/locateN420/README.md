# Eight address restrictions with 198 outside region 1

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42. Suppose the residue at 420 differs modulo 5 from that of 70. By [the exceptional half theorem](../join420R1/README.md), 420 lies in $R_1$ on the half of 28. Suppose 198 is outside $R_1$ or absent. Then the following are necessary.

* 330, 378, 462 and 336 occur in $R_1$.
* 198 and 396 occur in small region 5 in the [transformed coordinates](../routes389/README.md#proof).
* 112 and 88 agree with 28 modulo 4.

Each of these eight classes has a private point. The hypotheses here combine [N0 and NX](../limits420/README.md) and impose no location on 270, 180 or 352.

## Proof

Use exactly [comparison E](../join420R1/README.md#proof) with the address of 198 restricted to the complement of region 1. In particular allow either digit choice at 100. In the mixed comparison use the union of 70 and 420 in every test confined to the half of 28 in region 1. Retain the usual contribution of 210. No further discount is used. Even the compulsory lengths at 5, 7 and 11 are unchanged from trial E. Only the domains in the maximizations of the address prices change.

Use the following files in order. A small destination allows a missing class or one missing the free grid.

| File | Additional hypothesis contradicted | Consequence |
|---|---|---|
| 330 | 330 outside region 1 | 330 in region 1 |
| 396 | 396 in region 0 or 1 | 396 on the small parity |
| 112 | 112 on the small parity | 112 on the large parity |
| 378 | 378 outside region 1 | 378 in region 1 |
| 462 | 462 outside region 1 | 462 in region 1 |
| 336 | 336 outside region 1 | 336 in region 1 |
| 198 | 198 outside region 5 | 198 in region 5 |
| 396b | 396 in region 3 | 396 in region 5 |
| 88q | 88 in the half opposite 28 | 88 in the half of 28 |
| 112q | 112 in the half opposite 28 | 112 in the half of 28 |

Each of the first six comparisons uses the preceding conclusions. Each of the last four uses only the first six. In particular 198, if absent, can be assigned region 3 in the seventh test. The analogous choice for a missing 396 is available in the eighth test. The locations of 198 and 396 are specified after the grid normalization of the twelve original pairs. The congruence conclusions modulo 4 transfer directly to the original coordinates.

The [verifier](check.py) uses 961 regional tests including 83 union tests. The minimum normalized floors in units of $10^{-15}$ are 3851752114 and 3851752117 in the [fast](fast.txt) and [signed](signed.txt) runs. They occur in file 396. Positivity contradicts the nonpositive comparison required of a cover. Removing any redundant class in the conclusion other than 88 preserves the hypotheses, including absence as an option for 198. This proves the private points for those classes. For 88 use [its earlier necessity and private point](../finish0103/README.md).

The [audit](audit.txt) enumerates 24,576 nominal choices of the regions of 198, 330, 336, 378, 396 and 462 and the residues modulo 4 of 88 and 112. It records the first failure in the table for each choice, verifies 2,100 address projections on the four nonempty regions, and checks the physical widths in the 83 union tests.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
