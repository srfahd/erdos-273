# Two rows and two columns of private points at 100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42 respectively. Write $a_m$ for the original residue at $m$. Let $G$ be [the common digit of 70 and 210 modulo 5](../unionR1L/README.md).

1. Both 28 and 100 have private points in both progressions.
2. The private points of 100 occupy both lifts of its residue modulo 4 to residues modulo 8, taking the two progressions together.
3. At 7 the four digits of 28, 42, 70 and 210 are pairwise distinct. At 5 the following disjunction holds.

$$
a_{30}\equiv a_{60}\pmod5\qquad\text{or}\qquad a_{100}\equiv G\pmod5 .
$$

## Comparisons

Use [the unique surviving orientation](../side555T/README.md) with its charge locations. In its coordinates the quarter of 40 is $q\bmod4=1$. Both 60 and 100 have odd $q$, and 28 has even $q$. Neither 250 nor 126 has a prescribed position. Apply the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) under each of the six possible failures of the first two assertions.

* For `m-i` suppose that $m$ has no private point in $R_i$, with $m=28,100$ and $i=0,1$. Remove this label from the whole of region $i$.
* For `100-Q1` and `100-Q3` suppose that the indicated quarter of 100 has no private point in either region. Delete this part in both regions. In tests wholly contained in this quarter set the price of 100 to zero. Retain its full price in all tests straddling this quarter.

The other classes cover each removed trace. In both types of test remove the physical contribution everywhere on the deleted part, including in the computation for straddling tests. Let $I_m$ indicate physical presence on a large region after removal, so that before removal $I_{28}=[q\text{ even}]$ and $I_{100}=[q\text{ odd}]$. Use the following lengths.

$$
1000a=200+240[z=0]+200[q\bmod4=1]+200[z=1][q\text{ odd}]+40I_{100},
$$

$$
7b=z+I_{28},\qquad 11c=1+z .
$$

Use the high and pure correction of [the S comparison](../side555T/README.md#s-files) with $d_*=2+[z=1][q\text{ even}]$. In the two quarter comparisons decrease this by one on the quarter of 40. Indeed [40 has private points in both progressions](../both40/README.md). In region 0 its digit differs from 30, and in region 1 it differs from 60 since their residues agree modulo 4. In both cases the three active digits of 10, 40 and the relevant third class are distinct, and none is $G$. This leaves at most one available digit off $G$ on that quarter. Retain all other terms as in the S comparison.

The [audit](audit.txt) covers 756 regional tests and recomputes 12,204 physical entries. The minimum normalized floors in units of $10^{-15}$ are 1112618691 in the [fast run](fast.txt) and 1112618692 in the [signed run](signed.txt). The six positive comparisons prove the first two assertions.

## Digit consequences

If 28 agreed with 42 modulo 7, 42 would cover all of its trace in $R_1$. The other differences at 7 follow from [the two private halves](../twins555T/README.md) and disjointness of 70 and 210.

The digit of 100 differs from those of 10, 30 and 60, since any agreement would cover the whole class or its trace in one progression. Here 100 and 60 agree modulo 4. It differs also from 40, since agreement would cover the whole quarter of 100 on the quarter of 40, in both progressions. Furthermore $a_{100}\not\equiv a_{150}\pmod{25}$ since [150 lies with 30](../loc150allL/README.md) and agreement would cover the trace of 100 there.

If 30 and 60 have different digits, then 10, 30, 60, 40 and $G$ use five different digits. This follows from the differences proved above and the [separation from 40](../side555T/README.md) and [from 60](../twins555T/README.md). Only $G$ is available for 100. This proves the disjunction.

## Four cells modulo 600

Record the occupied cells of private points of 100, with two rows for the progressions and two columns for the lifts modulo 8. Each cell is a single residue modulo $\operatorname{lcm}(6,8,100)=600$. All rows and columns are nonempty. **If 600 is absent, all four cells must be occupied.** Otherwise there is a row with a single occupied cell. Inserting 600 on it destroys all private points of 100 in that row. This is admissible since 601 is prime and the frame, word and geometry are unchanged.

If only two cells are occupied they form a diagonal and 600 has a private point. Indeed removing a redundant 600 can create private points of 100 in at most one further cell, contradicting the preceding assertion.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
