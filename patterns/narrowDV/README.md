# Restoring a column or a row in the two small regions

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the locations of 198 and 462](../bothDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let 150 lie in the progression of 30 and 210 in the progression of 42, with 250 even or absent.

Use the [transformed grid](../gridDV/README.md#the-small-parity). The columns are residues modulo 256, the rows are residues modulo 243 and the cells are residues modulo $P=62208$. A private cell of a class contains an integer covered by that class alone.

* In region 3 the classes at 96, 192 and 256 occupy **thirteen disjoint columns**, eight, four and one respectively, all congruent to 11 modulo 16. In original coordinates each has residue 10 modulo 16. Some narrow row has private cells of these classes in **all thirteen columns simultaneously**.
* In region 5 the classes at 108, 162 and 486 occupy **thirteen disjoint rows**, nine, three and one respectively. Each of these rows has at least **27 private cells** of its occupying class. In at least **eleven more rows**, 256 has a private cell.
* Together the six labels have at least **377 distinct private cells**. The second conclusion gives private points of 256 in both small regions when combined with the first.

## Three comparisons

Use the [twelve tags for 88, 270 and 112](../same112DV/README.md#twelve-comparisons), the [39 simultaneous restrictions](../markSmall60V/support.txt), the separation of 336 from 112 and the locations of 198 and 462 in $R_1$ from [stages A and B](../bothDV/README.md#proof). Keep the individual lengths, clipping, mixed prices in the large regions and singleton credit from [the comparison at 39 moduli](../markSmall60V/README.md). Mark 462 throughout $R_1$ for high and pure terms by [the rectangle rule](../markRightFV/README.md#the-rectangle-of-462) with $g=2$, $n=0$, $T=W_1$. Here $b\le4$ and $2v_7\le1$. No other mark, lift reduction or mixed intersection credit is added.

Change just one **ordinary** small-region test domain in each comparison. The [weighted test in region 3](../fifth180V/weighted3.md) keeps exactly its previous domain and prices. Each ordinary domain is selected once for its entire set of caps and orders. Keep the same physical placements throughout. The small-region price addresses retain only the parity and applicable region.

| Stage | Region | Original row counts and widths | New row counts and widths | Lists |
|---|---:|---|---|---|
| N | 3 | $27\times35+27\times3$ | $27\times35+27\times4$ | [N](weights.gz) |
| R | 5 | $41\times47$ | $42\times47$ | [R](rows.gz) |
| C | 5 | $41\times47$ | $41\times48$ | [C](wide.gz) |

For these domains use the [ordered widths](../columns1100/README.md#simultaneous-rows-and-columns) and [refined high profile](../trim162/README.md#improving-the-high-cost-on-partial-rows). In each ordinary test the mixed comparison sorts within each row before compressing the rows, so the chosen columns need not be identical in different rows. Recompute the demand, histogram of mixed activities and high coefficients. For a listed pure modulus $m$ and the new decreasing width sequence $w_i$ the upper charge is

```math
\frac{1}{\operatorname{lcm}(m,P)}
\sum_{i=1}^{243/\gcd(243,m)} \min\big(w_i,256/\gcd(256,m)\big)
```

with zero padding and upward rounding. The 27 pure prices in N are unchanged. The six reserved labels remain outside the list. All other tests and the common high estimates apply unchanged.

## Paying for exceptions

In the chosen ordinary test domain, suppose that omitting the six reserved classes leaves at most $k$ cells containing any uncovered integer. Cover these exceptional cells directly by their starting mass. Each costs at most $1/P$ in this test, since its low-coordinate fibre has subprobability mass at most one. This is the [exception argument for 162](../trim162/README.md) applied to a set of cells. No mixed order or high schedule changes. The other domains still avoid the six classes.

Let $B$ be the sum of the base and credit floors at scale $10^{15}$, $W$ the total weight of the regional tests and $w$ the weight of the modified ordinary tests. Necessarily

```math
k\ \ge\ \left\lceil \frac{B P W}{10^{15}w}\right\rceil .
```

For the three stages write $N,R,C$ for these ceilings in the same tag. The [calculation](fast.txt) gives minima 1, 27 and 11. In particular none of the larger domains can be selected with zero exceptions.

## Private cells

Region 3 starts with 27 wide rows of width 48 and 27 narrow rows of width 16. The narrow rows use only columns congruent to 11 modulo 16. The binary deletions of 96, 192 and 256 cost at most eight, four and one columns on every row. Each applies uniformly throughout its occupied columns in this region. A missing deletion, overlap, or column outside the narrow family would leave at least four columns on every narrow row. This is impossible by N. Hence the thirteen columns are disjoint, and the wide rows retain exactly 35 columns.

For N restore a single deleted column in each narrow row. Choose independently in each row a deleted column whose cell is not private whenever possible. Each restored cell is occupied by just one of the six reserved labels. Thus the number of exceptions is exactly the number of narrow rows on which **all thirteen** cells are private. There must be at least $N$ such rows.

Region 5 starts with 54 rows of width 48. Since the column of 256 is 11 modulo 16 it meets every row, leaving 47 columns. Among these columns a class at 108, 162 or 486 occupies either a whole row or none of it. Indeed all columns agree modulo 4. The classes occupy at most nine, three and one rows respectively. If the total number of distinct rows lost were less than thirteen, the R domain would have no exceptions. Thus equality holds with no overlap. Restore any one deleted row on its 47 columns. Every exception is a private cell of the unique class on this row, giving at least $R$ each time.

For C restore the column of 256 on the other 41 rows. Every exception is a private cell of 256, giving at least $C$ of them. These counts apply to the original cover, since the argument only changes test domains. The indicated cells are all distinct. Taking the minimum of $13(N+R)+C$ over the twelve tags gives 377 at `3DS0`.

## Verification

The [verifier](check.py) uses 4,404 regional tests in 36 comparisons. The [fast](fast.txt) and [signed](signed.txt) ceilings agree. The [audit](audit.py) checks the occupied fine blocks, independent high expansion, pure prices, [1,132,992 projected addresses and 91,908 physical cells](audit.txt) with multiplicity. A [literal integration](review.py) checks the [clipped prices](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
