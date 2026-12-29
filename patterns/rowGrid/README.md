# One common row on a fibre of the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. Assume 210 lies in $R_0$. Thus [150 lies in the progression of 30 and 126 in the progression of 42](../jointR0/README.md), and 70 and 210 have a [common digit at 5](../unionGrid/README.md), denoted by $G$.

Use the [fibre and eligibility conventions](../cellGrid/README.md#conditional-theorem). A fibre is a residue class modulo $M=2^a3^b$ with $a\ge3$, $b\ge1$ and $M$ divisible by the binary and ternary parts of every modulus in the finite cover. An eligible label is present, in the mixed list and of type 5, 7 or 35 after removing all factors of 2 and 3. It is active on the fibre if its binary and ternary conditions hold throughout.

**In all 35 geometries there is a fibre inside $R_0$ on which the following properties hold simultaneously.** Count its active eligible labels of types 5, 7 and 35 by $r,t,k$ respectively.

* Every active eligible label has a private point on the fibre.
* All $k$ cell labels of type 35 use digit $G$ at 5. Their digits at 7 are distinct and avoid those of all $t$ singleton labels of type 7. In particular $2\le k\le 7-t$.
* The $r$ singleton labels of type 5 use distinct digits outside $G$. **Each has at least $k$ private points with pairwise distinct digits at 7** on the fibre. They include 10 and 30, so $2\le r\le4$.
* For every singleton of type 7 there is a private point on the fibre with digit $G$ at 5, or at least two private points with distinct digits at 5 outside $G$. When $r\ge3$, every such singleton has a private point with digit $G$.

In particular, every eligible cell label using a digit different from $G$ must be inactive on this same fibre. If 420 lies in $R_0$ and differs at 5 from 210, the fibre avoids its half modulo 4. If 280 also differs at 5 from 210, the fibre must simultaneously avoid its quarter modulo 8.

## A distinct-row test

As in [the grid argument](../cellGrid/README.md#local-replacement), write $U(B)$ for the pairs of digits at 5 and 7 attained on a fibre $B$ by integers not covered by the ineligible classes. A row is a fixed digit at 5 and a column a fixed digit at 7. The actual active eligible labels give a covering of $U(B)$ by $r$ rows, $t$ columns and $k$ cells. In $R_0$ there are always at least two cell labels, 70 and 210.

On **some** fibre $B$ in $R_0$, the same numbers of rows, columns and cells cannot cover $U(B)$ if the cells must include two on different rows. Suppose otherwise. On each fibre in $R_0$ choose such a covering. Assign the two cells on different rows to 70 and 210 and the rest of the choices to the other labels of their respective types. Keep all labels unchanged outside $R_0$. These local lists still give coverage.

Apply the [distinct-digit comparison in 555T](../unionR0/README.md#proof) and [the other 34 geometries](../unionGrid/README.md#proof). The only required relation on the eligible digits in $R_0$ is that the two marked digits at 5 are distinct. At each binary and ternary point the union then has precisely one extra condition at 7 on each of its two digits. The digit at 7 may depend on the digit at 5. The union mass bound, enlargement and strip coefficients depend only on the compulsory lengths and caps. The lengths counted with multiplicity are unchanged, and the length at 5 is still independent of the ternary position. Region 1 retains the original target of 70. There is no comparison of its digit at 5 across binary and ternary points. As in [local replacement](../cellGrid/README.md#local-replacement), all supports on these axes, projected addresses, row deletions, high labels and high budgets are preserved. Thus the same positive comparisons contradict coverage, proving the claim.

## Cell count and private points

Take this fibre and write $U=U(B)$. For any $5-r$ rows $X$ and $7-t$ columns $Y$ put $h=|U\cap(X\times Y)|$. We have $r<5$ and $t<7$, since otherwise a covering with the required pair is immediate. The decisive condition is

```math
h\ge k,\qquad h=k\quad\Longrightarrow\quad
U\cap(X\times Y)\text{ lies on one row}.
```

Indeed the complementary rows and columns can be used as the singleton choices. If $h<k$, a spare cell can be put on a different row from a required one. If $h=0$, use arbitrary cells on two different rows since $k\ge2$. If $h=k$ with two rows represented, use the required cells themselves. Conversely, any covering with the distinct-row condition gives one of these alternatives, enlarging the chosen singleton sets to their prescribed sizes if needed.

Every active eligible label must have a private point on $B$. If a cell label has none, its position can be used freely to give the distinct-row pair with another cell. If a singleton has none, assign its position to a row or column covering any one of the cell labels. This frees that cell and again permits the pair. Both operations preserve coverage by the other labels and the new choices.

In particular the actual singleton rows are distinct and the same holds for the singleton columns. Use their complements $X,Y$. The original $k$ cells are distinct, outside these singleton rows and columns, and belong to $U$. They exhaust $U\cap(X\times Y)$. Thus all lie on one row, necessarily $G$ because 70 is among them.

## Exchanging a row or a column

For an actual singleton row $x$, replace $G$ in $X$ by $x$ and keep $Y$ unchanged. This removes all $k$ cells of the intersection. Its new size is at least $k$, so at least $k$ different columns of $Y$ meet $U$ on row $x$. Each gives a private point of the singleton, since the column has no singleton and all cell labels lie on $G$.

Now fix a singleton column $y$ and replace any one of the $k$ occupied columns of $Y$ by $y$. This time $k-1$ original cells remain, all on $G$. Thus at least one row of $X$ meets $U$ on $y$. Each such row gives a private point of this column, since no cell label is on a singleton column. **If exactly one row meets $U$ there, it must be $G$** by the equality clause and $k-1\ge1$. Consequently a column without a private point on $G$ needs two distinct rows outside $G$ in $X$. There are just $4-r$ such rows. This proves the final assertion, including the case $r\ge3$.

## Finite control

The [check](audit.py) tests the distinct-row condition on every possible row count vector of the remaining grid. It also checks the row and column exchanges on all possible incidences relevant to the two inequalities. The [transcript](audit.txt) records the cases. No new weights enter.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
