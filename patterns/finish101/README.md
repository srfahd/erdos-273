# The final sixteenth in 555T for orientation 101

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `101`](../traceOneFull/README.md#proof). **Then 70 has a private point in each of the progressions of 30 and 42 modulo 6.**

## The remaining positions

Write $R_0,R_1$ for these progressions respectively. The [private point in $R_1$](../near0100/README.md) is known. Suppose there is none in $R_0$. By [the location of 270](../side101/README.md) and [the binary reduction](../right101/README.md) it suffices to treat the remaining case `Q3A3`. In the transformed coordinates put 270 on ninth 0 of region 0 and 126 on third 0 of region 1. Here 250 is on the large parity, 112 on eighth 0, 88 on quarter 3 and 352 on sixteenth 3. Use [the same compulsory classes](../other0100/README.md) and the [common-digit comparison](../demand270/README.md).

First separate the cases by membership in $R_1$. Outside $R_1$ includes absence. No restriction is imposed on 180, 336, 378 or 420.

| Case | 330 | 198 | 396 |
|---|---|---|---|
| X | Outside | Free | Free |
| Y | In | Outside | Free |
| G | In | In, third 0 | Free |
| Z | In | In, another third | Outside |
| $hf$ | In | In, another third | In, half $h$, third $f$ |

In the last line take $h=0,1$ and $f=0,1,2$. When 198 lies in another third, normalize it to third 1 by interchanging the two thirds other than that of 126. No earlier choice within region 1 distinguishes them. The third of 396 is taken after this normalization. In the mixed prices retain just the indicated region restrictions and the half of 396. For 352 keep only its eighth after projection modulo 144.

## Physical bounds

For binary sixteenth $t$, eighth $q=t\bmod8$, ternary ninth $j$ and region $z=0,1$, take the following lower bounds on individual lengths before marking the extra targets.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
      &\quad +200[z=0][q\text{ even}]+200[z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j])+[q=0],\\[1pt]
11c &=1+z+[q\bmod4=3]+[t=3]+zK.
\end{aligned}
```

Use $K=0$ in X, Y and Z, thus forgoing the physical discount from 198 in Z. Use $K=[3\mid j]$ in G and $K=[j\bmod3=1]+[q\bmod2=h][j\bmod3=f]$ in case $hf$.

In region 0 omit the price of 70 and keep the ordinary separate factors. In region 1 use [the enlarged event and intersection bounds](../six/events.md) with $g=2$, $p=0$ and $r=0$ in X or $r=1$ elsewhere. Thus 330 contributes one target at 11 in the indicated cases, with unrestricted digit at 5. The hypotheses on lengths hold since $7b\le4$ and $11c+r\le7$. Use grouped prices when eligible. Include the mixed intersection credit only in region 1, adding its normalized floor to that of the base comparison. No overlap correction is used. Apply [the tests through binary depth four](../octQ0/README.md#tests-at-depth-four) on the two large diagrams and the actual [small diagrams for `555T`](../other0100/README.md#cases).

## Verification

The [verifier](check.py) recomputes 1,352 tests, omitting 70 locally in 324 and using grouped prices in 332. The [audit](audit.txt) enumerates 56 nominal placements, checks 314,720 projections and reconstructs physical bounds and credits over 20,196 cells with multiplicity. In the [fast](fast.txt) and [signed](signed.txt) calculations the least normalized floor in units of $10^{-15}$ occurs in `12`. The base floor is $-16787797164$ and the credit floor is $17247593720$, giving **459796556**. All ten comparisons are positive, contradicting the nonpositive comparison required for a cover. This proves the claimed private point in $R_0$.

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). In this directory run with assertions enabled. Omit `--paired` to use the Python grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
