# The ninth of 378 and the two halves of its support

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, and both sets $A,B$ of [witnessing quarters](../sixQuarters/README.md#conditional-theorem) have size three. The progression $R_1$ modulo 6 contains 42, 126, 210 and 378. A third and a ninth of this progression specify residues modulo 18 and 54 respectively. Write $T$ for the third of 126, $N$ for the ninth of 378, and $H_0,H_1$ for the halves comprising quarters 0 and 2, and quarters 1 and 3, respectively. All congruences of labels in this note refer to their actual residues in the original coordinates.

**If 756 is absent or outside $R_1$, some fibre of $N$ in the complete half of $B$ has simultaneous private points of 42, 378 and every other active type 7 label, including 126 if $N\subset T$.** These columns have distinct digits modulo 7. If the complete half is $H_0$, the list includes 28 as well. If the stated column distinctions fail in the complete half, 756 must occur in $R_1$.

For example, if $B$ consists of quarters 0, 2 and 3, its complete half is $H_0$. Thus 378 differs modulo 7 from both 28 and 42 when 756 is absent or outside $R_1$. If $N\subset T$, all four of 28, 42, 126 and 378 then have different digits modulo 7.

[A separate argument](#the-distinct-digit-case) applies without the prescribed sizes of $A,B$ if the digits of 70 and 210 differ modulo 5. There failure of the same column distinctions on $H_0$ implies that **756 has a private point in $R_1$**.


## One fewer column on a shortened support

Use [the grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid) in a fibre of $N$. Let $r,t,l,k$ count the eligible active rows, columns, lifts and cells. They have remaining factors 5, 7, 25 and 35 after removing the binary and ternary parts. The grid set $V$ records points still needing coverage after all other labels have been applied. Denote the quarter by $q$, and the quarters outside $A,B$ by $i,j$ respectively. Call the fibre critical if it is **impossible** to cover $V$ using

```math
r\ \text{rows},\qquad t-1\ \text{columns},\qquad l\ \text{lifts},\qquad k-[q=j]\ \text{cells}.
```

There is such a fibre in $N$. Otherwise use the indicated local choices in $N$ after dropping 378, and the original choices on the rest of $R_1$ except for quarter $j$. There use the failing second test to drop 210. In $R_0$ use the failing first test to drop 150 on quarter $i$ only. Both failures are given by the exact sets $A,B$. This gives precisely the shortened supports in the omission comparison for [two sets `012`](../third378/README.md#conditional-theorem) or [the remaining pairs](../all378/README.md#conditional-theorem), with 378 absent from $R_1$. A nominal small address is allowed. As in [local replacement](../cellGrid/README.md#local-replacement), low digits need only be chosen after conditioning on the binary and ternary coordinates. All other supports and all compulsory lengths counted with multiplicity are retained, including the contribution of 126 on $T$. This contradicts that comparison.

If 756 is absent or outside $R_1$, there must be a critical fibre in **each** half of $N$. Otherwise prescribe 756 on the half that contains all critical fibres, using the old projection of 378 modulo 54 and the prescribed half modulo 4. On that half restore the old column in place of 378. Where quarter $j$ occurs on this half, restore the position with whatever column was assigned by the failing second test which saves 210. On the other half use the noncritical choices. Outside $R_1$ put 378 over any old 756 by projection, otherwise use a nominal small address. This is possible because $756=2\cdot378$. In $R_0$ the replacement column also allows any local column chosen for 756 when dropping 150. The new positions have one fixed binary and ternary address each, including on the projected grid modulo 144. Both classes are unrestricted mixed type 7 labels apart from the requirement that 378 be outside $R_1$ in the comparison. The same contradiction follows.

On a critical fibre with $q\in B$, dropping any column with no private point would save that column and keep the original cells. Thus all active columns have private points there. If the required differences of columns in the complete half of $B$ fail, there can be no critical fibre there. Therefore one must occur in the other half. **Quarter $j$ in general gives only the joint obstruction to saving one cell and one column.** In particular the proof has not assumed that deleting a redundant 378 preserves the sets of witnessing quarters.

## The distinct digit case

In this section drop the condition on $A,B$ entirely. Assume [the distinct digit hypotheses](../unionThree/README.md#conditional-theorem). Since 70 and 210 differ modulo 5, [a separate omission comparison](../unionThree/README.md#proof) is available. It uses no shortening but requires two of the cell positions on different rows, to be assigned to 70 and 210. Define a second notion of criticality using $k$ cells in **every** quarter and imposing that requirement. The same argument applies, with all original choices kept outside the desired omission. The projection between 378 and 756 changes no cell, and all compulsory lengths including that of 270 are unchanged in the local choices. In particular every column on this second kind of critical fibre has a private point. If 756 is absent or outside $R_1$, this gives 42 and 378 simultaneously on both halves of $N$, with 28 on $H_0$ and also 126 on both halves when $N\subset T$.

The proof with 756 outside $R_1$ in this second argument only uses the general hypotheses of [the distinct digit comparison](../unionThree/README.md#conditional-theorem), independently of $A,B$. If the stated column differences in $H_0$ fail and 756 has no private point, delete 756. This preserves those hypotheses and the failure of the differences. The second argument now gives a contradiction on $H_0$, proving the private point assertion.

## Cells of 70, 210, 280 and 420

Here take a critical fibre of the **first** kind with $q\in B$. Let $M$ consist of 70 and 210 and whichever of 280 and 420 are active there. For example, put 280 in quarter 0 and 420 in $R_1$ on $H_0$. In this placement $M$ consists of all four in quarter 0 and all except 280 in quarter 2. Because the quarter belongs to $B$, the cells of $M$ are pairwise distinct and lie outside the row of 10 and the columns of 42 and any active 28. Indeed these labels are active throughout the specified quarter in $R_1$, and the second test gives simultaneous private points on some fibre in it. The critical fibre may be different, but the digits of these cells, row and columns in the actual cover do not change between fibres.

Let $d$ count cells of $M$ in the column of 378 or in that of an active 126. Then **each active label among 28 and 42 has private points on at least $d+1$ distinct rows on the critical fibre**. In particular $d\le3$ and on a critical fibre in quarter 0 of this placement with $0\in B$, at least one of the four cells avoids 378 and any active 126 at 7. This is a joint restriction on the fixed digits, even when the ordinary second-test witnesses and the critical fibre are disjoint.

To see this, drop the column of 28 or 42 and the $d$ cell positions. All the dropped cells remain covered by retained columns. If the dropped column has private points on at most $d$ rows, put those $d$ positions on its private rows within the column, filling any spare positions arbitrarily. No lost joint intersection with the dropped cells needs replacement since these cells avoid the dropped column. This contradicts criticality. The bound $d\le3$ follows from the active row of 10. In quarter 1 even $d\le2$ since the rows of 10 and 40 are [distinct](../trim108/README.md#conditional-theorem). More generally the same argument applies with $d$ counting all the cells of $M$ covered by any retained column or row.

## Finite control

The [check](audit.py) verifies the two transfers of supports, enumerates possible simultaneous digits and checks the private-row implication. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
