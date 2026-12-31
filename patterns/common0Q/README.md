# Distinct thirds for the two pairs when 180 lies with 30 on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. By [the placement of 180](../inside180Q/README.md#position-of-180), it lies in $R_0$ on the half $H$ of 28.

**The two pairs in $R_1$ satisfy**

```math
a_{126}\equiv a_{378}\not\equiv a_{198}\equiv a_{396}\pmod 9.
```

## The 56 comparisons

Use the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` with 126 on third 0 of $R_1$. By [the exclusion of quarter 1 at 88](../freeQ1DV/README.md) the possible pairs $(q,i)$ are $(0,0),(0,2),(3,0)$. The thirds at 198 and 396 agree by the comparisons for [00](../meet198DV/README.md), [02](../meet02DV/README.md) and [30](../meet30DV/README.md). The thirds at 126 and 378 agree as well by the comparisons for [00](../meet378DV/README.md), [02](../meet378twoDV/README.md) and [30](../meet378threeDV/README.md). Thus $y=e$ and $3\mid u$.

Suppose all four classes lie in the same third. This means $y=e=0$. In B, 270 is on ninth 0 of $R_1$, so keep $u=0,3$. In C, D and F take $u=0$. With either half $h$ at 396 these give ten tags for each $(q,i)$.

On the large parity write $x=2t$ in transformed coordinates. In each region $R_z$ write $x\equiv z+3j\bmod27$. Append two digits $k,v$.

* For $q=3$ and $h=1$ prescribe the eighth $t\equiv k\bmod8$ of 336, with $k=0,2,4$. Swapping sibling eighths 6 and 2 as necessary preserves the eighth 0 of 112 and every quarter. In all other cases use $k=9$, leaving 336 anywhere on $H$ in $R_1$.
* Take $v$ to be the third of 180 in $R_0$. In B and C normalize $v=0$, since the ninth of 270 is prescribed only in $R_1$. In D and F keep ninth 0 of 270 in $R_0$ fixed. The interchange of thirds 1 and 2 there gives $v=0,1$. All exchanges carry finer descendants along and preserve every imposed address.

For each fixed pair $(q,i)$ and half $h$, the alternatives at 180 give $2+1+2+2=7$ placements before the split at 336. This yields $5\cdot7+3\cdot7=56$ comparisons.

## Physical counts and prices

Apply [the comparison with 296 deductions](../all296DV/README.md) using the transformed price domains of [the calculation for the other progression](../half180Q/README.md#proof) with two changes. Require $x\equiv0\bmod12$ at 180 and use $x\equiv2k\bmod16$ in addition to $x\equiv4\bmod12$ at 336 when $k\ne9$.

In $R_0$ increase the individual length at 5 by 200 thousandths on $H$ and $j\equiv v\bmod3$ whenever the previous length is 448 thousandths. Indeed $180=4\cdot9\cdot5$. The only omitted increase is on the ninth of 270 in D and F when $v=0$, where the length is already 648 or 608 thousandths respectively. The [clipped quarter of 40](../small280V/README.md#clipping-on-quarter-1-of-region-0) is disjoint from $H$. The mark changes at most three ninths, and only the ninth of 270 can have a different original length. Hence at every binary rank there are at least five ordinary ninths of minimal discount. Use the same physical comparison and sorting, keeping the original credits and clipped prices.

For $k\ne9$ in $R_1$ add one individual condition at 7 on eighth $k$, truncating the resulting count to five as in [the placement of 396](../meet30DV/README.md#physical-counts-and-prices). Omit 336 from the 296 additional deductions in these cases. Leave both 180 and 336 in the ordinary mixed prices throughout. Neither ternary union applies.

Every margin is positive. This excludes the common third and proves the assertion.

## Verification

The [verifier](check.py) uses [sixteen integer lists](weights.gz) indexed by $(q,i)$, the group B/C or D/F, $h$ and $k$. Recompute all prices and counts at each placement. Normalize the base, credit and each increment separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 7,033 regional tests per mode. The least resulting floor at `3BL0000120` is 1042531271 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [360 raw placements, 1,762,432 addresses and 104,112 physical cells](audit.txt) as well as the deductions. The [price review](review.py) checks [13,959 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
