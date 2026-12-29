# Exchanges at 60 and 66 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Hypotheses

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and initially take word `0100000`. Use original coordinates. Write $a_m$ for the residue at modulus $m$ and $P_m$ for its private points. Let $R_0,R_1$ denote the progressions modulo 6 of 30 and 42 respectively. Here 60 and 66 lie in $R_0$. An odd point outside these two progressions is covered by 6.

An exchange gives a new cover by reassigning or deleting the indicated classes. The frame, pair and parity at 10 remain unchanged. The earlier conclusions used below apply to every cover satisfying their respective hypotheses. Neither the original cover nor the cover obtained by exchange needs to be irredundant.

## Gaps in the progression of 30

Take $m=40$ or $100$. Both [40](../trim108/README.md) and [100](../odd100Z/README.md) are present with odd residues. **After deleting 60 and $m$, the gaps in $R_0$ occupy at least two residues modulo $m$.**

Suppose instead that one residue suffices. Put $m$ on that residue. In $R_1$ all gaps after deletion belong to the old class of $m$. Since $20$ divides $m$, they are covered by the single class modulo 60 given by the intersection of $R_1$ and the residue of the old $m$ modulo 20. This intersection exists by odd parity and $\gcd(6,20)=2$. Placing 60 there gives a cover with 60 in $R_1$ and 66 in $R_0$, contradicting [the location of 66](../last378/README.md).

If $m$ has the digit of 30 modulo 5, its entire trace in $R_0$ is covered by 30. The gaps there are then precisely $P_{60}$. In particular,

* if 40 agrees with 30 modulo 5, $P_{60}$ meets **both** lifts modulo 120,
* if 100 agrees with 30 modulo 5, $P_{60}$ meets **at least two** lifts modulo 300.

Indeed the lifts are specified within 60 by the residue modulo $m$, with $\operatorname{lcm}(60,m)$ equal to 120 and 300 respectively.

## Simultaneous test

If 40 and 100 agree modulo 20, delete both and 60. No single residue modulo 40 together with one modulo 100 covers all the gaps in $R_0$. Otherwise place 40 and 100 on those two residues. The old 40 and 100 have the same projection modulo 20, so one class at 60 in $R_1$ covers all remaining gaps, giving the same contradiction.

Suppose further that the common digit modulo 5 is that of 30. Again the gaps in $R_0$ are precisely $P_{60}$. Write each private point as $a_{60}+60t$. A class modulo 40 or 100 meets the class of 60 exactly when it agrees with $a_{60}$ modulo 20. A compatible residue modulo 40 selects a row $t\bmod 2$ and a compatible residue modulo 100 selects a column $t\bmod5$. Every row and every column can be selected in this way. If one row met at most one column, that column and the other row would cover all marks. Thus **each lift modulo 120 contains private points of 60 in at least two residues modulo 300**. At least four different residues modulo 600 occur.

## A second way to free a column

By [the location theorem for 150](../loc150Z/README.md), 150 lies in $R_0$. **If 100 and 150 agree modulo 50, then $P_{60}$ meets at least two residues modulo 300.** In this case 150 covers the whole trace of 100 in $R_0$, since $\operatorname{lcm}(6,50)=150$. The gaps in $R_0$ after deleting 60 and 100 are exactly $P_{60}$. Apply the first test with $m=100$.

## The three projections modulo 22

