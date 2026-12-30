# Reassigning 42 and 210 on the progression of 42

Assume [the common-digit theorem and its hypotheses](README.md#conditional-theorem). Call the common digit modulo 5 of 70 and 210 $G$. Within $R_1$ call a residue modulo 7 a column and a residue modulo 5 a row. Write $z$ for the column of 42 and $y$ for that of 210. We have $y\ne z$ since [210 has a private point](../liftR1/README.md#conditional-theorem). A private point of a class is an integer covered by that class alone.

## An obstruction on the old column of 42

Let $A$ be any finite set of admissible moduli $m>42$ with $42\mid m$ and $m\ne210$, each absent or having its entire class in column $y$ of $R_1$. Put

```math
M=\operatorname{lcm}\bigl(\lbrace210\rbrace\cup A\bigr).
```

For each row $d\ne G$, the private points of 42 outside row $d$ **cannot be covered by one class per modulus in $A$**. In particular they occupy at least $|A|+1$ residues modulo $M$.

Indeed move 42 to column $y$ in $R_1$. It covers the old 210 and all the old classes from $A$. Move 210 to row $d$ of column $z$ in $R_1$, possible since $210=6\cdot5\cdot7$. The old classes removed besides 42 were disjoint from column $z$. Thus it suffices to restore the private points of 42 outside row $d$. If the freed moduli could do so, the result would be a cover with distinct digits of 70 and 210 at 5. All these moves preserve the frame, word, geometry, orientation, position of 150 and membership of 42 and 210 in $R_1$. None of the auxiliary moduli is a defining modulus of these data. Hence the common-digit theorem applies again, a contradiction. If at most $|A|$ residues modulo $M$ required restoration, assigning each to a different $m\in A$ by reduction modulo $m$ would suffice.

With $A$ empty, **if the private points of 42 are confined to one row, it must be $G$**.

If 126 agrees with 210 modulo 7, it is in column $y$ by [the placement of 126](../force126T/README.md#conditional-theorem). Include 126 in $A$. In the preceding construction put 126 on column $z$ in any one of the three thirds of $R_1$ modulo 9. This is a class modulo $126=\operatorname{lcm}(42,9)$. In the other two thirds together the private points of 42 outside any prescribed row $d\ne G$ must therefore occupy at least $|A|$ residues modulo $M$. In particular **any two thirds together must contain a private point of 42 in row $G$ or private points in two different rows**.

## An exchange with 420

More generally fix any cell $C$ of $R_1$ modulo 210 on a row different from $G$. Let $B$ be a finite set of admissible moduli $m>210$ divisible by 210, each absent or having its entire class inside $C$. Then the private points of 210 **cannot be covered by one class per modulus in $B$**. In particular they occupy at least $|B|+1$ residues modulo $\operatorname{lcm}(\lbrace210\rbrace\cup B)$.

Indeed move 210 to $C$. This frees every class in $B$, all disjoint from the old 210. If the private points of 210 could be restored with them, the new cover would violate the common-digit theorem with all its hypotheses preserved. The same projection argument as for 42 gives the count.

If 420 is absent, or its class lies in $R_1$ with digit modulo 5 different from $G$, take $B$ to consist of 420 alone. When present it specifies $C$ by projection. Then **210 has private points in both halves of $R_1$ modulo 4**, since the two halves of its class are the only two lifts modulo 420.

Consequently, under this condition on 420, the column of 210 differs from the column of 28. Otherwise 28 covers the entire half of 210 on which 28 is active. If $G$ is the digit of 40, the private point on the other half must lie in quarter 3 since 40 covers quarter 1 of 210.

## Simultaneous counts

The same arguments apply with other auxiliary moduli retained. If $126\in A$, summing the three bounds on pairs of thirds counts every residue twice. The private points of 42 outside any row $d\ne G$ therefore occupy at least $\lceil3|A|/2\rceil$ residues modulo $M$.

If $420\in B$, spend 420 on either half of the old class of 210. In the other half there must be at least $|B|$ private residues modulo $\operatorname{lcm}(\lbrace210\rbrace\cup B)$, since the remaining $|B|-1$ moduli cannot restore them. This applies to each half. If also $630\in B$, spend 630 on any one of the three lifts of the old 210 modulo 630. Each pair of thirds of the other half must contain at least $|B|-1$ private residues. Summing over the three choices gives at least $\lceil3(|B|-1)/2\rceil$ in each half.
