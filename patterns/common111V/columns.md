# Private residues in the progression of 42

Assume [the common-digit theorem and its hypotheses](README.md#conditional-theorem). Write $G$ for the common digit modulo 5 of 70 and 210. They have different digits modulo 7. Let $M=25200$. A private residue of a class means a residue modulo $M$ containing at least one integer covered by that class alone. All counts below take place in the progression $R_1$ of 42 modulo 6.

**The seven classes at 10, 28, 40, 42, 70, 100 and 210 together have at least 13 different private residues in $R_1$.** If $a$ of the seventeen moduli in [the set $S$](../private32V/exposed.md#conditional-theorem) are absent, this lower bound increases to **$13+6a$**. We use $a$ for absences in the cover in which private points are counted.

## Counting thirteen

Number the four odd residues modulo 8 so 28 occupies the even quarters, 40 occupies quarter 1 and 100 occupies quarters 1 and 3. Let $B$ be the set of quarters admitting a fibre of $R_1$ satisfying the [second grid test](../liftR1/README.md#two-tests-on-the-same-grid), and put $k=|B|$. We have [at least two such quarters](../closeCross/README.md#conditional-theorem).

Recall the local test. Fixing the binary and ternary coordinates gives a grid of pairs modulo 25 and 7. The active labels of types 5, 7, 25 and 35 may be placed on rows modulo 5, columns modulo 7, lifts modulo 25 and cells modulo 35 respectively. On a witnessing fibre no choice can cover the residual grid using one fewer cell. A private pair of a label is a grid point containing a private point of that label. Different private pairs in a given quarter give different residues modulo $M$. Private residues belonging to different labels cannot coincide, since each of the seven moduli divides $M$.

On one witness in each quarter of $B$, count the following pairs.

* The cells of 70 and 210 and the column of 42 each have a private pair. The row of 10 has private pairs in at least two columns by [the private-column rule](../liftR1/README.md#private-lifts-in-the-progression-of-42), since the two cells are on row $G$. This gives five pairs.
* On an even quarter add one pair for 28. In quarter 1 add two for 40, by the same rule.
* In quarter 3 there must be a sixth pair among the seven labels. Suppose only the five pairs above occur. If 100 is on a different row from $G$, its lift has no private pair and is disjoint from the cell of 210. Put this lift on the unique private pair of 210 and omit that cell. If 100 is on row $G$, move the row of 10 to $G$. This covers the old lift of 100 and both cells of 70 and 210. The old row of 10 is disjoint from all three. Its only two private pairs can be covered by the released lift and one released cell. In both cases the remaining labels keep their positions and we have saved a cell, contrary to the test.

This gives at least $6k+1$ private residues. Indeed quarter 1 supplies the extra unit if present in $B$. Otherwise add [a private point of 40 in $R_1$](../spot40/README.md#conditional-theorem) from quarter 1. Since $k\ge2$ the first assertion follows.

## Allowing absent labels

Insert any subset of the $a$ absent labels at arbitrary positions. Such additions preserve the hypotheses. They cannot create private points for an old label, or create a new witnessing quarter. For the latter fact use [monotonicity under additions](../sixReserves/README.md#monotonicity-under-additions). The variable grid counts can only increase, while an addition outside the four variable types can only shrink the residual grid. Old fibres can first be refined by the Chinese remainder theorem. The new witness set is therefore a subset of $B$ and still has at least two members.

Any selection of at most $a$ old private residues may be removed from the private count by such additions. Assign each selected residue to a different absent modulus by reduction, which covers all its representatives since that modulus divides $M$.

For a fixed label among 10, 42, 70 and 210, let $n_q$ count its private residues in quarter $q\in B$. A surviving witness requires $n_q\ge h$, where $h=2$ for 10 and $h=1$ for each other label. Put $x_q=n_q-h+1$ and $c=\lceil(a+1)/(k-1)\rceil$. Leaving out an index of largest $x_q$, the sum of the others must exceed $a$. Otherwise we could erase $x_q$ private residues in each of the other quarters, leaving at most one possible witnessing quarter. Hence $\max_q x_q\ge c$ and

```math
\sum_{q\in B}n_q\ge k(h-1)+a+1+c.
```

In every enlargement 28 and 40 together still have at least two private residues in $R_1$. If there is an even witnessing quarter count 28 there and 40 in quarter 1. Otherwise both odd quarters witness and 40 has two private columns. Thus the original cover contributes at least $a+2$ from these two labels together.

Writing $N$ for the private count in the theorem, addition of these bounds gives

```math
N\ge \max\lbrace 6k+1,\ k+6+5a+4c\rbrace .
```

For $a\le k-2$ the first term suffices. Otherwise $c\ge2$ and $a\le c(k-1)-1$. The second term minus $13+6a$ is at least $k-6+(5-k)c\ge0$ for $2\le k\le4$. This proves the second assertion.

## Exposure after deleting thirty classes

Use the [same sets of moduli $T,P,S$ and the same projection $E$](../private32V/exposed.md#conditional-theorem). Remove the classes at these thirty divisors of $M$ and count the different residues modulo $M$ attained by integers left uncovered. Then

```math
|E|\ge\max\lbrace70,65+27a\rbrace.
```

For the linear bound first delete redundant members of $S$ until the cover is minimal under those deletions. The projection $E$ is unchanged. For the rest of the proof take $a$ to be the new absence count, which can only have increased. The [first-region count](../private32V/exposed.md#the-first-region) gives $32+18a$ private residues from $T$ in $R_0$, with two additional residues if $G$ is different from the digit of 40. The bound just proved gives $13+6a$ in $R_1$ from $T$. Finally [the count for the other twenty labels](../private32V/exposed.md#private-residues-and-available-labels) gives at least $20+3a$ from $P\cup S$. These three sets of private residues are disjoint and lie in $E$. Their sum gives $65+27a$. The term 70 follows from the [earlier exchange](../private32V/exchange.md#conditional-theorem).

One can instead retain the bound depending on $k$. If $G$ is the digit of 40, quarter 1 cannot witness since 40 covers 70 there, so $k\le3$. Thus $k=4$ guarantees the two extra residues in $R_0$.

For $k\ge3$ one more unit can be retained in the insertion count. If both even quarters witness, 28 gives at least two residues and 40 alone gives at least $a+1$, since it has a private point in $R_1$ after any additions. Thus together they give $a+3$. If an even quarter is missing, we have $k=3$ with quarter 1 present. Then $G$ is different from the digit of 40, and we may spend one of the two extra residues of $R_0$ instead.

With $a$ measured before the preliminary deletions we obtain the uniform bound

```math
|E|\ge \min_{2\le k\le4}
\left(52+2[k=4]+21a+
\max\lbrace 6k+1,\ k+6+[k\ge3]+5a+4\lceil(a+1)/(k-1)\rceil\rbrace\right).
```

Indeed every expression in this minimum is nondecreasing in $a$. The [arithmetic check](columns.py) enumerates the minima over the possible excess counts after clipping them to $a+1$. The last column in [its output](columns.txt) also retains the previous bound 70.

~~~sh
python3 -B columns.py | diff -u columns.txt -
~~~
