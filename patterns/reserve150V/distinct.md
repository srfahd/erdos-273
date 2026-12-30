# Eight required classes with distinct digits of 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses on the seventeen moduli](README.md#conditional-theorem). In particular the orientation is `111`. Suppose also that the residues of 70 and 210 differ modulo 5.

**At least eight of the seventeen moduli occur.** If exactly eight occur, 1008 is absent, the second witness set $B$ contains all four quarters and 210 has at least **twelve private residues modulo 25200**. The same statements hold in every subcover obtained by deleting members of $S$.

## Proof

By [the odd placements](../unionOdd/README.md) and [the simultaneous placements](../batchDistinctV/README.md), 280, 420, 112 and 336 occur, and 112 agrees with 28 modulo 4 and differs from it modulo 7. These conclusions apply in any of the stated subcovers. Thus $w\le3$ and $a\le1$ in the [table of absences](README.md#conditional-theorem).

Use the quarter of 112 in $H$. In the $2\times3\times6$ array of 150, the existing class at 112 covers one of the six digits on one eighth for all three thirds. Indeed $\gcd(112,600)=8$ and $112/8=14$. This is exactly one binary strip on one digit. Consequently the [capacity inequality](README.md#covering-one-trace) still holds **with $a$ replaced by $a+1$**. To see this, if a covering of the array uses the extra strip, permute the two eighths and the six digits to take that strip to the existing one. The other strips can all be placed as prescribed by inserting absent classes. This does not move 112 or any other existing class. If the extra strip is unused, no permutation is needed. Either way 150 would have no private point on this quarter.

The [enumeration](distinct.py) uses the six upper bounds $(2,2,3,1,4,1)$. Among the 720 profiles, 399 pass the strengthened inequality, all with at most nine absences. The [eight profiles with nine absences](distinct.txt) all have $n=1$ and $t\le1$.

## Equality and the second witness set

Assume exactly eight occur. By [necessity of 180](../all180V/README.md), 180 is present. Thus if $t=1$ the absent modulus from this group is 1800. Together with the four known occurrences this gives 29 possible inventories before testing the positions.

Fix a quarter $Q$ in $H$. Cover the whole trace of 210 there by adding absent classes. On the trace $x+210j$ write the coordinates of $j$ modulo 8, 3 and 5 as eighth, third and lift respectively. In $Q$ number the two eighths 0 and 1 locally. As for 150, a class at $m$ through a point fixes $j$ modulo $m/\gcd(m,210)$. In each step below take the residue through a point with the indicated coordinates.

* If 630 and 2520 are both absent, put them on thirds 0 and 2, respectively. On third 1 put 1008 on eighth 0 and any five of the six remaining labels on the five lifts of eighth 1. One label remains free.
* Otherwise the profile is $(0,1,3,1,3,1)$. Put the available one of 630 and 2520 on third 0. Put 1008 on eighth 0 of third 1. Use 700, 1050 and 4200 for lifts 0, 1 and 2 throughout $Q$. Use 2800 for lift 3 throughout eighth 1 and 1800 for lift 4 on third 1. Finally on third 2 take 6300 for lift 3 and 12600 for lift 4.

Each construction makes $Q$ unavailable to the [second test](../liftR1/README.md#two-tests-on-the-same-grid), as the actual positions after omission of 210 suffice there. By [the distinct-digit alternative](../allRight/README.md), every other quarter must now have a witness. This also holds if we assign any unused label arbitrarily. Witnesses in this enlarged cover imply witnesses on the same quarters before the additions, by [monotonicity](../sixReserves/README.md#monotonicity-under-additions). In particular additions of type 175 only shrink the set left by the fixed labels. Varying $Q$ proves fullness of $B$.

## Private residues of 210

For any given quarter $P$ choose $Q$ in $H$ different from $P$. The preceding constructions must leave some private point of 210 in $P$. Additions cannot create such a point. Permute the three thirds and the five lifts in the construction, keeping every old class fixed.

* In the first construction 630 covers one chosen third in all quarters. If there are at most two private residues of 210 in $P$, take a third containing one and send the unused label through the other. Each modulus divides 25200, so this removes both residues. Thus every quarter has at least three.
* In the second construction 1050 covers one chosen lift throughout the trace, so each quarter has at least two private residues. If $P$ also lies in $H$, 700 covers another lift on that half and 6300 covers a third lift on a chosen third there. This follows from the respective factors $5,10,30$ on $j$. For any three residues in $P$, use 1050 and 700 for up to two distinct lifts, and if necessary choose the lift and third of the remaining residue for 6300. Thus each quarter of $H$ has at least four.

The lower bound is $4\cdot3=12$ or $2\cdot4+2\cdot2=12$ respectively.

## Verification

The program checks each comparison also by covering the five ordinary digits and the sixth digit shortened by 112. With one available strip across all digits, take it on the eighth opposite 112, since using it on the same eighth would leave an entire six-digit eighth. Any ternary strips across all digits can be placed arbitrarily. The program also checks 116 quarter covers on all 120 positions of 210 and the strips used in the other quarters.

~~~sh
python3 -B distinct.py | diff -u distinct.txt -
~~~
