# Exchanging 250 and 750

Assume [the odd-class theorem for 250](README.md#conditional-theorem). In particular $R_0$ and $R_1$ are the two odd progressions modulo 6 outside the class at 6, and the classes at 30 and 150 lie in $R_0$. The argument uses no placements of 112 or 270.

Write $A$ for the class at 250 and $B$ for the class at 750, taking $B=\varnothing$ in its absence. Let $E$ be the set of integers uncovered upon deleting **both** classes. We have $E\subseteq A\cup B$. The set $E\cap A$ is nonempty because 250 has a private point. It is contained in $R_0\cup R_1$ because 250 is odd.

## Two possibilities

If $E\cap A$ meets both progressions, then

```math
a_{250}\not\equiv a_{30}\pmod5,\qquad
a_{250}\not\equiv a_{150}\pmod{25}.
```

Indeed either congruence would cover $A\cap R_0$ by an unchanged class. If $B$ is absent or disjoint from $A$, both progressions contain private points of 250 in the original covering.
Suppose instead that $E\cap A$ lies in $R_j$ alone. Then **750 occurs with odd residue, has a private point and is disjoint from 250**. Write $R_i$ for the progression containing $B$. The two classes may be exchanged so that the new private points of 250 are exactly the old private points of 750 and conversely. In particular the new class at 250 has private points only in $R_i$.

The use of $E$ matters. A redundant 750 contained in 250 could hide every private point of 250 on one progression. Equivalently, one can first remove a redundant 750 if present. In that reduced covering the two possibilities above are distinguished by whether 250 has private points in both progressions or in only one.

## Proof of the exchange

Suppose $E\cap A\subseteq R_j$. The intersection $A\cap R_j$ is a single class modulo $\operatorname{lcm}(250,6)=750$, an admissible modulus since 751 is prime. If $E\subseteq A$, put 750 on this intersection and omit 250. All of $E$ is covered and every other point is covered by unchanged classes. This contradicts the necessity of 250. Hence $E\setminus A$ is nonempty. These points are private to 750. Since $250\mid750$, this implies $A\cap B=\varnothing$.

Let $B^+$ be the class modulo 250 containing $B$. It is disjoint from $A$. Replace $A$ by $B^+$ and $B$ by $A\cap R_j$. The first replacement covers $E\cap B$ and the second covers $E\cap A$. These moves preserve all the hypotheses of the odd-class theorem. That theorem applied to $B^+$ forces 750 to have had odd residue. Its private point rules out the progression of 6, giving $B\subseteq R_i$ for $`i\in\lbrace0,1\rbrace`$.

The two new classes are disjoint. Since the unchanged classes cover exactly the complement of $E$, the new private sets are

```math
E\cap B^+=E\cap B,\qquad E\cap(A\cap R_j)=E\cap A.
```

This proves the assertion. The exchange is reversible since $B^+\cap R_i=B$.

## Consequences for regional comparisons

In the second possibility one may restrict 250 to $A\cap R_j$ when testing coverage. The resulting two classes both have modulus 750, with distinct projections modulo 250. This describes the two traces for regional tests. The original covering and its exchanged form each have just one label at each of 250 and 750.

If $i\ne j$, either assignment of the labels to the two traces is possible, with every other class fixed. If $i=j$, both traces lie in that same progression. In this second possibility the residues of 250 and 750 differ from that of 10 modulo 5 by privacy. Any trace in $R_0$ also differs from 30 modulo 5 and from 150 modulo 25. In particular if 250 agrees with 30 modulo 5 or with 150 modulo 25, the second possibility holds with $j=1$.
