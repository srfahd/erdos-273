# Thirty-two private pairs on four fibres

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the four-quarter theorem](../fullA111V/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42.

**In $R_0$ choose any one first witness in each quarter. Between the four fibres, private points of the classes at 10, 30, 40, 60, 70, 100 and 150 realize at least 32 different residues modulo 4200.** We count pairs of residues modulo 25 and 7 together with their quarter. This distinguishes residues modulo $4200=\operatorname{lcm}(6,8,25,7)$ within $R_0$.

Call the five distinct digits modulo 5 by the names $10,30,40,60,F$, where $F$ is shared by the two distinct lifts of 100 and 150. This follows from [the witness in quarter 1](../locate270T/quarter.md). Write $G$ for the digit of 70. Its [private point in the region of 30](../both70/README.md) rules out digits 10 and 30. The following table gives the bounds on separate fibres.

| $G$ | Quarter 1 | Quarter 3 | Quarter 0 | Quarter 2 | Total |
|---|---:|---:|---:|---:|---:|
| 40 | 15 | 9 | 4 | 4 | 32 |
| 60 | 15 | 12 | 4 | 4 | 35 |
| $F$ | 14 | 11 | 5 | 5 | 35 |

## Trading a row for lifts

Fix a witness. Use [the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) with the actual numbers of row, column, lift and cell positions denoted by $r,t,l,k$. Let $V$ consist of the pairs modulo 25 and 7 attained on this fibre by points uncovered by the fixed labels. Every pair of $V$ under exactly one active grid label gives a private point of that label. Count the following distinguished row labels $D$ and distinguished lifts $J$, with $j=|J|$.

| Quarter | $D$ | $J$ |
|---|---|---|
| 1 | 10, 30, 40, 60 | 100, 150 |
| 3 | 10, 30, 60 | 100, 150 |
| 0, 2 | 10, 30 | 150 |

The argument allows any further active labels on the grid. A *cell* is a residue pair modulo 5 and 7. After choosing at most $r$ rows, $t$ columns and $l-1$ lifts, the remaining pairs of $V$ project to at least $k+1$ cells.

* For a lift in $J$, omit that lift and keep all other rows, columns and lifts. All surviving pairs outside the $k$ original cell positions are private to the omitted lift. If $G\in D$, the cell of 70 is under an unchanged row. Thus the omitted lift has at least $1+[G\in D]$ private pairs.
* For $x\in D$, move that row to $F$ and replace the $j$ lifts of $J$ by **any** $j-1$ lifts on $x$. Keep the other rows, columns and lifts. Every remaining pair outside the original cells is private to $x$. If $G$ belongs to $(D\setminus\lbrace x\rbrace)\cup\lbrace F\rbrace$, a selected row covers the cell of 70. Hence at least one private column, or two in this last case, remain after any such deletion. Before deletion there must be at least
```math
j+[G\in (D\setminus\lbrace x\rbrace)\cup\lbrace F\rbrace]
```
private pairs for $x$. Indeed $j=1$ or 2, and when $j=2$ one may delete a lift containing any one private pair.

If $G$ lies outside $D\cup\lbrace F\rbrace$, add one to the sum of the baseline counts. Either 70 has a private pair on this fibre, or its cell is unnecessary in both arguments. In the latter case one gets an extra private pair for **each** distinguished label. Indeed all positions removed or moved were on rows other than $G$. On row $G$ any pair that relied on 70 together with another covering cell still has that other cell, and all previously covering rows, columns and lifts there remain available. Thus the pairs outside the other $k-1$ cell positions are private to the label under test. These alternatives give the table.

All seven moduli divide 4200. Private residues counted for different labels are disjoint, and the four quarters are disjoint as well.

## Sharpness for the four isolated first tests

Use the same digits on every grid where the corresponding label is active. The rows of 10, 30, 40 and 60 are respectively 0, 1, 2 and 3. The lifts of 100 and 150 are 9 and 4 modulo 25. The column of 28 is 2. The cell of 70 is $(2,0)$, so its row is that of 40. In coordinates modulo 25 and 7 take the following sets $V_q$.

* On quarter 1 take $(x+5i,i)$ for $x=0,1,2,3$ and $i=0,1,2$, together with $\lbrace 4,9\rbrace\times\lbrace 0,1\rbrace$. Each row retains two columns after erasing any one lift.
* On quarter 3 take $(x+5i,i)$ for $x=0,1,3$ and $i=0,1$, together with $(4,0),(9,1),(2,0)$. Any three rows miss two rows containing together at least three cells, and one lift can erase only one cell.
* On each even quarter take $\lbrace 0,1,4\rbrace\times\lbrace 1,2\rbrace$ together with $(2,0)$. Any two rows miss at least two occupied rows. If these include row 2 then the other row has two columns disjoint from its column. Otherwise two rows each have two columns. In either case deleting one column leaves at least two cells.

The actual labels cover these sets. Counting pairs private to 10, 30, 40, 60, 100, 150 or 70 gives $15+9+4+4=32$ on the four grids, counted with their quarters. The [finite check](sharp32.py) verifies coverage, all 1,738 first-test choices and the counts in [the transcript](sharp32.txt). This establishes sharpness for these tests alone and makes no claim that the four sets can come from an integer cover.

## Further consequence

[Removing thirty divisors of 25200](exposed.md) and [reassigning twenty of them](exchange.md) give at least 70 exposed residues. Accounting for the joint coverage on the grid is essential for the improvement over the private counts.
