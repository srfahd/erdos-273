# Two simultaneous unions when 396 is on the half of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 396](../nextX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H,K$ for the halves of 28 and 60 respectively, distinguished modulo 4.

**If 88 and 396 both lie on $K$, then 198 and 396 agree modulo 9 and differ modulo 11.**

## The fourteen cases

Use the [placement of 198 and 396](../nextX/README.md) and the [exclusion of quarter 1 at 88](../quarterX/README.md). In transformed coordinates we are in `3XL0`, with 88 in quarter 3, 112 on eighth 0 and 396 in region 1 with residue 2 modulo 4. Both 198 and 396 have private points. Take 126 on third 0 of region 1. Let $y,w$ be the respective thirds of 198 and 396, whose transformed residues modulo 9 are $1+3y,1+3w$.

Suppose $y\ne w$. The [placement of 378](../exterior60V/README.md) gives one ninth of region 1. There are four suffixes $s$ for the tags `3XL01yws`.

| Suffix | Third of 378 | Thirds of 198 and 396 | Location of 180 | Cases |
|---|---|---|---|---:|
| X | 1 or 2 | Any distinct pair | Any permitted | 6 |
| N | 0 | One is 0 | Any permitted | 4 |
| H | 0 | Neither is 0 | In $R_0$ on $H$ | 2 |
| O | 0 | Neither is 0 | All other permitted | 2 |

Use the [physical counts and address restrictions of the quarter comparison](../quarterX/README.md#the-eighteen-comparisons) with quarter 3 in place of quarter 1 at 88. In particular keep the [fourteen restrictions](../supportX60V/signed.txt), the constraints on 280, 420 and 462 and the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) for the grouped pair 70 and 210 and the mark of 330. Count 198 and 396 on their respective supports. Keep the rectangle of 462.

For N, H and O, normalize 378 to ninth 0 by permuting the three ninths within third 0, carrying their descendants. No other prescribed class distinguishes these ninths. In that ninth add one individual count at 7 for 378, retaining at most four counts before the grouped pair. On a cell where 28, 42, 112 and 126 already supply four, drop this extra mark, retaining the full mixed price. This is the [earlier truncation rule](../markX60V/README.md#proof). For X leave the ninth unmarked.

For H and O constrain the transformed address at 180 to be respectively equal to or different from 0 modulo 12. For H put 180 on third 0 of $R_0$ and add 200 thousandths to the individual length at 5 on this third and half. The length there increases from 448 to 648. As in [the split at 180](../pair3X/README.md#two-alternatives-for-180), the ternary normalization on $R_0$ is independent of the choices on $R_1$. The [clipping on quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0) is unchanged.

## Simultaneous compression

The following two replacements apply only to mixed prices, before forming the prefixes.

* In any test wholly within $K$ in region 1, combine 198 and 396 into a single indicator for a requirement at 11. Each covers the entire binary width of this test on a different third. The combined height is six ninths of the region.
* For X, in **every** test of region 1, combine 126 and 378 into a single indicator for a requirement at 7. The third and the ninth are disjoint, and the binary width of both is the full test width. The combined height is four ninths.

On each active fibre use the original requirement. Its low digit may vary with the fibre. The physical comparison, including the intersection saving, is unchanged. For the [mixed prefix argument](../union198T/README.md#combining-disjoint-ternary-supports), each new indicator has constant binary width on all its occupied rows. The increasing differences used in the compression allow both indicators to be moved to initial intervals simultaneously, regardless of their actual overlap. Each price can be assigned to the compulsory first label, 198 or 126, since every permitted address for that label meets the test. Move the absorbed label to the end of the price order with price zero.

To compute the integrals let $P_{ab}$ be the mixed price list with ternary depths $a,b$ at indices 198 and 126 respectively, in a fixed order after these moves. Depth 2 gives the first third and depth 1 the whole region. All other depths are unchanged. Where a label is absorbed ignore its final increment.

The individual lengths at 5 in region 1 are constant in the ternary direction at every binary position. The two discount bands therefore agree. At fixed binary rank every other compressed indicator is constant on the outer six ninths. The inner three ninths have identical contributions for every choice of the two depths. In the case of both unions, on the outer six ninths one ninth has both indicators, two have only the indicator at 11 and three have neither. Thus the following means hold for every prefix integral and hence for every successive difference.

| Unions used | Mixed prices |
|---|---|
| Only 198 and 396 | $(P_{22}+P_{12})/2$ |
| Only 126 and 378 | $(5P_{22}+P_{21})/6$ |
| Both | $(3P_{22}+2P_{12}+P_{11})/6$ |

Use the same order in every term. Round each list upward, then round the weighted mean upward. All other tests retain the previous mixed prices.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) in 14 comparisons with 2,588 regional tests. Their normalized floors are positive, with minimum 2299660969 in units of $10^{-15}$ in [fast mode](fast.txt) and [signed mode](signed.txt). The four N cases use the intersection saving to obtain positivity. This rules out distinct thirds. The residues must then differ modulo 11, since otherwise the class at 198 contains the one at 396.

The [audit](audit.py) checks [440,608 address projections and 49,896 physical cells](audit.txt) with multiplicity. The [price review](review.py) inserts cuts at both four and six ninths, integrating all three combinations directly. For [63,591 union prices](review.txt) over 123 distinct requests including 28 with both unions, the discrepancy above the direct ceiling is zero or one price unit. The same holds for 9,823 clipped prices.

Reproduce the [support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
