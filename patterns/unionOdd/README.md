# Three further odd classes for distinct digits of 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the digits of 70 and 210 at 5 are distinct. Use [orientations](../halve70/README.md#eight-comparisons-per-geometry) `101` and `111`, so 40 and 100 use the half opposite to 28.

**The classes at 270, 280 and 420 all occur, are odd and have private points.** In particular each of 270 and 420 lies in one of $R_0,R_1$.

## Proof

Use [the placement of 126](../union126/README.md) in $R_1$ and [the odd class at 250](../union250/README.md). In the [transformed regions](../routes389/README.md#proof) impose residue 4 modulo 6 for 126 and even parity for 250. For each of 270, 280 and 420 in turn test the possibility of absence or even parity in the original coordinates. Give that label an odd transformed residue, nominally if absent. Leave the other two unrestricted.

Use the following suffixes after the orientation bits. Both P and D allow all locations of 198 and all quarters of 88. In A an absent 198 can be given a small destination.

| Suffix | Small label | Additional restrictions |
|---|---|---|
| P | 280 | None |
| D | 420 | None |
| A | 270 | 198 outside region 1 |
| B in `101` | 270 | 198 in region 1 |
| Digit $r$ in `111` | 270 | 198 in region 1 and 88 on quarter $r$ |

For the last row use $r=0,1,3$. Quarter 2 can be interchanged with 0 by swapping the two binary subtrees on the half of 28. This preserves all specified addresses, in particular the quarter of 40, and leaves the six labels defining `555T` on the small parity. All finer addresses can follow this permutation.

Write $q$ for the binary eighth and $j$ for the ternary ninth. In each large region $z$ use

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[\text{suffix is }q\bmod4].
\end{aligned}
```

Here $h$ is the middle orientation bit. These are the [physical lengths in the first union comparison](../union126/README.md#proof) with the additions of 250, the third of 126 normalized to zero, and 88 when its quarter is fixed. The position of 198 in the last three rows of the table is used only in maximizing the prices, so no relation of its third to 126 is imposed.

Use exactly the [same prices](../union126/README.md#proof), keeping the full contribution of 70 in region 0 and the enlarged union of 70 and 210 in region 1. The width at 5 is independent of the ninth in each region. No additional overlap or intersection credit is taken. In particular 280 and 420 contribute as ordinary labels whenever they are active.

## Verification

The [verifier](check.py) and [audit](audit.txt) use ten comparisons with 1,039 tests, 931 shape records, 1,514 increment inequalities and 931 slope records. The audit checks 314,720 projected residues, 35,658 physical cells with multiplicity, the sorted strips and the exchange of sibling quarters. The minimum normalized floors in units of $10^{-15}$ are 428181728 in the [fast replay](fast.txt) and 428181730 in the [signed replay](signed.txt), both in `101B`. Their positivity contradicts the nonpositive comparison required for a cover. Removing any redundant class among these three leaves the word, geometry and other hypotheses unchanged, so each has a private point. The odd progression covered by 6 contains none of those points.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
