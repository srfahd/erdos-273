# Spare labels and the possible ninths of a witness

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the six-quarter hypotheses](../sixQuarters/README.md#conditional-theorem) and $|A|=|B|=3$. The omitted quarters can be different. A witness in $B$ is a fibre of $R_1$ passing [the second test on the grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid). Each such fibre has simultaneous private points for all active mixed labels of types 5, 7 and 35.

**In any one quarter of $B$, the set of all witnessing fibres cannot be covered by the binary and ternary supports of the available labels below, even when their addresses are chosen freely.** This assertion concerns the actual cover, with the original definition of witnesses.

In the following lists use only **absent** labels. Mere redundancy does not suffice, since a redundant position might be needed in a local reassignment on its former support.

| Part of one quarter in $R_1$ | Labels |
|---|---|
| Whole quarter | 280, 420 |
| Half of a quarter | 112, 240, 336 |
| Fourth of a quarter | 672, 3360 |
| Eighth of a quarter | 448 |
| One third | 180, 630, 2520 |
| One ninth | 270, 378, 540, 756, 7560 |
| One twenty-seventh | 810, 1620, 2268 |

The first four lines concern the binary coordinate and the last three concern the ternary coordinate. For example 756 fixes a half of the odd parity and one ninth in $R_1$. Its half can contain the desired quarter. Each listed label is unrestricted in the [mixed prices for the shortened supports](../sixQuarters/check.py).

## Proof of the obstruction

Let $Q\in B$. Suppose the indicated supports could cover every witness in $Q$. Use the [local replacement argument](../cellGrid/README.md#local-replacement). Retain 150 only on $A$ in $R_0$, dropping a lift on the other quarter by the failing first test. Retain 210 only on the two quarters $B$ other than $Q$. On every fibre of $R_1$ where 210 is dropped and the second test fails, use the failing choices.

On any remaining fibre in $Q$ one of the proposed additional positions is active. Its residual factor is 5, 7 or 35, so a row, a column or a cell at that position can cover the old cell of 210. In fact one may give all additional labels the digits of 210 at the relevant primes. The other original positions on that fibre are kept. Extra coverage on any other fibre is harmless. Each new position has **one** binary and ternary address, the same in all tests. All mandatory lengths, including the mark of 70, are retained with multiplicity as in the shortened comparison. These changes do not affect the word, geometry, orientation, compulsory supports or high budgets.

This would give coverage with retained sets of sizes three and two. The [56 comparisons](../sixQuarters/README.md#five-retained-quarters) include this choice up to the binary symmetry, giving the contradiction.

## Ternary capacity

Let $t,n,u$ count absent labels in the last three lines, respectively, and put $L=3t+n+\lfloor u/3\rfloor$. A third is a residue modulo 18 inside $R_1$, and its three ninths are the refinements modulo 54. For any one $Q\in B$, let $s_1\ge s_2\ge s_3$ be the counts of ninths containing a witness in each of its three thirds, in decreasing order. Then

```math
s_1+s_2+s_3-\sum_{i=1}^{t}s_i > n+\lfloor u/3\rfloor.
```

Otherwise place the available thirds on the $t$ most occupied thirds. Each remaining occupied ninth can be covered by a ninth or by three twenty-sevenths. This contradicts the obstruction.

In particular $L\le8$. If $L\ge6$ then **every quarter in $B$ has witnesses in every third**, hence there is a simultaneous private point of each active label of type 5, 7 or 35 on a fibre in the third of 126 in that quarter. If $L\ge8$, every quarter in $B$ has witnesses in every ninth. Indeed in this case $t\le2$. Any set missing a ninth can be covered by putting the available thirds on the two thirds that do not contain this ninth, up to $t$ of them, and covering the rest individually.

## Joint column restrictions

Take any pair of three-element sets $A,B$ with $0\in B$. Suppose 280 lies in quarter 0 and 420 in $R_1$ on the half containing quarters 0 and 2. On quarter 0, only count a ninth as possible if the following conditions hold.

* Among 28, 42, 126 and 378, consider only those active on the whole ninth within this quarter. Their digits at 7 are distinct.
* These digits avoid all the digits at 7 of 70, 210, 280 and 420. The four latter labels occupy distinct cells and avoid the row of 10.

Every witness meets these conditions by simultaneous privacy. If $2\in B$, the same test applies on quarter 2 with 280 omitted. One may substitute the counts of possible ninths in the ternary inequality above, because the number of ninths left after the best $t$ whole thirds are removed is nondecreasing under inclusion.

For example, if 126 shares a digit at 7 with one of the four cells in quarter 0, the whole third of 126 is excluded there and $L\le5$. If in addition 378 lies in a different third of $R_1$ from 126 and shares a digit at 7 with one of the cells, then **$L\le4$**. In fact the remaining counts are at most $3,2,0$.

Independently of these coincidences, if 378 is in the third of 126 and the four cells have four different digits at 7, the ninth of 378 cannot have a witness in quarter 0, since eight distinct digits would be needed. It follows that $L\le7$.

## Binary capacity

Let $h,f,e$ count absent labels in the binary lines of lengths $1/2,1/4,1/8$ relative to the quarter. Then $4h+2f+e\le7$. Indeed dyadic intervals can be placed consecutively from longest to shortest after reversing the order of the refining binary bits. If $h\ge1$, **both binary eighths of each quarter of $B$ must contain witnesses**. The first line also shows that 280 and 420 must both occur. These consequences count absent labels only.

## The other progression and 600

The same argument on a quarter of $A$ uses positions of type **5 or 25** to cover the lift of 150. In particular **600 occurs**, and **at least two of 240, 400 and 1200 occur**.

Indeed an absent 600 permits choosing the whole quarter in $R_0$, keeping the lift of 150 modulo 25. Each absent member of the triple permits choosing one binary eighth within that quarter. Its position can use the digit of 150 modulo 5 for 240, or the lift modulo 25 for 400 or 1200. Two absent members therefore cover the two eighths. In either construction retain 150 only on the two other quarters of $A$ and 210 on $B$. The same local choices as in the proof of the obstruction give coverage with retained sizes two and three, a contradiction. This proves occurrence alone and imposes no parity on 600.


## The whole third and 630

Using [the comparisons for a whole third](../thirds33/README.md#conditional-theorem) gives a further conclusion for every pair of three-element sets $A,B$. **The label 630 occurs. At least one of 180 and 2520 occurs.**

Indeed suppose 630 is absent. Choose a third of $R_1$ and put 630 on that third with the two digits of 210. This covers the trace of 210 in the chosen third. Retain the same sets $A,B$, except for dropping 210 in the whole third. The usual local omissions on the other fibres give coverage forbidden by the comparison. The label 630 is free in the comparison, and no use of the digits of 126 or any other marked pair is needed.

Now suppose both 180 and 2520 are absent. The three quarters of $B$ consist of a complete half and one quarter of the other half. On the chosen third place 180 as a row on the complete half and 2520 as a cell on the last quarter. Their residues at 5 and, for 2520, at 7 can equal those of 210. This restores 210 on all of $B$ in this third. On the quarter outside $B$ continue to use the failing second test on every fibre. The same contradiction applies.

If 630 is in $R_1$, its digit at 5 avoids that of 10, its digit at 7 avoids that of 42 and its pair of digits differs from those of both 70 and 210. This follows by the simultaneous private points on a second-test fibre in the third of 630, guaranteed by [the same result](../thirds33/README.md#conditional-theorem). If 126 occupies this third as well, it too has a simultaneous private point there and must differ from 630 modulo 7.


## Control

The [check](audit.py) verifies the available mixed supports, all subsets of the nine ternary positions, binary interval placement and the joint digit exclusions. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
