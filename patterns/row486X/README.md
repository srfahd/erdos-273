# Locating the row of 486

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the comparison at 180 and 270](../meet5X/README.md#conditional-theorem). In particular 180 lies in transformed region 5 and 270 has even residue. Use any choice of 47 free columns modulo 256 avoiding the class at 256 in that region.

**The class at 486 has a private point, and its row lies outside those of 108 and 162 and outside the ninth of 270.** In symbols,

```math
a_{486}\not\equiv a_{108}\pmod{27},\qquad
a_{486}\not\equiv a_{162}\pmod{81},\qquad
a_{486}\not\equiv a_{270}\pmod{27}.
```

In at least one of the chosen columns, 108, 162 and 486 have private points on all their thirteen rows. In that **same column** either 180 has private points on all its 27 rows or 270 has private points on all its nine rows. If 486 is in the third of 180 then the second alternative holds. If 540 lies in region 5 the conclusions also apply with 540 in place of 270, possibly in a different column.

## A simultaneous reduction

By [the preceding comparison](../meet5X/README.md), 270 is in the third of 180 and their digits at 5 differ. The two classes are disjoint, but all nine rows of 270 among the 54 available rows are also rows of 180. The classes at 108 and 162 are in the opposite third.

For each column let $A$ be the set of rows where removing only 108, 162 and 486 leaves some point uncovered. Its size is at most $9+3+1=13$. If its size is thirteen, each of these labels is present with its entire row count, their row sets are disjoint, and every such row contains a private point of the corresponding label in this column.

Call a column good if $|A|=13$ and either 180 has private points in it on all 27 rows or 270 has private points in it on all nine. Suppose no column is good. Make the following selection separately in each column, once for all tests.

* If $|A|\le12$, delete $A$ and ensure that at least one row of the ninth of 270 is deleted, completing to thirteen deletions arbitrarily. Remove the three pure classes. Coverage on the surviving rows is preserved by the definition of $A$. At most 26 rows of 180 and eight rows of 270 remain.
* If $|A|=13$, delete these rows. On the surviving rows no point meets the three pure classes. Keep 180 and 270 only on rows where they have private points in that column. No loss of coverage is possible, since the two classes are disjoint and every nonprivate point of either still has a covering class. The assumption on the column again gives at most 26 and eight rows respectively.

We now have [41 rows in each of 47 columns](../outsideX/columns.md) and can compress vertically first and horizontally second. In every mixed prefix on region 5 use the initial heights 26 and eight for 180 and 270, respectively. Their widths are the full 47. Charge all other labels with their previous bounds. In particular use the same high and pure comparisons, which depend only on the compressed rectangle.

## Prices and placements

Let $P_{ij}$ be the mixed price list with ternary exponents $i,j$ for 180 and 270, with the same order throughout. The ordinary pair $(2,3)$ gives heights 27 and nine. For every prefix integral the change for 180 is confined to the interval of rows from 10 through 27. The change for 270 is confined to rows 4 through 9. On each interval the other compressed supports are constant in height at every fixed horizontal position. The intervals are disjoint, so the two interpolations add. The desired list is

```math
P_{23}+\frac{P_{33}-P_{23}}{18}+\frac{P_{24}-P_{23}}{6}
=\frac{14P_{23}+P_{33}+3P_{24}}{18}.
```

Use the positive combination on the right, rounding each term list upward and then rounding the mean upward.

Keep [the same placements, counts and mixed intersection saving](../meet5X/README.md#two-comparisons) with one additional split. In a tag `qXLihsry` the first five characters give the quarter of 88, eighth of 112 and half of 396 as before. The last character $y$ ranges over the three choices for the common third of 198 and 396.

* For the five triples $(q,i,h)$ other than $(3,0,1)$ take `s=x` and `r=9`, with 352 free and 336 unmarked.
* For $(3,0,1)$ and 352 outside quarter 3 take `s=X` and `r=9`.
* In the remaining case take `s=I` with 352 on sixteenth 3. Use each possible eighth $r=0,2,4,6$ of 336 in the [half of 28](../half336X/README.md). These eighths are unaffected by the normalization in quarter 3. In region 1 add one count at 7 on the chosen eighth, retaining the [truncation to four](../markX60V/README.md#proof) before marking 70 and 210. Thus a fifth or sixth individual count can be omitted in the physical bounds. Retain the full mixed price of 336 at the indicated address.

All comparisons are positive. Thus at least one column is good. In such a column 486 occupies one row separate from those of 108 and 162. If this row belonged to the ninth of 270, the class at 486 would cover the whole row there and neither alternative for a good column could hold. If the row is elsewhere in the third of 180, only the alternative at 270 can hold. The claim for 540 follows by [exchanging the traces](../outsideX/README.md#the-exchange).

## Verification

The [verifier](check.py) uses [ten integer lists](weights.gz) in 30 comparisons with 4,347 regional tests. Both [fast](fast.txt) and [signed](signed.txt) arithmetic give the minimum floor 3402131376 in units of $10^{-15}$. The [grid audit](audit.py) checks [944,160 address projections and 91,476 cells](audit.txt). The [price check](price.py) integrates directly at heights 26 and eight. Of [20,680 prices in 40 orders](price.txt), 46 exceed the direct ceiling by a single unit and the rest agree. The [clipping check](review.py) independently integrates [18,095 prices](review.txt) on quarter 1 of region 0.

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
