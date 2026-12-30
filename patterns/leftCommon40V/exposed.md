# Exposure when the common digit differs from 40

Use [the common-digit hypotheses](../common111V/README.md#conditional-theorem). Suppose the common digit $G$ of 70 and 210 modulo 5 differs from the digit of 40. By [the first witness in quarter 1](../locate270T/quarter.md) and [privacy of 70](../both70/README.md), $G$ is either the digit of 60 or the digit $F$ shared by 100 and 150. We name the other four digits by their row labels 10, 30, 40 and 60.

Take $M=25200$ and [the same disjoint sets T, P and S](../private32V/exposed.md#conditional-theorem). Let $E$ be the set of residues modulo $M$ attained by integers left uncovered after removing all thirty labels in $T\cup P\cup S$. Write $a$ for the number of absent labels in $S$. Then

```math
|E|\ \ge\ \max\lbrace74,73+27a\rbrace + 2[G=F].
```

## The first region

Delete redundant classes from $S$ until the cover is minimal with respect to these deletions. The projection $E$ is unchanged. For the proof let $a$ count absences after these deletions, which can only have increased.

Let $E_T$ be the set of residues attained by integers left uncovered after removing **just** $T$ in this subcover. We will prove the following bounds for $E_T$ in $R_0$, the progression of 30.

| $G$ | Quarter 1 | Quarter 3 | Each even quarter | Total |
|---|---:|---:|---:|---:|
| 60 | $17+7a$ | $13+5a$ | $5+3a$ | $40+18a$ |
| $F$ | $16+7a$ | $12+5a$ | $7+3a$ | $42+18a$ |

We may insert any subset of the $a$ missing classes at arbitrary positions. These insertions preserve every hypothesis and can only shrink $E_T$. Any chosen set of at most $a$ residues in $E_T$ can be erased by assigning one missing modulus to each residue by reduction, since every inserted modulus divides $M$. Consequently a fixed part of $E_T$ required to have at least $b>0$ residues after every such insertion has at least $b+a$ before insertion. We can make different insertions for different parts. The [monotonicity of the witness sets](../sixReserves/README.md#monotonicity-under-additions) applies here even to additions outside the four variable grid types. Such a class only shrinks the residual grid.

In each quarter take [a first witness](../fullA111V/README.md), also available after insertions. Freeze all labels outside $T$. On the witnessing fibre let $V$ be the pairs modulo 25 and 7 left by the frozen classes. Every pair in $V$ gives a residue of $E_T$ in this quarter. Count rows modulo 5, lifts modulo 25, columns modulo 7 and cells modulo 35. By [the first test](../liftR1/README.md#two-tests-on-the-same-grid), after choosing as many rows and columns as active in $T$ and one fewer lift, at least two cells must remain. Indeed 70 supplies the only cell label of $T$ here. A successful reassignment after freezing would also succeed with all the variable labels available.

### Odd quarters

Quarter 1 has row labels 10, 30, 40 and 60. Quarter 3 has 10, 30 and 60. Each has the two lifts of 100 and 150 on $F$, and no column label. The cell of 70 is on a row already listed or on $F$. Thus $V$ lies on the listed rows and $F$.

Leave any one of these rows, choosing all the others. Even after erasing an arbitrary lift, two cells must remain on the chosen residual row. Hence each row contributes at least three pairs, or at least $3+a$ residues before insertions.

For $G=60$ the row $F$ is covered only by its two distinct lifts. Erase either lift to see that the other needs two pairs. The two lifts therefore contribute at least $4+2a$ together. For $G=F$ each lift needs at least one pair, since 70 alone could cover only one cell after erasing the other lift. If $E_T$ contains a residue on $F$ outside both lifts in this quarter, count it as well to obtain $3+2a$. Otherwise the same absence persists after insertions and each lift needs at least two pairs as before.

In quarter 1 the rows 10 and 40 together give at least $7+3a$ instead of $6+2a$. By [the two eighths of 40](../spot240/README.md), each eighth has at least $1+a$ residues on row 40. If only one eighth admits a witness, monotonicity under insertions forces a witness there after every insertion. Count $3+a$ on row 40 there, $1+a$ on that row in the other eighth, and $3+a$ on row 10. If both eighths admit witnesses, each has at least three residues on row 10. Together they have at least $5+a$, since otherwise at most $a$ erasures would leave at most two in each eighth, destroying every witness in quarter 1. Add $2+2a$ from row 40 in this case. This proves both odd-quarter entries.

### Even quarters

Fix one even quarter. The two row labels are 10 and 30, the column is 28 and the only lift is 150 on $F$. For each of the three rows $x\in\lbrace10,30,F\rbrace$, let $U_x$ be the residues in $E_T$ in this quarter of $R_0$ on row $x$ outside the column of 28. Let $W$ be all other residues of $E_T$ in the same quarter of $R_0$.

Choose the two rows other than $x$ among the three and the column of 28. When $G=F$ every remaining cell lies on $x$, so $|U_x|\ge2+a$. When $G=60$ at most one remaining cell lies off $x$, namely the cell of 70, so $|U_x|\ge1+a$.

If $G=F$ and $|W|\ge1$, or $G=60$ and $|W|\ge2$, summation gives the desired bound. Otherwise keep the two rows just chosen but select the column through one remaining pair on $x$ outside the column of 28. Such a pair exists by the preceding argument on the witness. The new choice removes at least one of the pairs represented by $U_x$ and leaves at most $|W|$ additional cells. Thus $|U_x|-1+|W|\ge2$. The upper bound on $|W|$ persists under insertions. Consequently each $U_x$ has at least $3+a$ residues for $G=F$, or $2+a$ for $G=60$. This more than suffices.

## The other residues

In $R_1$ the [private residues of seven labels](../common111V/columns.md) contribute at least $13+6a$ to $E_T$. Let $Z$ consist of the residues of $E$ outside the classes of $T$. It is disjoint from $E_T$ because all moduli in $T$ divide $M$. By [the count for the twenty remaining labels](../private32V/exposed.md#private-residues-and-available-labels) their private residues give $|Z|\ge20+3a$.

As in [the permutation argument](../private32V/exchange.md#using-the-freedom-to-permute-labels), $|Z|=20$ is impossible. Assign the twenty moduli of $P\cup S$ bijectively to those residues in any order. This suffices since $T$ still covers $E\setminus Z$ and the remaining classes cover every integer projecting outside $E$. Since [126 must lie in region 1](../force126T/README.md), every member of $Z$ lies there. Outside the column of 42 this gives at most $3\cdot6=18$ residues modulo 126. Use 126 on a repeated residue and at most eighteen other labels for the remaining points, omitting [the necessary 180](../all180V/README.md). This contradiction gives $|Z|\ge\max\lbrace21,20+3a\rbrace$.

Adding the three disjoint contributions gives the result. The bound also holds with the original absence count by monotonicity.


## Check

The [arithmetic check](exposed.py) verifies the moduli, the number of eligible residues at 126, and the lower bounds from the row, lift and eighth counts for both digits and all eighteen formal absence counts. Compare with [the transcript](exposed.txt).

~~~sh
python3 -B exposed.py | diff -u exposed.txt -
~~~
