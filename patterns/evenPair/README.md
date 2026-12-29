# A choice between 250 and 280

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the residues of 70 and 210 agree modulo 5.

**At least one of the classes at 250 and 280 occurs with odd residue.** If one is absent or even, the other has a private point. The conclusion applies in all eight orientations and places no restrictions on 198, 270 or 420.

## Proof

By [the placement of 126](../force126T/README.md), 126 lies in $R_1$. Suppose both 250 and 280 are absent or even. Assign each a small destination, chosen arbitrarily if absent. In the [transformed coordinates](../routes389/README.md#proof) this requires odd parity on both. Impose residue 0 modulo 6 on 150 and residue 4 modulo 6 on 126 and 210. Maximize the combined charge of each label at a single projected address.

Use the [orientation bits](../even210/README.md#physical-lengths) $s,h,p$ of 40, 60 and 100 relative to 28. For `101` and `111` fix the quarter $r$ of 88. Use $r=0,1,3$ since quarters 0 and 2 can be interchanged just as in [the final comparisons for 126](../force126T/README.md#final-comparisons). For every other orientation keep only the parity of 88 and set $r=4$ as a sentinel. Normalize the third of 126 to $j\equiv0\pmod3$ among the ternary ninths $j$ of region 1. No other detailed ternary address in region 1 is prescribed.

For binary eighth $q$ and large region $z$ take the following individual lengths at 5, 7 and 11 before marking targets.

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\bmod2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]), \qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

These terms count 10, 30 and 150, 100, 40 and 60 at 5, then 28, 42 and 126 at 7 and 22, 66 and possibly 88 at 11. Use [the common digit comparison](../sameSmall/README.md#comparison) for 70 throughout both large regions and 210 throughout region 1. Their digits at 7 differ by [necessity of 210](../even210/README.md#conditional-theorem). The number $g=1+z$ of targets on this digit satisfies $7b+g\le5$. Group the two mixed targets in region 1 when $2v_7\le1$ and use ordinary prices otherwise. Retain the ternary rank averages in region 1. No mixed intersection or overlap credit is taken.

Every comparison contradicts the nonpositive bound required for coverage. If one class is absent or even, deleting the other if redundant would preserve the hypotheses and give the excluded case. Hence the stated private point exists.

## Verification

The [verifier](check.py) uses 1,092 tests in 12 comparisons, including 363 tests with grouped prices. The [audit](audit.txt) checks the 32 combinations of orientation and quarter, projected supports, regional prices of pure labels and 287 physical profiles. Both the [fast](fast.txt) and [signed](signed.txt) calculations attain their minimum normalized floor of 3269390466 in units of $10^{-15}$ at `1110`.

The integer weights came from a finite linear program seeded with tests for the earlier placement alternatives. Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [grouped accelerator](../pairedFast/README.md). Omit `--paired` to evaluate grouped prices in Python. In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
