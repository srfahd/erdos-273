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

By [the parity theorem for 150](../odd150Z/README.md), 150 occurs with an odd residue and a private point. **If 100 and 150 agree modulo 50, then $P_{60}$ meets at least two residues modulo 300.** This does not require agreement of 100 with 30 modulo 5.

If 150 is in $R_0$, it covers the whole trace of 100 there, since $\operatorname{lcm}(6,50)=150$. The gaps in $R_0$ after deleting 60 and 100 are exactly $P_{60}$. Apply the first test with $m=100$.

If 150 is in $R_1$, its points in the half $a_{100}$ modulo 4 are covered by 100. Put 60 in $R_1$ with the digit of 150 modulo 5 and the other odd residue modulo 4. Such a class exists by the Chinese remainder theorem and covers the rest of the old 150. We can now place 150 in $R_0$ on any one column of $P_{60}$, since $\operatorname{lcm}(60,150)=300$. If a single column sufficed, this would give the same forbidden placement of 60 and 66.

Suppose further that 40, 150 and 30 agree modulo 5. Then **each row of $P_{60}$ meets at least two columns**. Indeed 150 cannot be in $R_0$, since 30 would contain it. If 40 and 100 agree modulo 4, they agree modulo 20 and the simultaneous test applies. Otherwise the new 60 in $R_1$ also covers the entire trace of the old 40 there. The old 40 in $R_0$ is covered by 30. We can therefore place 40 on any one row and 150 on any one column of $P_{60}$. As before, if either row met at most one column, this would yield a contradiction.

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

In either direction suppose 66 is in $R_i$. Put 22 on $B$ and 66 on the intersection of $A$ with $R_{1-i}$. Keep every other class, including 88. The new 22 covers the old 66, and the new 66 covers all private points of the old 22. Disjointness again preserves coverage of its nonprivate points. The new 22 has no private point in $R_{1-i}$ because its old trace there at projection $B$ was covered entirely by unchanged classes. Applying the same operation again recovers the original classes. Thus in either family all three projections are distinct and 88 has a private point in $R_0$, since the exchange does not affect any point of 88 when $C$ differs from both $A$ and $B$.

This last transfer permits omitting one family when testing existence in the union. It does not exclude either family.