Write $A,B,C$ for the projections modulo 22 of 22, 66 and 88. In [all three remaining words](../finish0103/README.md#conditional-theorem) they are odd, with $A\ne B$ and $A\ne C$ by the private points of [66](../force66/README.md) and [88](../finish0103/README.md).

In `0100000`, **the three projections are pairwise distinct**. Indeed [the new comparison](../col88/README.md) gives a private point of 88 in $R_0$. Equality $B=C$ would put the entire trace of 88 there inside the class of 66, since $\operatorname{lcm}(6,22)=66$.

Now allow any of the three words. **If $B=C$, then 66 lies in $R_1$, $P_{22}$ meets $R_0$ and $P_{22}$ meets at least two residues modulo 88 in $R_1$.** The location of 66 follows from the preceding paragraph and the list of words.

First, if $P_{22}$ misses either progression, put 22 on the common projection $B=C$ and 66 on the intersection of the other progression with $A$. Delete 88. The old classes of 66 and 88 are covered by the new 22. They were disjoint from the old 22, so every nonprivate point of the old 22 stays covered by unchanged classes. All its private points lie in the other progression and are covered by the new 66. This contradicts the necessity of 88.

Suppose next that $P_{22}$ in $R_1$ lies in one residue modulo 88. Put 22 on $B=C$, 66 on the intersection of $A$ with $R_0$, and 88 on that one residue. The same covering argument works, and the new 66 and 88 now have common projection $A$. If 60 is in $R_1$, this contradicts [the location of 66](../last378/README.md). If 60 is in $R_0$, it gives `0100000` with equal projections, already excluded. Each intersection used for 66 exists by odd parity and $\gcd(6,22)=2$.

## A reversible transfer

There is a bijection between the following two families of covers.

* Word `0100000` with $P_{22}$ missing $R_0$.
* Word `0100100` with $P_{22}$ missing $R_1$.

In either direction suppose 66 is in $R_i$. Put 22 on $B$ and 66 on the intersection of $A$ with $R_{1-i}$. Keep every other class, including 88. The new 22 covers the old 66, and the new 66 covers all private points of the old 22. Disjointness again preserves coverage of its nonprivate points. The new 22 has no private point in $R_{1-i}$ because its old trace there at projection $B$ was covered entirely by unchanged classes. Applying the same operation again recovers the original classes. Thus in either family all three projections are distinct and 88 has [a private point in each progression](../meet750/README.md), since the exchange does not affect any point of 88 when $C$ differs from both $A$ and $B$.

This last transfer permits omitting one family when testing existence in the union. It does not exclude either family.

## Two lifts of 22 and 66

Return to `0100000`. We now use that **88 has a private point in each of $R_0$ and $R_1$** by [the first comparison](../col88/README.md) and [the second comparison](../meet750/README.md).

**If $P_{22}$ misses either progression, it meets at least two residues modulo 88 in the other.** Otherwise all of $P_{22}$ lies in one residue modulo 88. This residue projects to $A$ modulo 22 since $P_{22}$ is nonempty. Put 22 on $C$ and 88 on that one residue. The new 22 covers the old 88 and the new 88 covers $P_{22}$. The old classes were disjoint, so nonprivate points of the old 22 are covered by unchanged classes. The word is unchanged and the private points of the new 88 are exactly the old $P_{22}$, a contradiction.

**If $P_{22}$ misses $R_1$, then $P_{66}$ also meets at least two residues modulo 88 in $R_0$.** Put 22 on $B$ and 66 on the intersection of $A$ with $R_0$. This interchanges the traces in $R_0$. In $R_1$ the old 22 was unnecessary and the old 66 was absent. The third odd progression is covered by 6. The new cover still has word `0100000`, and the private points of its 22 are exactly the old $P_{66}$. Apply the preceding result. In this case the union of the original private points of 22, 66 and 88 in $R_0$ meets **at least five residues modulo 88**, since $A,B,C$ are distinct.

## Proper multiples of 88

Let $m$ be an allowed proper multiple of 88. Assume $m$ is absent or its class is disjoint from the class at 88. **If $P_{88}$ lies in one residue modulo $m$, then $m$ is present with an odd residue and has a private point in each of $R_0$ and $R_1$.**

The residue containing $P_{88}$ projects to $a_{88}$ modulo 88. If $m$ were absent we could replace 88 by this class at $m$, contradicting the [necessity of 88](../finish0103/README.md). In the disjoint case put $m$ on this residue and 88 on the projection of the old $m$ modulo 88. This covers the old $P_{88}$ and the whole old $m$. Nonprivate points of the old 88 are covered by unchanged classes, by disjointness. The new 88 must be odd by the same necessity theorem, hence the old $m$ was odd. The word is therefore unchanged. The new 88 has no private points outside the old $m$ because these points belonged to neither old class. Within the old $m$ its private points are precisely the old $P_m$. The two required private points of 88 in the new cover give the conclusion.

In particular, if 352 is absent or has an even residue, $P_{88}$ meets at least two of its four lifts modulo 352. The argument does not address a class at 352 contained in 88.

## Inserting missing classes

Suppose $k$ distinct admissible moduli $m_1,\ldots,m_k$ are absent and their insertion preserves the word and frame. Set $L=\operatorname{lcm}(264,m_1,\ldots,m_k)$. In **each** of $R_0,R_1$ the private points of 88 occupy at least $k+1$ residues modulo $L$. Otherwise assign a different missing modulus to each of at most $k$ occupied residues in that progression, covering the whole residue by projection. Inserting these classes removes every private point of 88 in the progression, contrary to [the theorem](../meet750/README.md).

For instance, absence of 396 requires at least two residues modulo 792 in each progression. Simultaneous absence of 352 and 616 requires at least three modulo 7392 in each. The two progressions are distinct modulo 6, so these lower bounds add across them.

## The digits at 7

In `0100000`, use the [locations of 126 and 210](../placeFZ/README.md). Both lie in $R_1$ and each has a private point. The class at 70 occurs and is odd, since absence or even parity would allow sixth digit 3, excluded by [the six-word list](../force66/audit.txt). The class at 42 also has [a private point](../routes389/README.md). Since 42 divides both 126 and 210, neither can meet 42. The class at 210 is likewise disjoint from 70, since 70 divides 210.

**The class at 70 has a private point in $R_1$.** Otherwise put 70 on the projection of the old 210 modulo 70, and put 210 on the intersection of the old 70 with $R_0$. This is one class modulo 210 by odd parity, $\gcd(6,70)=2$ and $\operatorname{lcm}(6,70)=210$. The new 70 covers the old 210. In $R_1$ all points of the old 70 are covered by unchanged classes by disjointness and the assumption on its private points. The new 210 covers the old 70 in $R_0$, and 6 covers the third odd progression. This preserves the word and puts 210 in $R_0$, a contradiction.

Thus **42 differs modulo 7 from each of 70, 126 and 210**. In fact within $R_1$ a digit modulo 7 specifies a single class modulo 42. Agreement with 42 would preclude the private point just proved for 70 or the one already known for 126 or 210.

### Individual tests

Let $m$ be 126 or 210 and $n$ the other. **If $m$ agrees modulo 7 with 70 or with $n$, then $P_{42}$ meets at least two residues modulo $m$.**

Suppose instead that $P_{42}$ lies in one residue modulo $m$. Put $m$ on this residue and 42 on the projection of the old $m$ modulo 42. The new 42 covers the old $m$. By disjointness the nonprivate points of the old 42 are covered by unchanged classes. Its private points are covered by the new $m$. The new 42 still lies in $R_1$, so the word and the location hypotheses are preserved. In the first case the new 42 covers the whole trace of 70 in $R_1$. In the second it contains all of $n$. Either conclusion contradicts a required private point in the new cover.

### A simultaneous test

Suppose 70, 126 and 210 all agree modulo 7. Mark each point $a_{42}+42t$ of $P_{42}$ in a three by five array with row $t\bmod 3$ and column $t\bmod 5$. A class modulo 126 compatible with $a_{42}$ modulo 42 selects a row and a compatible class modulo 210 selects a column. Every row and column can be selected.

**No one row and one column together cover all the marks.** Otherwise put 126 on that row and 210 on that column. Put 42 on the common projection of the old 126 and 210 modulo 42. It covers both old classes. The old 42 was disjoint from both, so its nonprivate points remain covered by unchanged classes. Its private points are covered by the chosen row and column. The word is unchanged and 70 would have no private point in $R_1$, again a contradiction.

Consequently $P_{42}$ meets **at least three residues modulo 630**, since the cells correspond to $t\bmod 15$. With at most two occupied cells, a row through one and a column through the other suffice. With exactly three, any shared row or column would cover two cells and a line in the other direction could cover the third. Thus exactly three occupied cells require three different rows and three different columns. In particular at least four cells are occupied if only two rows or only two columns occur.
