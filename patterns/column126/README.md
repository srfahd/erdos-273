# A private column in the third of 126

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and geometry `555T`. In the original coordinates write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. By [the placement of 126](../force126T/README.md) the class at 126 lies in $R_1$. The argument below also applies in all [35 geometries](../loss0100/README.md#geometry) when 210 lies in $R_0$, using [the corresponding placement theorem](../jointR0/README.md#conditional-theorem). The projection of 126 modulo 18 is one of the three thirds of $R_1$. Each third consists of three ninths, the progressions modulo 54 within it.

**On one fibre in this third, 42, 126 and every other active type 7 label have simultaneous private points.** Use the [fibre, type and lift conventions](../liftR1/README.md#two-tests-on-the-same-grid). The private points lie on the same binary and ternary fibre but are distinct integers. These additional restrictions hold in every orientation.

* If 630 is absent or outside $R_1$, each active type 7 label on the witnessing fibre has private points in at least **two different rows modulo 5**.
* If 378 is absent or outside $R_1$, witnesses exist in **at least two different ninths**. If both 378 and 630 are absent, both witnesses meet the two-row requirement. The same holds when the classes present among 378 and 630 are all contained in one residue modulo 126 outside $R_1$. Without this compatibility, the witness for 630 need not be either of the witnesses for 378.
* If 210 lies in $R_1$ and both 280 and 420 are active on the witnessing fibre in the quarter of 40, at least **two** of the four positions at 70, 210, 280 and 420 occupy distinct cells outside all active type 5 rows and type 7 columns. If 630 is absent or outside $R_1$, the bound increases to **three** there, with at least two of these four labels having private points there. In this latter case the bound of two distinct cells holds in any quarter where all four positions are active on the witness.
* If 210 lies in $R_0$ and both 280 and 420 are active on the witnessing fibre in the quarter of 40, then with 630 absent or outside $R_1$ at least two of 70, 280 and 420 occupy distinct cells outside the singleton rows and columns. At least one of the three has a private point there.

These results apply without any assumption of agreement or disagreement of 70 and 210 at 5.

## Removing a column

Use the [grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid), writing $r,t,l,k$ for the numbers of active rows, columns, lifts and cells. In the third of 126 one has $t\ge2$ and $k\ge1$, since 42, 126 and 70 are active. When 210 is in $R_1$ we have $k\ge2$. Only when 150 lies in $R_0$ and 210 in $R_1$, require the following relation on **two** of the positions of type 35, to be assigned to 70 and 210.

* If the original 70 and 210 agree at 5, use two cells on one row with distinct columns. The original columns differ by [necessity of 210](../even210/README.md#conditional-theorem).
* If the original 70 and 210 differ at 5, use two cells on different rows.

Let $b=0$, or allow $b=1$ when 630 is absent or outside $R_1$. On a witnessing fibre the set $V$ defined in the grid construction admits **no** covering by $r$ rows, $t-1$ columns, $l$ lifts and $K=k+b$ cells subject to this relation. Unneeded positions may be filled arbitrarily subject to the same relation.

For $b=0$ use the comparisons omitting 126 from $R_1$. For $b=1$ put 630 on the projection of 126 modulo 18, retaining both digits at 5 and 7 as local choices. This gives one extra type 35 position on precisely the third of 126. Use 126 over any old class at 630 by projection, otherwise give it a nominal address outside $R_1$. These operations preserve coverage outside the third. The possible old class at 630 was outside $R_1$, and $630=5\cdot126$.

If every fibre in that third admitted a covering of the indicated kind, assign the chosen low conditions separately on each fibre. Keep all other low conditions in $R_1$ unchanged. Each fibre remains covered, and any required relation on 70 and 210 holds throughout $R_1$. The possible placements of 150 and 210 are exhaustive by the parity results for [150](../odd150all/README.md) and [210](../even210/README.md). If 210 is in $R_0$, apply [comparison O](../jointR0/README.md#two-comparisons), which marks only 70 in $R_1$. If both 150 and 210 are in $R_1$, use [the two ordinary targets](../bothR1/README.md#proof) there, which permit any pair of digits with the prescribed individual lengths. Neither comparison requires a relation in the modified third.

This leaves 150 in $R_0$ and 210 in $R_1$. Such local lists contradict the following comparisons.

1. For different rows use [the two distinct digits](../union126/README.md). Their union offers one extra target at 7 on either digit. Neither the mass of the enlarged event nor its price requires the values of those two digits to be the same on different fibres.
2. For the common row, if either 280 or 420 is absent or even, use [the placement alternative](../pairSmall/README.md), cases U or R. A 420 in the progression covered by 6 may be dropped and given a nominal small address. Thus the remaining comparisons may assume 280 odd and 420 in one of $R_0,R_1$.
3. Still for the common row, use [the cases X, S and Z](../sameSmall/README.md) when 250 is absent or even, or 270 is absent or outside $R_0$. An inactive 270 covered by 6 may again be dropped. The remaining comparisons are those of [the last common-row cases](../force126T/README.md).

This is a case split on the supports of the other labels in the original covering. All these comparisons permit 126 outside $R_1$ and allow the new support of 630. For an old 630 wholly in $R_0$ or on the even parity, the new 126 is its projection modulo 126 with the same residue modulo 6. The address of the new 630 modulo $\gcd(630,144)=18$ is that of the old 126. These are single addresses for all tests. The classes in these transfers are mixed labels, leaving the high budgets intact. The comparisons use no relation between the eligible digits on the changed fibres other than the stated one. In particular the ordinary positions in the placement alternative permit the imposed pair, and the grouped prices use two distinct targets on one digit. The final overlap bound concerns $R_0$ only. The new 126 can only add to the coverage by the former 630 there. Each retained type contributes the same individual lengths with multiplicity as in its comparison. By [local replacement](../cellGrid/README.md#local-replacement), compression, single projected addresses and the high bounds therefore still apply. The local assignments are not required to define a new covering by residue classes.

To prove the statement about ninths for $b=0$, suppose all witnessing fibres are in one ninth. Put 378 on that ninth with the original digit of 126 at 7, and use 126 over any old 378 outside $R_1$. This retains the former column there because $378=3\cdot126$. On the other two ninths use the local choices after omission. The same comparisons apply since 378 is unrestricted. For $b=1$ make both transfers simultaneously when one 126 outside $R_1$ covers both old classes, taking a nominal address when both are absent. On the retained ninth the extra position at 630 can be filled arbitrarily.

## Counting the remaining cells

Each actual active type 7 label must have private points in at least $1+b$ rows. Otherwise drop it and put the $b$ extra positions, if available, on its private rows within that column. Any required pair is unchanged. This gives the forbidden covering, so in particular the original columns are distinct.

For any choice of $r$ rows, $t-1$ columns and $l$ lifts, the number $N$ of remaining projected cells is at least $K$. Without a pair requirement one even has $N\ge K+1$. When a pair is required, with at most $K-1$ cells one can complete either relation using one spare position, or use any suitable pair when there are no cells. At equality $N=K$ the common-row case requires **all rows distinct** among the projected cells, while the different-row case requires **all cells on one row**. Otherwise choose the required pair from these cells.

For the original rows, columns and lifts, let $u$ count the remaining projected cells and set $e=k-u$. The $u$ cells need distinct original type 35 positions. Thus at most $e$ positions can be lost through coincidence, an active row or column, or other coverage. Let $`r_*`$ denote the number of **distinct** original type 5 rows.

Drop one original column while keeping the other rows, columns and lifts. At most $`5-r_*`$ cells are added. Hence $`e+b\le 5-r_*`$. At equality all added cells lie in the dropped column. For $b=1$ there are at least two added cells by the private-row bound. This rules out equality in the different-row case. In the common-row case equality is impossible if $`K>5-r_*`$ since the $K$ projected cells would need distinct remaining rows. In particular, when $k\ge4$ and $b=1$, one obtains $`e\le3-r_*`$ since 10 is active.

In the quarter of 40, $`r_*\ge2`$ by [the private point of 40](../trim108/README.md#conditional-theorem), which forces its row to differ from that of 10. For $k\ge4$ one then has $e\le2-b$. Indeed $`5-r_*\le3<K`$, and equality $e+b=3$ would require three added cells on different rows, excluding the different-row case as well.

Reserve one actual position for each of the $u$ projected cells. At most $e$ positions are unreserved. Among any $m$ active type 35 labels at least $m-e$ are reserved, so they occupy distinct cells outside the singleton rows and columns. At most $e$ of those reserved cells can have an additional position on them. Each of the remaining cells gives a private point of its reserved label. Thus $e\le1$ gives at least two private labels among four. When 210 is in $R_0$ there is no pair requirement, so $`e+b\le 4-r_*`$ irrespective of $k$. With $b=1$ in the quarter of 40 this gives $e\le1$ and hence at least one private label among any three such labels.

## Control

The [check](audit.py) tests the two relations, the counts of available cells, the projections of 378 and 630 and the three or four positions in the stated cases. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
