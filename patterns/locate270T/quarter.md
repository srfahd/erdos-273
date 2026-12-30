# Fourteen private pairs in the quarter of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [external estimates](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, 150 with 30 and 210 with 42 modulo 6. Here we do **not** prescribe either witness set.

**There is a first-test witness in the quarter of 40. On a single such fibre there are at least fourteen distinct pairs of residues modulo 25 and 7 represented by private points of the six classes at 10, 30, 40, 60, 100 and 150.** Each class has at least one such pair. The two lifts of 100 and 150 are distinct modulo 25 and lie on the same row modulo 5. Also 600 has a private point, and removing 240, 400, 600 and 1200 exposes at least four distinct residues modulo 1200.

A private point is an integer covered by just one of the classes. The count below concerns distinct pairs of residues on the grid, with all binary and ternary coordinates fixed simultaneously.

## Existence of the fibre

By [the three-quarter theorem](../closeCross/README.md), if quarter 1 of 40 were missing from $A$, then $A$ would consist of quarters 0, 2 and 3 and $B$ would be full. This is precisely [the excluded configuration](README.md#conditional-theorem). Thus $1\in A$.

Fix a witnessing fibre in that quarter in the progression of 30. Use [the grid and the first test](../liftR1/README.md#two-tests-on-the-same-grid) with $r,t,l,k$ denoting the numbers of active rows, columns, lifts and cells respectively. Write $V$ for the pairs of residues modulo 25 and 7 left by the fixed labels. Any element of $V$ lies under an active grid label, and one lying under only one such label represents a private point.

On this fibre 10, 30, 40 and 60 give four rows, 100 and 150 give two lifts and 70 gives a cell. On [a first witness](../liftR1/README.md#private-columns-in-the-progression-of-30) all rows are distinct and all lifts are distinct and outside the rows. Hence $r=4$, $2\le l\le5$ and $k\ge1$. All lifts lie on the fifth row.

## An exact test with four rows

For each of the five rows $x$ and each choice of $l-1$ of its five lifts, erase those lifts from $V$ on that row. The first test is equivalent to requiring **at least $t+k+1$ surviving columns on that row** for every such choice.

Indeed take the four other rows and use the $t$ columns to remove as many surviving columns as possible. The first test requires at least $k+1$ cells afterwards. Conversely every choice of at most four rows misses some row, and deleting at most $l-1$ lifts and $t$ columns leaves at least $k+1$ cells on that row alone. In particular $t+k\le6$.

Suppose a set of pairs on one row still meets at least $m$ columns after removing any $l-1$ lifts of that row. Its cardinality is at least
```math
D(m,l)=m+(l-1)\left\lceil\frac{m}{6-l}\right\rceil .
```
To see this, order the five lifts by increasing number of pairs. The smallest $6-l$ counts sum to at least $m$, so every other count is at least the displayed ceiling. In particular $V$ has at least $5D(t+k+1,l)$ elements.

## Private pairs

Let $k_x$ count the actual cell labels on row $x$, and write $j$ for this count on the fifth row. On any of the four rows occupied by a row label, apply the exact test and discount up to $t$ columns of actual column labels and $k_x$ columns of actual cell labels. No lift is present on that row. The remaining columns contain private pairs of the row label. This holds after **any** deletion of $l-1$ lifts, so that class has at least $D(k+1-k_x,l)\ge l+k-k_x$ private pairs.

For either lift of 100 or 150, erase the other $l-1$ actual lifts from the fifth row. Outside the columns of actual column labels and cell labels on that row, all surviving points of $V$ must lie in the chosen lift. The exact test gives at least $k+1-j$ private pairs of that lift.

These six classes have disjoint positions on the grid. Summing the bounds and using $\sum k_x=k$ over all five rows gives
```math
4(l+k)-(k-j)+2(k+1-j)
=4l+5k+2-j\ge 4l+4k+2\ge14 .
```

The constant 14 is sharp for this isolated first test. Take the fifteen points $(x+5i,i)$ with $0\le x<5$ and $0\le i<3$. Use rows 0 through 3, lifts 4 and 9 on the fifth row and one cell on that row in column 2. There are no column labels. Erasing any lift leaves at least two columns on each row. Each of the four row labels has three private pairs, each lift one. This model makes no assertion about existence of an integer cover.

## Consequences for additional moduli

The witness conclusion applies to every cover satisfying the hypotheses. The moduli 240, 400, 600 and 1200 are admissible since 241, 401, 601 and 1201 are prime. The replacements below preserve the frame, word, geometry, orientation, 150 and 210. They need not preserve the old sets $A,B$.

* **600 has a private point.** If it is absent or redundant, remove it if present and put it on the trace of 150 in quarter 1. This trace is a single class modulo 600. On each fibre there, the new cover's actual grid choices omitting 150 suffice with one fewer lift than available. This contradicts the witness conclusion. If 600 lies in this quarter of $R_0$, it is active on every witness there, with a third distinct lift on the fifth row. Now $l\ge3$, so the six classes in the theorem have at least **18** private pairs and 600 has at least one more.
* **For every pair from 240, 400 and 1200 some integer is covered only within that pair.** Otherwise remove both if present. Place them over the trace of 150 on opposite eighths of quarter 1 in $R_0$ as in [the quarter construction](../sixReserves/README.md#covering-one-quarter). Use the digit of 150 at 240 and its lift at 400 and 1200. The extra support of 400 in the other progression is harmless. Again the actual assignments can spare 150 everywhere in the quarter. The point for a pair can belong to both members. Independently [240 always has a private point](../spot240/README.md#consequence-for-240).
* **If 400 or 1200 is absent, each of the two eighths of quarter 1 in $R_0$ has a witness.** Otherwise insert the absent label on the eighth containing all the witnesses with the lift of 150. It permits omission of 150 there and [cannot create witnesses](../sixReserves/README.md#monotonicity-under-additions) on the other eighth. In particular, if 240 is in that quarter in $R_0$, both 400 and 1200 have private points. Indeed the eighth with 240 has five row labels and admits no witness, and deleting a redundant 400 or 1200 would preserve this obstruction.

## A test for reassignment modulo 1200

Remove the four classes at 240, 400, 600 and 1200 whenever present. Let $E$ be the set of residues modulo 1200 represented by integers left uncovered. For $m$ dividing 1200 let $C_m(a)$ be all residues modulo 1200 equal to $a$ modulo $m$. For **every** $a,b$ and $d\in\lbrace240,600\rbrace$ we have
```math
\left| E\setminus\big(C_d(a)\cup C_{400}(b)\big)\right|\ge 2 .
```
Indeed if at most one residue remains, add the two classes and, if necessary, the remaining residue at 1200. This covers every integer while omitting one of the two compulsory moduli 240 and 600. Conversely, a reassignment of these four labels that omits either of those moduli would violate the inequality. The projection works here because all four moduli divide 1200.

It follows that $4\le |E|\le 10$. The original four classes can contribute at most $5+2+2+1$ residues to $E$. Indeed of the three residues from 400 at least one is already covered by the [fixed frame](../trim88/README.md#conditional-theorem). For an odd class the residues run through the three odd residues modulo 6, including 1. A class divisible by 4 is covered by 4. In the remaining case the residues run through 2, 6 and 10 modulo 12, including the class of 12. If $|E|\le3$, one class at 240 and one at 400 can cover all but at most one. For equality at four the elements of $E$ must be pairwise distinct modulo **each** of 240, 400 and 600, since a coincidence lets one of the two classes in the inequality cover two residues and the other cover a third. Thus all four original classes have private points. If either 400 or 1200 is absent, $|E|\ge5$ and **both 240 and 600 have private points in at least two residues modulo 1200 each**. To see the last assertion, fix the actual other compulsory class and the remaining optional class. A class at 1200 is contained in one at 400, so the inequality leaves at least two residues for the compulsory class in question alone.

The lower bound four is attained in this finite reassignment test by $E=\lbrace3,5,9,11\rbrace$ with one residue for each modulus. A second example is $E=\lbrace3,243,5,605,9\rbrace$ with 240 at 3, 600 at 5 and 400 at 9. There is no 1200. These examples test just the inequalities and coverage of the indicated residues.

## Check

The [finite check](quarter.py) verifies the degree and allocation bounds and the example, including all 806 choices of rows and lifts in its first test. It also tests the two abstract reassignment examples and uses no external inputs. Compare with [the transcript](quarter.txt).

~~~sh
python3 -B quarter.py | diff -u quarter.txt -
~~~
