# Distinct rows at 70 and 210 and the quarters of 280 and 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for three odd classes](../unionOdd/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, 150 is in $R_0$, 210 is in $R_1$, the digits of 70 and 210 at 5 are distinct, and the orientation is `101` or `111`. Number the four odd quarters modulo 8 as in [the lift comparison](../liftR1/README.md#conditional-theorem), with 40 on $q=1$. Both 280 and 420 are odd and have private points. Write $a_m$ for the residue at $m$.

**Suppose $a_{280}=a_{210}$ modulo 70.** Then $a_{210}\ne a_{30}$ modulo 5. The following restrictions hold.

* In `111` the class at 280 **cannot occupy the quarter of 40**.
* In `101` if it occupies that quarter, 10, 30, 40, 70 and 210 have pairwise distinct digits at 5.
* In either orientation, if 280 occupies the half of 60, the digits of 10, 30, 60, 70 and 210 at 5 are pairwise distinct. If 280 occupies the half of 28, then $a_{210}\ne a_{28}$ modulo 7.

**Suppose $a_{280}=a_{420}$ modulo 70 and 280 and 420 use the same half.** In `111` one has $a_{280}=a_{420}=a_{70}$ modulo 5 in either of the following situations.

* 420 is in $R_1$ and 280 is in quarter 1.
* 420 is in $R_0$ and 280 is in quarter 3.

In both situations 10, 30, 40 and 60 have four distinct digits at 5 and avoid this common digit.

## Simultaneous witnesses

Fix $F$ equal to the class at 280 or 420. Use [the grid and notation](../liftR1/README.md#two-tests-on-the-same-grid) in which $r,t,l,k$ count active labels of types 5, 7, 25 and 35 on a binary and ternary fibre. On some fibre of the support of $F$ in $R_0$ or $R_1$, the grid admits **no** covering by $r$ rows, $t$ columns, $l$ lifts and $k-1$ cells, with the extra requirement in $R_1$ that two of these cell positions occupy distinct rows.

Indeed otherwise use [local replacement](../cellGrid/README.md#local-replacement) on every such fibre, omitting $F$. Assign the two different rows to 70 and 210 in $R_1$. This retains the common hypothesis for [case P or D](../unionOdd/README.md#proof) of the omission comparison on every fibre, including the fibres outside the support of $F$, where the original choices are kept. In $R_0$ only 70 is marked. All compulsory lengths are counted with multiplicity, including the column of 126 where active. The binary and ternary addresses of all retained labels are unchanged. The omitted odd label may be given a nominal small address.

On this witnessing fibre the following hold.

1. In $R_0$ every active label of types 5, 7 and 35 has a private point by the [ordinary cell argument](../cellGrid/README.md#without-a-pair).
2. In $R_1$ the same conclusion holds except possibly for one of 70 and 210. Indeed discarding an unmarked type 35 position without private points would retain the required pair. If a row or column has no private point, move it onto the cell of $F$ and discard $F$ instead. For the original rows, columns and lifts, the number of remaining projected cells is at least $k-1$. Otherwise a spare position allows two different rows, using $k\ge3$. At equality all these cells are on one row, since two different rows would suffice for the smaller covering. There can therefore be just one position outside that row, one of 70 and 210, and all other positions are private. If the count is $k$, all are private. In particular **every** active type 35 position has a private point if $F$ uses a digit at 5 different from those of both 70 and 210.
3. In either progression, if 100 is active and agrees with 40 modulo 5 on the quarter of 40, $F$ has private points on at least two different lifts modulo 25. Otherwise move the position of 100 to the lift containing those points and omit $F$. The old position is covered by 40 and any required pair is unchanged.

## Deductions

If 280 agrees with 210 modulo 70, its entire trace in $R_1$ is covered by 210. Hence its witnessing fibre is in $R_0$. The active singleton rows are distinct and avoid both 70 and 280 by privacy. These latter two have different rows by hypothesis. This leaves only three possible singleton rows. Labels 10 and 30 are always active, 40 is active in quarter 1 and 60 in its half. Four such rows are impossible, and three exhaust the available digits. When 28 is active its column must avoid that of 280. These are precisely the first restrictions.

For the other assertion, 280 and 420 have identical traces on the quarter of 280 in the progression of 420. Neither can have a private point there. If 420 is in $R_1$ and 280 is in quarter 1, the witness of 280 must be in $R_0$ on quarter 1. If 420 is in $R_0$ and 280 is in quarter 3, the witness of 420 must be in $R_0$ on quarter 1, the other quarter of its half. Both alternatives give an $R_0$ witness in `111` with 10, 30, 40 and 60 active, leaving one common row for 70 and the witnessing label.

## Control

The [check](audit.py) verifies the two support intersections and enumerates singleton and cell digits on witnesses in $R_0$. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
