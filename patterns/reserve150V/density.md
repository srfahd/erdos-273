# Private residues of 100 and 150 when eight moduli occur

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the distinct-digit hypotheses](distinct.md#conditional-theorem) and suppose exactly eight of the seventeen moduli occur. Count residues modulo $25200$ of private points in $R_0$. **At least 74 belong to 150, at least 34 to 100 and at least 114 to the two classes together.**

Let $H$ be the half of 28 and $K$ the other odd half. Write $G$ for the digit of 70 modulo 5 and $F$ for the common digit of 100 and 150. The five digits have the [names](../private32V/README.md#conditional-theorem) $10,30,40,60,F$. We have $G=60$ or $F$. Indeed 70 [differs from 10 and 30](../both70/README.md), and [fullness](distinct.md) of $B$ gives a private point of 70 in the quarter of 40 in $R_1$, excluding $G=40$.

## A six-column bound

In a quarter of $R_0$ consider 150, or 100 when the quarter lies in $K$. Its trace is one class modulo 600. As in [the trace construction](README.md#covering-one-trace), this gives two eighths, three thirds and seven columns at 7. Fix six columns with the property that **after every choice of additions of absent classes from $S$ at least one private residue of this label remains in these six columns**. Write $h$ for the lower bound below on the initial number of private residues within them.

Use [the six counts of absent labels](README.md#conditional-theorem). Select any $b$ distinct eighths and $t$ distinct thirds. The first two groups cover them throughout. This leaves $u=2-b$ eighths and $v=3-t$ thirds. In each of the six columns mark the positions in the $u\times v$ rectangle that were private before the additions. The resulting six sets cannot all be covered with the remaining counts $(w,a,c,n)$ of whole columns, binary strips, ternary strips and single points. Otherwise insert the corresponding classes. They cover every old private residue in the six columns, and insertions create no new ones.

Let $d$ be the smallest total size of six subsets of this rectangle that cannot be covered from that inventory. Thus every choice of the initial $b,t$ strips leaves at least $d$ marked positions. Averaging over all such choices retains a fraction $uv/6$ of the marks. Hence the six columns initially had at least
```math
h=\left\lceil\frac{6d}{uv}\right\rceil
```
private residues.

To compute $d$, list each of the $2^{uv}$ subsets and its possible costs to cover one column. One whole column always works. Otherwise select zero or one binary strip and any subset of the ternary strips. If at most one position is left, use that many single points. This suffices since $a\le1$ and $n=1$. Drop costs dominated coordinatewise by another. Subsets with the same list of undominated costs are interchangeable for feasibility, so keep the smallest size in each list. Enumerate multisets of six lists. For each list in turn, try each affordable cost and subtract it from the inventory. All six columns can be covered exactly when some chain of these choices reaches the empty multiset. The minimum size over unsuccessful multisets gives $d$.

## Application in each half

* In a quarter of $H$, omit the column of 28. The other six always have a private point of 150 by [the four-quarter theorem](../fullA111V/README.md).
* In a quarter of $K$ with $G=60$, omit **any** one column. The [two-column argument](all156.md#two-private-columns) applies to both 100 and 150 after every addition, using only the agreement at 5 between 70 and 60 and the four-quarter theorem. Thus for each label all seven choices give at least $h$ private residues in the remaining six columns. Each private residue occurs in six counts. Put $k=\lceil7h/6\rceil$, a lower bound per label on this quarter.
* In a quarter of $K$ with $G=F$, omit the column of 70. This cell covers that column on both traces. Each of the two active lifts must have a private point on a [first witness](../liftR1/README.md#private-columns-in-the-progression-of-30) even after additions, giving at least $h$ residues per label. In this case [150 has 60 private residues on $H$](distinct.md).

For $G=60$ we obtain $2h+2k$ for 150 and $2k$ for 100. For $G=F$ the corresponding numbers are $60+2h$ and $2h$. The private sets are disjoint since both moduli divide 25200. The [eight profiles](distinct.txt) give the following bounds in order. A dash indicates [an excluded digit assignment](distinct.md).

| Profile | $d$ | $h$ | $k$ | 150 if $G=60$ | 150 if $G=F$ |
|---|---:|---:|---:|---:|---:|
| (0,0,3,1,4,1) | 17 | 17 | 20 | 74 | 94 |
| (0,1,2,1,4,1) | 11 | 17 | 20 | 74 | 94 |
| (0,1,3,0,4,1) | 12 | 18 | 21 | 78 | — |
| (0,1,3,1,3,1) | 12 | 18 | 21 | 78 | — |
| (1,0,2,1,4,1) | 12 | 24 | 28 | 104 | 108 |
| (1,0,3,0,4,1) | 12 | 24 | 28 | 104 | 108 |
| (1,1,1,1,4,1) | 10 | 30 | 35 | 130 | 120 |
| (1,1,2,0,4,1) | 10 | 30 | 35 | 130 | 120 |

## Verification

Run the [finite calculation](density.py) and compare with its [transcript](density.txt).

~~~sh
python3 -B density.py | diff -u density.txt -
~~~
