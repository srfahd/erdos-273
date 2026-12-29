# Private points on the half of 28 and a grid of 35 cells

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. Let $H$ be the half of the odd integers occupied by 28, that is, its residue modulo 4.

Choose $M=2^a3^b$ with $a\ge3$ and $b\ge1$, large enough to contain the binary and ternary parts of every modulus in the finite cover. Use the [fibre and eligibility conventions](../quarter280/README.md#conditional-theorem). A fibre is a residue class modulo $M$. A label of the cover is active there if its binary and ternary conditions hold throughout. Eligible labels belong to the mixed price list and have remaining factor exactly 5, 7 or 35 after removing all factors of 2 and 3.

**There is a fibre in $H$ in which 70, 28 and every other active eligible label have private points.** In particular 70 has a private point on the half of 28, even if classes involving high primes are allowed to cover points on that half.

**There is also a fibre in the progression of 210 in which 70, 210 and every other active eligible label have private points.** In this second fibre, if 210 lies in $R_0$, the classes at 10 and 30 each have at least two private points with different residues modulo 7. The same holds for any other active eligible label of type 5 in that fibre.

The two fibres may differ. The assertions hold in all 35 geometries. We prove them together with a refinement of [the simultaneous restrictions for 280 and 420](../quarter280/README.md).

## Local replacement

Fix a fibre $B$. In the grid $\mathbb Z/5\times\mathbb Z/7$, call a fixed digit at 5 a row and a fixed digit at 7 a column. Define $U(B)$ to consist of the pairs of digits attained by **at least one** integer in $B$ not covered by the ineligible classes. This definition retains the full effect of all those classes, including every class involving a high prime. Count the active eligible labels of types 5, 7 and 35 by $r,t,k$ respectively. Such labels cover whole rows, columns and individual cells on the fibre. Hence $U(B)$ is covered by the $r$ rows, $t$ columns and $k$ cells chosen by their digits.

Consider a positive comparison which omits one label of type 35 on a specified set of fibres and maintains all other supports in the binary and ternary coordinates. Suppose the only possible relation required among the eligible digits on that set is the following pair condition. Where used, two specified remaining labels of type 35 must have the same row and different columns.

**On at least one of the specified fibres, $U(B)$ cannot be covered by any $r$ rows, $t$ columns and $k-1$ cells with the required pair condition, if any.**

Indeed otherwise use the covering choices separately on each specified fibre. Assign the selected rows, columns and cells to the remaining labels of those types, respecting the marked positions if the pair condition is required. Unused positions may be filled arbitrarily subject to that condition. All integers of the fibre are still covered. Keep the original conditions elsewhere.

This argument applies to the comparisons below for the same reason as [the variation of digits within fibres](../quarter280/README.md#retaining-the-local-comparisons). They condition on the binary and ternary coordinates before evaluating the low bounds. At each point the labels, types, compulsory individual lengths counted with multiplicity and required marked pair are precisely those in the comparison. Every binary and ternary support, including the orientations of 28, 40, 60 and 100, is the one used by that comparison. Thus the local bounds, compression, single projected addresses and unchanged high budgets give the same contradiction. The substitutions neither change the underlying cover used for the high estimates nor require global residue classes with the reassigned digits.

## Four applications

| Comparison | Omission and specified fibres | Required pair there |
|---|---|---|
| [Shortening 70](../halfGrid/README.md) | 70 on $H$ in $R_0$ and $R_1$ | None |
| [Missing 210](../even210/README.md) | 210 in its progression modulo 6 | None |
| [Missing 280](../odd280R/README.md) when 210 lies in $R_0$ | 280 in its quarter modulo 8 in $R_0$ and $R_1$ | 70 and 210 in $R_0$ only |
| [Missing 420](../odd420R/README.md) when 210 lies in $R_0$ | 420 in its residue modulo 12 | 70 and 210 in $R_0$ only |

For the first line the comparison uses the [lift of 70 to modulus 140](../halve70/README.md#the-exact-replacement) on the opposite half from 28. This is precisely the support left by omission in $H$. Agreement modulo 7 with 28 was one sufficient reason for coverage after shortening. The comparison itself only uses the new support and low type of the lift. The replacements above give another sufficient reason if the reduced grid covers exist everywhere. On the other half, 70 is kept unchanged. The odd progression in the class at 6 needs no further coverage.

For 210 there is one marked label, 70. Its individual digit conditions are allowed to vary. For 280 and 420 the comparisons use the [common digit at 5 of 70 and 210](../unionGrid/README.md) only in $R_0$. Each of these three omissions leaves the specified label absent in the large regions. A nominal small address is allowed. Actual coverage of the small regions is unchanged since the omitted label was odd.

## Counting cells

On the fibre given by local replacement, $r<5$ and $t<7$, since otherwise the whole grid could be covered after omission. Take any $5-r$ rows $X$ and any $7-t$ columns $Y$, and put

```math
h=|U(B)\cap(X\times Y)|.
```

The complementary rows and columns could be chosen for the $r+t$ singleton positions. Without the pair condition one must have $h\ge k$. With the pair condition, where $k\ge3$, the only additional possibility is $h=k-1$ with these cells in **pairwise distinct rows**. Indeed with at most $k-2$ cells one can complete a pair by adding a second cell on an occupied row, or use any pair when the remainder is empty. With $k-1$ cells and a repeated row the marked pair may be assigned to two cells of that row.

### Without a pair

Every active eligible label has a private point on the fibre. Otherwise discard one with none there. If its type is 35 we already have a reduced covering. If its type is 5 or 7, assign its position to a row or column containing a chosen type 35 cell and discard that cell instead.

Consequently the original singleton rows are distinct and the original singleton columns are distinct. Take their complements $X,Y$. Then the $k$ original cell labels occupy $k$ distinct cells of $U(B)\cap(X\times Y)$, and they exhaust this intersection. Let $d$ be the largest number of these cells on any one row. Exchange that row in $X$ with the row of any active singleton of type 5. The lower bound $h\ge k$ shows that at least $d$ cells of $U(B)$ lie on this singleton row in columns of $Y$. Each such cell witnesses a private point of the singleton, and the residues at 7 are distinct. The analogous statement holds for columns.

The first two lines of the table now prove both simultaneous assertions. If 210 lies in $R_0$, the second line has at least two cells on one row, since the original 70 and 210 share a digit at 5 and differ at 7. The labels 10 and 30 are active singleton rows there. This gives the stated multiplicity.

### With a pair

The [earlier private point conclusions](../quarter280/README.md#proof-by-omission-on-each-fibre) hold on this very fibre. Indeed each failure there gives a reduced grid covering by the indicated local replacement. In particular all eligible singleton labels have private points. If the omitted label shares the common digit $G$ at 5, all $k$ cell labels have private points too.

Suppose the omitted label differs from $G$ in $R_0$ and one of the two marked labels lacks a private point here. All other $k-1$ cell labels have private points. Thus with $X,Y$ the complements of the original singleton rows and columns, these $k-1$ labels occupy distinct cells and exhaust $U(B)\cap(X\times Y)$. By the counting criterion they must occupy distinct rows. In particular

```math
k-1\le 5-r.
```

Hence **all** active eligible labels have private points in the witnessing fibre if $r\ge3$ and $k\ge4$. The same follows if any other active cell label outside the omitted label and the marked pair uses the digit at 5 of the omitted label or the common digit $G$.

If instead the omitted label lies on $G$ and the witness is in $R_0$, the row $G$ contains $d\ge3$ cell labels, including 70, 210 and the omitted label. All $k$ cell labels have private points. Exchange $G$ in $X$ for any actual singleton row with $n$ cells of $U(B)$ over $Y$. Then $h=k-d+n\ge k-1$. Equality would give $n=d-1\ge2$, contradicting the distinct-row requirement for equality. Thus **each active singleton at 5 has at least $d$ private points with different residues at 7** on that fibre, including 10 and 30.

## Finite control

The [check](audit.py) enumerates all row counts of a remaining grid, verifying the capacity formula for ordinary cells and for a required pair. It tests singleton exchanges for both axes and the supports for the four omissions. The [transcript](audit.txt) records the cases. No additional optimization or weight selection is needed.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
