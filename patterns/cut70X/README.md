# Removing an eighth from the support of 70

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the two-digit theorem](../digitX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H,K$ for the halves of 28 and 60.

**The class at 240 has the digit of 40 modulo 5.** Consequently, if 180 is in $R_0$ and 240 is on $H$, then 180 has the digit of 60.

## The reduced support

By [the two-digit theorem](../digitX/README.md), it suffices to exclude 240 on $H$ with the digit of 60. Assume this placement. The classes at [70, 210 and 60 have a common digit](../markLeftFV/README.md). On $K$ within $R_0$ every point of 70 belongs to 60. On the eighth of 240 within $R_0$ every point of 70 belongs to 240. This follows by fixing the binary and ternary coordinates, since the remaining condition for 240 is its digit at 5. Thus we may omit 70 on precisely these parts in every comparison supported in $R_0$.

Keep [the normalization at 240](../loc240X/README.md#proof). Write $q,i,h$ for the quarter of 88, eighth of 112 and half of 396. Take $(q,i)=(0,0),(0,2),(3,0)$ and $h=0,1$. Use the symbol A for 180 in region 5 and D for 180 on $H$ in $R_0$, normalizing its third to 0 in D. Mark 352 in sixteenth 3 when $(q,i,h)=(3,0,1)$. The transformed residue of 240 is 0 modulo 6 and $2e$ modulo 16, where $e=0,2,4,6$.

In tags `qXLihdej` the symbol $d$ is A or D. Normally $j=9$, with 336 [on the half of 28 in the progression of 42](../half336X/README.md) and its eighth unrestricted. When $(q,i,h)=(3,0,1)$ and $e\ne0$, take all four choices $j=0,2,4,6$ of that eighth. These choices do not meet the quarter of 352 under its normalization. For each such choice restrict 336 to its corresponding eighth and add one individual condition at 7 there, truncating to five before the grouped targets. Keep the mixed price for 336. Use the [five-condition comparison](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) and its intersection saving in $R_1$ throughout.

## Physical counts in the progression of 30

Use the [physical counts at 180 and 240](../digitX/README.md#overlap-on-the-same-physical-cell) with no singleton deletion. Thus 240 contributes 200 thousandths on its eighth and 180 contributes 200 on its third of $H$ in D. Retain the eight thousandths of 250. Omit the physical mark of 70 exactly on the parts removed above. The eighth of 240 is disjoint from the [clipped quarter](../small280V/README.md#clipping-on-quarter-1-of-region-0).

The length at 5 on the new eighth is 648 thousandths except where 180 is also active, when it is 848. In the latter case the mark of 70 is absent. With cap $d/1000$ the selected mass is at most $152/(1000-d)$. As in the clipped comparison, retain the high coefficient at 800, with zero at rank zero of 5. Multiply the pure coefficient at 800 without the mark by $152/200$. Recompute the bands of the mixed comparison. Only the saving in $R_1$ is added separately.

## Mixed prices in the progression of 30

Each eighth has binary width $1/16$ in the full-period normalization. The remaining support of 70 in each row of $R_0$ consists of three eighths. Apply [initial interval compression](../rederive339/README.md#compression-and-one-hand-calculation) in the individual test domains.

| Test | Width of 70 | Mixed rule |
|---|---:|---|
| All of $R_0$ or half $H$ | $3/16$ | Average binary depths 2 and 3 |
| The quarter containing $e$ | $1/16$ | Binary depth 4 |
| The eighth $e$, or any test inside $K$ | 0 | Put 70 last at zero charge |
| Other tests inside $H$ | Entire test | Ordinary price |

The interpolation is exact before rounding. At every ternary rank the other compressed supports are constant between binary widths $1/8$ and $1/4$. The rank-zero term at 5 uses only labels prime to 5, so it is independent of 70. Consequently every prefix integral at width $3/16$ is the mean of the two endpoint integrals. Take successive differences in the same order and round the endpoint prices and their mean upwards.

All 66 comparisons give positive margins. This excludes the contrary digit. The consequence at 180 follows by the distinctness part of the two-digit theorem.

## Verification

The [verifier](check.py) uses [52 lists](weights.gz) and reuses 14 lists of [case F](../digitX/weights.gz) with new physical counts and prices. There are 8,390 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `0XL20D69` and equals 406299715 in [fast mode](fast.txt) and 406299716 in [signed mode](signed.txt).

The [audit](audit.py) checks [2,077,152 address projections and 144,630 physical cells](audit.txt) together with the compressed widths. The [direct integration](split.py) inserts the boundary for 70 on all tests meeting eighth $e$, checking [140,624 prices on 272 distinct integrals](split.txt). The [clipping check](review.py) recomputes [56,870 prices on 110 distinct tests](review.txt) in quarter 1.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review split
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
