# The locations of 198, 330 and 396 when 420 is in region 0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42.

**If 420 lies in $R_0$, the classes at 198, 330 and 396 must all occur in $R_1$ and have private points there.**

## Proof

Use [the half of 420](../even420R0/README.md), [the placement of 270](../finish270/README.md) and [the half of 112](../opp420/README.md). In transformed coordinates put 28 on the even half of $q$, 40 on quarter 1, and 112 on eighth 0 by permuting quarters and eighths within the half of 28. Thus 420 lies at 0 modulo 12. Put 270 on the first ninth of region 0 and 126 on the first third of region 1. The ternary permutations are independent as in [the ninth comparison](../ninth555T/README.md#conditional-theorem).

Use [comparison F](../caseB555T/README.md#joint-width-at-5-and-7) with [250 odd](../finishA555T/README.md) and [126 in region 1](../need126L/README.md). Include the known physical positions of 270 and 112. With $z=0,1$ the large region and $j$ the ninth, take

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Cap the discount at 5 as usual, including at $1000a=888$. Use the common outside bound at 5 for either digit choice at 100. At the [common digit](../endY0420/README.md) of 70, 210 and 420 modulo 5 use the $n=1+z+[z=0][q\text{ even}]$ additional individual conditions at 7 for the joint correction in the high and pure bounds. Here $7b+n\le6$. No physical length from 198, 330 or 396 is used.

For mixed prices use [the grouped argument](../group420/README.md#grouping-the-targets) with two targets on every test where they are compulsory throughout the binary and ternary coordinates and $1000\delta_7\le714$. In region 1 take 70 and 210. In region 0 on tests confined to the even half of $q$ take 70 and 420. In each case $2\gamma_7/7\le1$ as required. Keep ordinary mixed prices in every other test. Use no other mixed credit.

| File | Assume for contradiction | Additional address restrictions |
|---|---|---|
| N | 198 outside region 1 | None |
| A | 330 outside region 1 | 198 in region 1 |
| C | 396 outside region 1 | 198 and 330 in region 1 |

An absent class can be assigned a small destination. The [verifier](check.py) uses 376 regional tests including 80 grouped tests with 70 and 210, and 18 grouped tests with 70 and 420. The [audit](audit.txt) checks 94,416 projected residues and 6,300 physical cells, reconstructing the widths and testing the physical support of the grouped events. The minimum normalized floor is 676263093 in units of $10^{-15}$ in both the [fast](fast.txt) and [signed](signed.txt) runs. All floors are positive, contradicting the nonpositive comparison required of a cover. Using the three files in order proves the placements. Removing a redundant class at any of the three moduli would give an excluded case of absence, proving the private points.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
