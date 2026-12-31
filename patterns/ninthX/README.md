# Two compulsory pairs of equal thirds when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [Pérez's external estimates](../high389/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The classes at 126, 378, 198 and 396 lie in $R_1$ and satisfy**

```math
\begin{aligned}
a_{126}&\equiv a_{378}\pmod 9, & a_{126}&\not\equiv a_{378}\pmod 7,\\[2pt]
a_{198}&\equiv a_{396}\pmod 9, & a_{198}&\not\equiv a_{396}\pmod {11}.
\end{aligned}
```

A [further comparison](../thirdX/README.md) shows that the two pairs occupy different thirds of $R_1$. Consequently [exchanges using three auxiliary labels](exchangeX.md) expose at least nine residues modulo 8316 when the seven classes are removed.

## Nineteen comparisons

Use the [locations of 126](../force126T/README.md), [378](../exterior60V/README.md), [198 and 396](../nextX/README.md). The [exclusion of the quarter of 40 for 88](../quarterX/README.md) leaves three normalized pairs $(q,i)$ of quarter of 88 and eighth of 112. Each permits two halves $h$ of 396. For [five of these possibilities](../fiveX/README.md) and [the sixth](../doubleX/README.md), 198 and 396 must agree modulo 9 and differ modulo 11. This proves the second row.

Suppose 378 is outside the third of 126. Use [the same normalized coordinates](../quarterX/README.md#the-eighteen-comparisons) with 126 on third 0 of region 1. Put 378 on ninth 1 of region 1, exchanging the other two thirds and then permuting descendants within its third as needed. Carry all other placements with these permutations. No restriction from the [fourteen-label table](../supportX60V/signed.txt) uses a ternary digit beyond the region. All three possibilities for the common third $y$ of 198 and 396 are retained. The tags have the form `qXLihyys`.

* Take $(q,i)=(0,0),(0,2),(3,0)$ and $h=0,1$. For each of these six choices and each $y=0,1,2$ take suffix N, except when $(q,i,h,y)=(3,0,1,2)$.
* For that last tuple use H if 180 is in $R_0$ on the half of 28 and O otherwise. In H put 180 on third 0 of $R_0$ and add 200 thousandths to the individual length at 5 on its third and half. Use [the two price restrictions at 180](../pair3X/README.md#two-alternatives-for-180). The normalization in $R_0$ is independent of that in $R_1$.

Keep the address restrictions, [physical coefficients and mixed intersection saving](../quarterX/README.md#the-eighteen-comparisons), counting 198 and 396 in their common third. Count 378 on ninth 1 as one extra individual condition at 7. As this ninth is outside the third of 126, at most four conditions at 7 are counted before the grouped pair 70 and 210. The count at 11 is at most five before the mark of 330. No further physical mark is needed. The clipping in quarter 1 of $R_0$ is unchanged.

## Union on four ninths

In every test of region 1, use the [four-ninths union](../doubleX/README.md#simultaneous-compression) of 126 and 378, keeping the original price treatment of 198 and 396. In particular the indicator for 126 and 378 has one condition at 7 on the union of the two disjoint supports. Both have full binary width. Each compressed prefix uses the depth-2 indicator at 126 with weight $5/6$ and the depth-1 indicator with weight $1/6$, since the extra ninth occupies one sixth of the outer strip. Assign price zero to 378 at the end of the order. The physical counts for the intersection saving refer to the uncompressed supports.

Use [eight lists of integer weights](weights.gz), one for each of the six combinations of $q,i,h$ with suffix N and one each for H and O. Recompute the coefficients at every $y$. All nineteen margins are positive. Thus 126 and 378 agree modulo 9. Agreement also modulo 7 would make the class at 378 a subset of the one at 126, contradicting [privacy at 378](../exterior60V/README.md). This proves the first row.

## Verification

The [verifier](check.py) uses 2,866 regional tests, including 758 with the union. Its least normalized floor in units of $10^{-15}$ occurs at `3XL0111N` and is 1300647972 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [597,968 address projections and 47,700 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [138,039 union prices and 21,197 clipped prices](review.txt). All upward differences from the direct ceiling are at most one unit.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
