# The two thirds in region 5 when 180 is there

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../outsideX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue and 180 is in transformed region 5.

**In region 5 the classes at 180 and 270 occupy the same third and have distinct digits modulo 5. The classes at 108 and 162 occupy the other third, in distinct ninths.** If 540 lies in region 5, it shares the third of 180 and differs from 180 modulo 5.

Take any 47 free columns modulo 256 in this region avoiding the class at 256. Within at least one such column, deleting 108, 162, 486 and 180 exposes at least 38 distinct rows modulo 243. At least 25 rows in that column contain private points of 180.

## Two comparisons

Use the [locations of 270 and 540](../outsideX/README.md) together with the [position of 336](../half336X/README.md). Thus 270 is in region 5, 540 is outside region 3, and 336 has transformed address 4 modulo 12. The class at 180 has a [private point](../supportX60V/README.md), so its transformed address is 11 modulo 12. Each of 180 and 270 occupies the full binary width of the free grid there.

Use the same [physical counts, normalizations and positions of 352](../outsideX/README.md#the-first-exclusion). In particular the [two equalities of thirds](../ninthX/README.md) locate 126 and 378 in third 0 of region 1 with 378 on ninth 0, and 198 and 396 in a common third $y$ of that region. Write $(q,i,h)$ for the quarter of 88, eighth of 112 and half of 396. The tags `qXLihdsy` use $(q,i)$ from $(0,0),(0,2),(3,0)$ and $h$ from 0, 1. The symbol $s$ is `x` with 352 free, except when $(q,i,h)=(3,0,1)$, where `X` and `I` cover the alternatives outside and inside the quarter of 88. No mark of 180 on the large parity is used. As before the physical count of 378 at 7 is truncated to leave room for the grouped pair, and 336 is priced without a physical mark.

The symbol $d$ is A or U. Only mixed prices in region 5 change between them. The domain there has width 47 and height 41, in units of $1/256$ and $1/243$ respectively.

### A. Twenty-four rows

For each chosen column let $E$ be the set of rows where removing 108, 162, 486 and 180 uncovers some point. Suppose every such column has $|E|\le37$. As in [the column selection](../outsideX/columns.md), delete thirteen rows in each column. First include the rows exposed by removing 108, 162 and 486 while retaining 180. There are at most thirteen. Complete the deletion by using as many further rows of $E$ as possible. On the remaining rows remove the three pure classes and keep 180 only on rows of $E$. This preserves coverage, with 180 needed on at most 24 rows in each column.

Compress vertically first, then horizontally, as in the column selection. Every class still satisfies its binary width bound after the first step, since a binary coordinate where the class failed is still empty for that class. Use an initial rectangle of height 24 for 180. Its binary depth two allows 64 columns, so its width is the entire 47. High and pure charges are unchanged.

### U. Disjoint supports at 180 and 270

Suppose 180 and 270 are in different thirds. Use the usual thirteen row deletions, leaving the ordinary rectangle. Within region 5 each of these two labels requires one digit at 5. Their supports in the grid coordinates are disjoint, so the two conditions can be represented by one indicator requiring one digit at each active point. The digit may vary between points. This preserves the local singleton count. Apply [the union argument](../doubleX/README.md#simultaneous-compression) before forming the mixed prefixes. Its height is at most $27+9=36$ rows, and its width is at most the full 47 columns. Use the index of 180 for this indicator and move 270 to the end of the price order with zero charge.

### Integration

Let $P_b$ be the full list of mixed prices at ternary exponent $b$ for 180 with the same order in every summand. In U ignore the last increment. Use the following means.

| Case | Height | Mixed prices |
|---|---:|---|
| A | 24 | $(5P_2+P_3)/6$ |
| U | 36 | $(5P_2+9P_1)/14$ |

The available heights at exponents 3, 2 and 1 are 9, 27 and 41 after clipping to the selected rectangle. At fixed horizontal coordinate every other compressed indicator of a relevant prefix is constant on each of the two differences between successive heights. Hence interpolation is exact for every prefix integral before rounding and so for its successive differences. Round each list upward, then round the weighted mean upward.

## Consequences

All comparisons are positive. In A this forces at least 38 exposed rows in a single column. At most thirteen of them can meet one of the three pure classes, giving at least 25 rows with private points of 180. The possible row counts of 108, 162, 486 and 180 sum to $9+3+1+27=40$. An agreement modulo 9 between 180 and 162 would put all three rows of 162 among the 27 of 180, losing at least three. Agreement of 180 with 108 would lose at least nine. Both 108 and 162 are present, active and in distinct ninths by [the preceding row theorem](../outsideX/rows.md). Region 5 has only two available thirds, so both lie in the third opposite 180.

Excluding U puts 270 in the third of 180. Their digits at 5 must differ, since otherwise the class at 180 would cover the entire free trace of 270, contrary to its private points. For 540 in the same region, use [the exchange with 270](../outsideX/README.md#the-exchange), which does not move 180. The new class at 270 has the third and digit of the former 540. The assertions follow.

## Verification

The [verifier](check.py) uses [fourteen integer lists](weights.gz) in 42 comparisons, with 5,835 regional tests. The minimum normalized floor is 191511482 in [fast mode](fast.txt) and 191511483 in [signed mode](signed.txt), in units of $10^{-15}$. The [grid audit](audit.py) checks [1,321,824 address projections and 125,010 physical cells](audit.txt). The [price check](price.py) integrates directly at heights 24 and 36 in 61 distinct orders. Of [31,537 prices](price.txt), 59 exceed the direct ceiling by a single unit and the rest agree. The [clipping check](review.py) independently integrates [23,782 prices](review.txt) on quarter 1 of region 0.

After reproducing the support table, use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B price.py "$NOTE25" --signed | diff -u price.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
