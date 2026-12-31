# Locating 378 and 352 under the five placements

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the five placements](../five378X/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 198 is in $R_1$ and 378 is absent or outside $R_1$.

**The class at 378 lies in transformed region 5. The class at 352 lies in the same quarter as 88. Both have a private point. The normalized positions of 88, 112, 198, 270 and 396 reduce to the 30 possibilities below.**

## The 192 positions

Use [all five placements](../five378X/README.md) with the same sixteen prefixes `qdLi`. Thus $q$ is the quarter of 88, $i$ the eighth of 112 and L stands for the odd residue of 250. In transformed coordinates in $R_1$ write $x=2t$ and $x\equiv1+3j\bmod27$. Put 126 on third 0. For B and C put 270 on ninth 0 and 1 respectively. For D and F it lies in $R_0$.

Append `yeh` for the third $y$ of 198, third $e$ of 396 and half $h$ of 396. For B, D and F exchange thirds 1 and 2 of $R_1$, carrying all descendants, to represent $(y,e)$ by $00,01,10,11,12$. This preserves 126 and the prescribed ninth of 270. For C use all nine pairs. Both halves of 396 remain possible. This gives $4\cdot 2\cdot(5+9+5+5)=192$ positions.

Use [the last comparison of the five placements](../five378X/README.md#fifth-placement) with its price restrictions. Put 400 at even transformed parity and 396 at $4+6h$ modulo 12. At 198 take the full price maximum in $R_1$. At 378 take the maximum outside $R_1$, which also allows absence. Add one physical condition at 11 in the third of 198 and one on the intersection of the third and half of 396. Thus the individual counts at 7 and 11 before the mixed marks are

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3]
+[j\equiv e\bmod3][t\equiv h\bmod2].
\end{aligned}
```

Here $b\le4$ and $c\le5$. Keep the compulsory length at 5, at most 648 thousandths, including the contribution of 270 in B and C. Keep the rectangle at 462, the mark at 330 and the mixed intersection saving with 70, 210 and 330. Apply [the six additional deductions](../end240DX/README.md#six-additional-deductions) at 490, 660, 990, 1050, 1470 and 4950 exactly as there. The proof uses the actual lengths and counts on the physical cells, and is valid up to 648 since the remaining width is at least 200 thousandths and the length $W$ is computed separately on each cell. The clipped prices in $R_0$ are unchanged.

If $y\ne e$ and the whole binary test in $R_1$ lies in half $h$, apply [the single union at 11](../end0BCDV/README.md#where-the-excess-discount-goes) to mixed prices. The ternary supports of 198 and 396 occupy two disjoint thirds. Put their combined requirement at 198, with support six ninths and price zero at 396. There is no union involving 378. For each binary rank the eight ordinary ninths have discount $L$ and the ninth of 270 has $P\ge L$, taking $P=L$ in D and F. The excess discount lies in the last ninth after compression. With the notation of the cited calculation use equal weights for $P_{22}$ with outer discount $L+(P-L)/3$ and $P_{12}$ with outer discount $L$. Both inner discounts are $L$.

## Two requirements

The requirements are $x\equiv2q\bmod8$ at 352 and $x\equiv5\bmod6$ at 378. Use [the simultaneous maximum inequality](../fiveFV/README.md#one-inequality). For each tested label the gain is the difference of the maximum over its domain and the maximum over violations. The latter is nonnegative, so includes absence as an option.

For `0DL2110` and `0FL2110`, step P tests only 378. Step Q then imposes its conclusion in the price domain and tests only 352. In every other case step A tests both together, using the lesser gain. Every margin is positive. Removing either redundant class would preserve the hypotheses, including privacy of 270. This proves both private point assertions.

## Surviving positions

When the sum of the base, the credit and the six deductions is already positive before using either requirement, the position is impossible. Retaining `0DL2110` and `0FL2110` and applying this test to the other 190 positions leaves the following list.

| Prefix | Suffixes `yeh` |
|---|---|
| 0BL0 | 110, 111 |
| 0CL0 | 110, 220, 111, 221 |
| 0DL0 | 110, 111, 121 |
| 0FL0 | 110 |
| 0BL2 | 110, 111, 121 |
| 0CL2 | 110, 220, 111, 121, 211, 221 |
| 0DL2 | 000, 110, 111, 121 |
| 0FL2 | 000, 110, 111 |
| 3BL0 | 111 |
| 3CL0 | 111, 221 |
| 3DL0 | 111 |

## Verification

The [verifier](check.py) uses [eighteen lists](weights.gz) on 194 comparisons with 23,488 regional tests per mode. It reuses each B list for C and each D list for F, recalculating prices and physical counts. Normalize the base, credit, each deduction and each difference separately by total regional weight, round each down in units of $10^{-15}$ and add the least difference to the first eight terms. The least resulting margin at `0CL2220A` is 1546337212 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [288 raw positions, 6,105,568 projected addresses, 390,888 physical cells and 21,760 subsets](audit.txt) with multiplicity. The [price review](review.py) checks [102,366 union prices and 42,394 clipped prices](review.txt) by direct integration. Of the 198 distinct union calculations, 101 have a variable discount.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
