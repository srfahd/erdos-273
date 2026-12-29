# Private points of 30 and 42 in the surviving branch

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## The two halves of 30

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original progression $R_0$ of 30 and $R_1$ of 42 modulo 6. Write $a_m$ for the residue at $m$. Both 60 and [210](README.md) lie in $R_1$. Let $S$ record the pairs of residues modulo 4 and 7 occupied by private points of 30. Its rows are the two odd residues modulo 4 and its columns are the seven residues modulo 7. A given pair in the class of 30 specifies a single residue modulo 420.

**Both rows and at least two columns of $S$ are occupied.** More precisely, let $A$ denote agreement of 60 and 210 modulo 5. Let $B$ mean that 420 occurs in $R_1$ and agrees with 210 modulo 5.

| Additional hypothesis | Necessary condition |
|---|---|
| $A$ | Each row contains at least two columns. |
| $B$ | There are at least three columns, or exactly two columns each occupied in both rows. |
| $A$ and $B$ | Each row contains at least three columns. |

These are restrictions on the surviving word without assumptions on the six geometry coordinates. They concern private points in the full cover.

## Relocation proof

Fix a digit $g$ modulo 5. Select any of 60, 210 and 420 that occur in $R_1$ with digit $g$. Their entire classes are contained in the single class modulo 30 given by $R_1$ and $g$. Move 30 onto that class. Nonprivate points of the old 30 remain covered by unchanged classes because none of the selected labels met it. Thus **the selected labels cannot cover $S$ after relocation**. Otherwise the resulting cover would still have the same frame and would put 30 and 42 in the same progression, contradicting [the two-word theorem](../more198Z/README.md#exclusion-of-0100000).

On the old class of 30, the modulus 60 can cover any one row, 210 any one column and 420 any one cell. This follows from the least common multiples of 30 with 4, with 7, and with both. Using 60 or 210 separately gives the first assertion. Under $A$ use 60 to cover one row and 210 to cover a column in the other. Under $B$ use 210 to cover one column and 420 for any one remaining cell. Under both hypotheses cover one row, one column and one cell. Each claimed lower bound follows. For example, with both hypotheses a row of size at most two could be covered by the column and the cell after the other row was covered by 60.

One further case needs no agreement with 210. If 420 lies in $R_1$ with the digit of 60 modulo 5, use just 60 and 420. Again each row has at least two columns, since otherwise one row and one cell would cover the entire set.

If $A$ holds then [420 must lie in the progression of 42](README.md#consequences-for-multiples-of-210), though this alone does not force its digit to be $g$. The [finite check](exchange.py) enumerates all $2^{14}$ subsets and computes the sharp minima for just these relocation tests.

## A different exchange at 42

**If 70 and 210 agree modulo 7, the private points of 42 meet at least two digits modulo 5.** Suppose instead that they lie in one digit. The intersection with that digit is a single class modulo 210. Put 210 on it, and 42 on the projection of the old 210 modulo 42. The old 210 was disjoint from the old 42 by [its private point](../odd210L/README.md), so the exchange preserves coverage. The word is unchanged. The new 42 covers all of 70 in $R_1$, contradicting [its private point there](../point70L/README.md).

## Reproduction

~~~sh
python3 -B exchange.py | diff -u exchange.txt -
~~~
