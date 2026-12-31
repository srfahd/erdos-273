# Restoring the two small regions when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the theorem on distinct thirds](../thirdX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

Use [transformed coordinates](../gridDV/README.md#the-small-parity). A cell is a residue modulo $P=256\cdot243=62208$. It is private to a class if some integer in it belongs to that class alone. Put

```math
J=\lbrace432,576,1152,1296,2592,3456,3888,10368\rbrace.
```

**The six reserved classes and the members of $J$ have at least 1,621 distinct private cells on the small parity.**

* In region 3 the classes at 96, 192 and 256 occupy thirteen disjoint columns modulo 256 with at least 669 private cells. The twelve columns of 96 and 192 are all 11 modulo 16. The column of 256 can still be in another family.
* In region 5 the classes at 108, 162 and 486 occupy thirteen disjoint rows modulo 243. Outside the column of 256 they have at least 569 private cells. Every one of these rows has at least five.
* At least five members of $J$ occur on the small parity, including 432, 576, 1152 and 1296. Together the small members of $J$ have at least 372 private cells. The classes at 432 and 576 are disjoint, and so are 432 and 1296, and 576 and 1152. The classes at 576 and 1152 are both disjoint from 256. In region 3 any of 432, 576 and 1296 placed there has residue 7 modulo 8.

## Three tests on the small parity

Use the [thirteen lists of placements](../outsideX/README.md#the-first-exclusion) and their physical marks. Set the transformed residue of 270 to 5 modulo 6 and retain the exclusion of region 3 for 540. Put [336 at 4 modulo 12](../half336X/README.md). By [the distinct thirds](../thirdX/README.md) keep only $y=1$. Indeed the two thirds in the progression of 42 outside the third of 126 and 378 may be interchanged along with all their descendants. No other prescribed ternary address in that progression distinguishes them. Keep the original truncation of the count at 7 to four, even where five individual conditions are available.

Use the [restoration argument](../restore112DV/README.md#three-comparisons) with the following ordinary domains. The [weighted comparison in region 3](../fifth180V/weighted3.md) keeps exactly its original domain in all cases. The three stages use the same physical placements.

| Stage | Ordinary region 3 | Region 5 | Classes restored |
|---|---|---|---|
| S | $27\times35+27\times3$ | $41\times47$ | None |
| G | $27\times48+27\times16$ | $41\times47$ | 96, 192 and 256 in region 3 |
| F | $27\times35+27\times3$ | $54\times47$ | 108, 162 and 486 in region 5 |

For G take the entire free grid of region 3. For F take any 47 free columns in region 5 avoiding the class of 256, on all 54 rows. Fix these domains for every ordinary test in the corresponding stage. Recalculate the demand, ordinary mixed histogram, pure upper prices and refined high profile using the [ordered widths](../narrowDV/README.md#three-comparisons). The six reserved labels are still omitted from the prices.

In stages G and F count cells of the enlarged domain where some integer loses coverage when the three restored classes are removed. Each such exception can be paid for by its entire starting mass $1/P$ in the ordinary test. The other domains still avoid the six classes. With total regional weight $W$, weight $w$ of the enlarged ordinary test and base plus intersection floor $B$ at scale $10^{15}$, the number of exceptions is therefore at least

```math
\left\lceil \frac{B P W}{10^{15}w}\right\rceil .
```

## Disjointness and private cells

In G at least 669 exceptions are needed. A column in family 11 modulo 16 meets 54 rows, and either of the other two families meets 27. The three labels can occupy only eight, four and one columns respectively. Losing even a single column through absence or overlap would leave at most $12\cdot54=648$ exceptions. If 96 or 192 were outside family 11 it would lose at least $4\cdot27$ of the possible 702 cells. Both are therefore in this family. If 256 is outside it, at most 675 cells are available, so it too belongs to family 11 in tags with a bound above 675.

Every exception is now private to its unique restored class. In particular 96, 192 and 256 respectively have at least $669-5\cdot54=399$, $669-9\cdot54=183$ and $669-12\cdot54=21$ private cells in region 3.

In F at least 569 exceptions are needed. Since every free column is 3 modulo 4, each of 108, 162 and 486 meets full rows or none of them. They have at most nine, three and one rows respectively. A loss of one row would give at most $12\cdot47=564$ exceptions. Thus all three classes are present with disjoint rows, and again every exception is private. Even after allowing the other twelve rows their full 564 cells, each row must still supply five. The three classes have at least 381, 99 and 5 private cells respectively, by subtracting the capacities of the other classes.

## The eight pure labels

Use S with the [simultaneous exposure argument](../restore112DV/README.md#accounting-for-the-other-eight-pure-classes). Let $W_z$ be the weight of the tests in each small region $z$, including the weighted test, and put $L=\min(W_3,W_5)$. Measure savings in units of $L/P$ before normalizing by $W$. Their total is at most

```math
D=\frac{-B W P}{10^{15} L}<24.
```

For $m\in J$ let $f_m(r)$ denote its cumulative price in units of $10^{-16}$ at an allowed address modulo 144. The [verifier](check.py) checks $m f_m(r)\ge10^{16} W_z$ for every allowed address in each small region $z$. A placement outside both small regions, including an absence, saves at least

```math
s_m=\frac{P}{10^{16}L}\left(\max_r f_m(r)-
 \max\left(\lbrace0\rbrace\cup\lbrace f_m(r): r\bmod6\notin\lbrace3,5\rbrace\rbrace\right)\right).
```

Both maxima use only allowed addresses. The zero covers the case of no such address in the second maximum.

Let $A$ be the subset present on the small parity and $I=\sum_{m\in A}P/m$. Remove those classes and pay only for cells containing integers that lose coverage. Each exposed cell in region $z$ costs at most $W_z/P$. All members of $J$ divide $P$. Thus the number of incidences lost relative to $I$, including overlaps, is at most

```math
K=\left\lfloor D-\sum_{m\in J\setminus A}s_m\right\rfloor .
```

At most $K$ exposed cells have multiple incidences. The others are private, giving at least $I-2K$ private cells. Testing all 256 membership patterns and excluding negative budgets gives the claims on the members of $J$. Their private cells are distinct from those counted in G and F because all fourteen moduli divide $P$. Adding the three bounds within each tag gives a minimum of 1,621 at `0XL20Ox1`.

An intersection of two small members $m,n$ of $J$ would cost at least $P/\operatorname{lcm}(m,n)$ units by duplicate incidences. The same applies to meeting a reserved class, since the intersection is then unexposed. For the five pairs $(432,576),(432,1296),(576,1152),(576,256),(1152,256)$ the costs are 36, 48, 54, 27 and 27 respectively. Each exceeds the budget.

In region 3 a class in family 11 modulo 16 at 432 or 1296 would lose twelve columns to 96 and 192 on each of its nine or three rows, respectively. At 576 in this family the [weighted test](../fifth180V/weighted3.md) assigns weight at most one half throughout the class. In place of 108 cells this permits charging at most 54 for that test. If its weight is $W'_3$, the saving is at least $54W'_3/L\ge24$ by the verifier. These three moduli therefore occupy family 7 or 15 modulo 16 if in region 3.

## Verification

The [verifier](check.py) uses [21 new lists](weights.gz), seven per stage. For each of the six tags with 180 on the half of 28 in the progression of 30, S reuses the [earlier list](../outsideX/weights.gz) and G and F use their corresponding O lists with recalculated coefficients. The 39 comparisons use 5,719 regional tests with multiplicity. The [fast](fast.txt) and [signed](signed.txt) minima coincide. The [audit](audit.py) checks [1,227,408 projected addresses and 107,514 physical cells](audit.txt), the pure prices and the high profiles. The [independent price review](review.py) checks [46,013 prices in 89 clipped tests](review.txt).

After reproducing [the support table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
