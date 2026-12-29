# Consequences of the location of 60

Use the original coordinates and [the frame and estimates of the twelve-pair theorem](../finish1100/README.md#conditional-theorem). In particular $R_0$ contains 30 and 60, and $R_1$ contains 42 and 66. A private point is covered by exactly one of the classes. The [private points of 60](../routes389/README.md) form a nonempty set $P$.

## An exchange valid in every geometry

Choose finitely many admissible proper multiples $m$ of 60. Each chosen modulus is either absent or has a class contained in **one common class** modulo 60 in $R_1$. Then $P$ cannot be covered by choosing one residue class for each of the selected moduli.

Indeed, put 60 on the common class in $R_1$, choosing any such class if all selected moduli are absent. Move or insert the selected classes so as to cover $P$. The old selected classes are covered by the new 60. Every nonprivate point of the old 60 had coverage by an unchanged class, since the selected classes were disjoint from it. All other points retain coverage. This gives another finite cover, with the same frame and distinct admissible moduli, but with 60 in $R_1$. The [exclusion of `0101100`](../finish1100/README.md) rules this out.

For example, consider 180 and 420, with 181 and 421 prime. On the old class $a_{60}+60t$ write $S$ for the pairs $(t\bmod3,t\bmod7)$ represented by $P$. A class modulo 180 selects a row and one modulo 420 selects a column.

* If 180 is absent or lies in $R_1$, at least two rows are occupied.
* If 420 is absent or lies in $R_1$, at least two columns are occupied.
* If both may be selected together, no row and column cover $S$. In particular the complement of any one row contains points in at least two columns.

## Normalizing the two classes at 7

Now assume `555T` or `553T` and suppose 70 has no private point in $R_0$. By [the location of 210](../near0100/README.md#consequences-at-210) and the [agreement theorem for 555T](../other0100/README.md) or [its counterpart for 553T](../other553T/README.md), the classes at 70 and 210 give two disjoint classes modulo 210 in $R_1$ on the same digit at 5. Their digits at 7 form a set $B$ of size two.

Suppose [the odd class at 28](../trim108/README.md) uses a digit of $B$ modulo 7. By [the exchange for multiples of 210](../other0100/exchange.md), 420 occurs in $R_1$ with the common digit at 5 and a digit at 7 outside $B$. In particular the private points of 60 occupy at least two columns of $S$.

**In searching for a cover in this subcase one can require that 28 avoid both digits of $B$.** In the collision case interchange the two traces if necessary so that 210 is the class meeting 28. This is possible because $R_0$ is covered without 70. Put 210 on the projection of 420, and put 420 on the half of the old class of 210 left uncovered by 28. The unchanged digit of 70 and the new digit of 210 both avoid the digit of 28. The old 420 was in $R_1$, so this operation leaves coverage of $R_0$ by the classes other than 70 unchanged.

## A private point after omitting 70 locally

In these same two geometries [270 must lie in one of the two progressions](README.md) by the calculation for `555T` and [its transfer to 553T](../demand553/README.md). After ignoring the part of 70 in $R_0$, the class at 270 must have a private point in this modified list. Otherwise delete 270 and restore the whole class at 70. This gives a cover with no private point of 70 in $R_0$, contradicting the same location result. In $R_1$ this point is private already. In $R_0$ its only possible other covering class in the original list is 70. If that happens, exchange the two roles at 70 and 210. Their digits at 7 differ, so the new 70 misses this point. In either case a cover in the stated subcase can be chosen with a private point at 270. The last exchange preserves $B$, so both normalizations hold simultaneously. These assertions concern a choice of cover.
