# Five lifts of a row in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the common row theorem](../rowGrid/README.md#conditional-theorem). Thus 210 and 150 lie in $R_0$, the progression of 30 modulo 6, and the common digit of 70 and 210 at 5 is $G$. Write $L$ for the class at 150 and $g$ for its digit at 5. Use the same fibres, eligible labels and counts $r,t,k$ as in that theorem. The five residues modulo 25 above one digit at 5 are its lifts.

**One can choose a witnessing fibre of the common row theorem with these additional properties.**

* If $g=G$ or the private points of $L$ in the fibre use at most one residue modulo 7, then for each of 10 and 30, **even after excluding any one of its five lifts**, its remaining private points in the fibre use at least $k$ distinct residues modulo 7.
* If $g\ne G$, then either the private points of $L$ in the fibre use at least two residues modulo 7, or **each** of the $k$ active cell labels of type 35 has private points in at least two different lifts modulo 25 in the fibre.

The second alternative applies in particular to 70 and 210. The two assertions concern the private points of the original covering.

## Selecting the fibre again

Do not fix a previous witness. For each fibre $B$ in $R_0$ let $V(B)$ be the set of pairs modulo 25 and 7 attained by integers not covered by the ineligible classes **other than 150**. For a proposed residue $w$ of 150 modulo 25, remove all pairs with first coordinate $w$ and project the remainder to digits at 5 and 7. Call this grid $U_w(B)$.

On some fibre $B$ the [distinct-row test](../rowGrid/README.md#a-distinct-row-test) fails to admit a covering for **every** $w$. Indeed, otherwise choose such a lift and a covering of $U_w(B)$ by $r$ rows, $t$ columns and $k$ cells with two cells on different rows, separately on each fibre. The comparison still applies. The label 150 is active throughout $R_0$ with one individual condition of length $1/25$ at 5. Changing its low residue on a fibre preserves this length, all its binary and ternary data and its mixed type. The union calculation requires only the two different digits of 70 and 210 at 5. Whenever two chosen cells are on different rows, assign these cells to the marked positions of 70 and 210, permuting the low conditions among the active cell labels if necessary. Region 1 and all high labels remain unchanged. The resulting local coverage contradicts the same positive [comparisons](../unionGrid/README.md).

For the original residue of 150 one recovers exactly the old grid $U(B)$, so all properties of the common row theorem hold on this fibre. In particular all $k\ge2$ cell labels are on $G$.

## Replacing a singleton

Let $x$ be the digit of 10 or 30. It differs from $G$ by the common row theorem and from $g$ by [the private point at 150](../odd150all/README.md#conditional-theorem). Suppose some lift of $x$ leaves private points of that singleton in at most $k-1$ columns outside this lift. On the fibre put 150 on that lift, put the singleton on $G$ and release all $k$ cell positions.

Every old point of a cell label is now covered by the new singleton. This also covers all of the old $L$ if $g=G$, including any intersections. If $g\ne G$ the old $L$ is disjoint from all released cells and from the old singleton. Only its private points may need coverage, and under the hypothesis they occupy at most one cell on row $g$. The old singleton was disjoint from every other moved label, so outside the chosen lift only its private points need coverage, in at most $k-1$ cells on row $x$.

This needs at most $k$ cell positions. If all $k$ are needed, two different rows occur since $x\ne g$. Otherwise a spare position allows a second row, or one can use any two rows if nothing remains. This contradicts the choice of fibre.

## Replacing a cell

Let $g\ne G$ and suppose the private points of $L$ in the fibre occupy at most one column. If one cell on $G$ has its private points confined to a single lift modulo 25, put 150 on that lift and the cell label on row $g$ in the indicated column, arbitrary if unused. The two old labels were disjoint, so their nonprivate points retain coverage by unchanged labels. At least one other cell remains on $G$. Thus the new cells include two different rows, again a contradiction.

## Control

The [check](audit.py) tests the two replacements with minimal unchanged coverage on the grid modulo 25 and 7, including the case $g=G$ in the first. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
