# Locating 198 in the distinct-digit case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the digits of 70 and 210 at 5 are distinct. Use [orientations](../halve70/README.md#eight-comparisons-per-geometry) `101` and `111`, so 40 and 100 use the half opposite to 28.

**The class at 198 occurs in $R_1$ and has a private point there.** In particular its digit at 11 differs from those of 22 and 66.

## Proof

Use [the placement of 126](../union126/README.md) in $R_1$ and the odd classes at [250](../union250/README.md) and [270](../unionOdd/README.md). Suppose 198 is absent or outside $R_1$. Forbid residue 4 modulo 6 for 198 in the [transformed regions](../routes389/README.md#proof), assigning a small destination if absent. Leave 280 and 420 unrestricted. Normalize 126 to third zero of region 1.

Use cases L, B and C for 270 from the [one-ninth union comparison](../union250/README.md#five-comparisons-per-orientation). Here 198 stays outside region 1 in **all** cases.

| Suffix | Region and ninth of 270 | Quarter of 88 |
|---|---|---|
| B | Region 1, ninth 0, same third as 126 | Free |
| C | Region 1, ninth 1, different third from 126 | Free |
| L in `111` | Region 0, ninth 0 | Free |
| L and a digit $r$ in `101` | Region 0, ninth 0 | $r=0,1,3$ |

As in [the three odd classes](../unionOdd/README.md#proof), interchanging the sibling quarters 0 and 2 preserves every imposed address other than that of 88. In particular it fixes the half of 60 in `101`. The numbering of the ternary rows is independent of this interchange. In maximizing the prices, retain the indicated region of 270 and the assigned quarter of 88 when specified.

With $q$ the binary eighth, $j$ the ternary ninth and $z=0,1$ the large region, use the following compulsory individual lengths. Let $I$ indicate the region and ninth of 270 in the table, and $J$ the assigned quarter of 88, zero when free.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200[z=0][q\bmod2=h]+200I,\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+J .
\end{aligned}
```

Here $h$ is the middle orientation bit. These add 250 and, when fixed, 88 to the [earlier lengths](../union250/README.md#five-comparisons-per-orientation). Retain the same [union on the two digits](../union250/README.md#the-union-across-ninths) in region 1, including the two ternary strip averages for cases B and C. Mark 70 alone in region 0 and keep its ordinary price there.

Only in `111L` use the [overlap correction](../more198Z/README.md#the-overlap-correction) with $d=88$. In this case 10, 30, 40, 60 and 270 are active in region 0, ninth zero, on the quarter of 40. The finer labels 100, 150 and 250 account for the 88. No rows are removed. Thus in the notation of that argument the correction is $88A+\min(112A,88B)$. This includes the excess over one. Take no additional credit.

## Verification

The [verifier](check.py) and [audit](audit.txt) use eight comparisons with 678 tests, 755 shape records, 1,328 increment inequalities and 814 slope records. The audit checks 251,776 projected residues, 25,758 physical cells with multiplicity, the sorted strips and the overlap expression. The minimum normalized floors in units of $10^{-15}$ are 786990613 in the [fast replay](fast.txt) and 786990617 in the [signed replay](signed.txt), both in `101L3`. Each positive comparison contradicts coverage. Removing a redundant class at 198 leaves the hypotheses unchanged, so 198 has a private point. Agreement modulo 11 with either 22 or 66 would give containment.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
