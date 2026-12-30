# Adding absent classes to a cover with a full witness set

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses and notation of the full-set theorem](../oneFull/README.md#conditional-theorem). At least one of the following holds.

* $A$ has all four quarters, **600 occurs** and **at least two of 240, 400 and 1200 occur**.
* $B$ has all four quarters and **both 280 and 420 occur**.

The two alternatives by themselves assert only occurrence of the extra classes. In particular if one set is smaller than four the other satisfies its entire conclusion. When $|A|+|B|=6$ **both lists of required occurrences hold**, even for the set of size two.

**At least one of 280 and 420 always occurs.** If 420 is absent, both sets are full, and 280 has a private point. In particular 420 occurs whenever $|B|=3$.

## Monotonicity under additions

Add any selection of absent labels from the [quarter inventories](../reserves33/README.md#proof-of-the-obstruction) with any residues. These have mixed types 5, 7, 25 or 35, and each modulus is one less than a prime. This gives another finite cover by distinct allowed moduli with the same frame, word, geometry, orientation, 150 and 210. In particular neither deletion of an old class nor minimality of the cover is used.

Use the same [grid](../liftR1/README.md#two-tests-on-the-same-grid) in both covers, choosing the exponents of 2 and 3 large enough at the outset to accommodate every addition. Refining a fibre beyond the old exponents would leave its old grid unchanged on each child. Indeed a realizing integer for a grid point can be moved to any such child while preserving all residues at the other primes by the Chinese remainder theorem.

On each fibre the available counts $r,t,l,k$ of rows, columns, lifts and cells can only increase. The set $V$ of pairs modulo 25 and 7 left by the fixed labels cannot increase. Hence a choice witnessing failure of either test still gives failure after the additions. In the first test its old choices use at most $l-1$ lifts and leave at most $k$ cells. In the second they use at most $l$ lifts and leave at most $k-1$ cells. Both witness sets therefore shrink or stay unchanged.

## Covering one quarter

For any $Q\in A$, if 600 is absent, place it on $Q$ in $R_0$ with the lift of 150 modulo 25. Alternatively if two among 240, 400 and 1200 are absent, place them on the two binary eighths of $Q$ in $R_0$, respectively. Since 3 does not divide 400, an added 400 can also reach $R_1$. Give 240 the digit of 150 modulo 5 and the others its lift modulo 25. On every such fibre 150 can now be omitted using the actual remaining choices, so $Q$ disappears from $A$.

For any $Q\in B$, either absent label 280 or 420 can be placed over $Q$ in $R_1$ with the two digits of 210 modulo 5 and 7. The support of 420 can include the other quarter of its half. The support of 280 can reach $R_0$ as well. On the chosen quarter of $R_1$ one may omit 210 in the second test, so $Q$ disappears from $B$.

If both alternatives of the theorem fail, use the relevant construction on each set that is full. The two inventories used here are disjoint, and the monotonicity just proved precludes restoring any missing quarter. The enlarged cover has neither set full, contradicting [the full-set theorem](../oneFull/README.md). If the original sum is six, either construction alone contradicts [the six-quarter bound](../sixQuarters/README.md).

## When one side is forced

If 280 or 420 is absent, only the first alternative can hold. In particular $A$ is full, 600 occurs and at least two of 240, 400 and 1200 occur. The same conclusion holds if 70 and 210 differ modulo 5. Indeed [the distinct-digit theorem](../allLeft/README.md) then requires $A$ full even after additions, and none of those additions changes either digit. In either situation 600 has a private point, since otherwise deleting it would preserve the indicated hypothesis and contradict its necessity.

Likewise, if 600 or two among 240, 400 and 1200 are absent, only the second alternative can hold. Then $B$ is full, and both 280 and 420 have private points by the same deletion argument.

## An absent 420

The class at 420 can cover the trace of 210 on an entire half since $\operatorname{lcm}(210,4)=420$. Suppose 420 is absent. The sum-six assertion rules out $|B|=2$, and the first two alternatives require $A$ full. If $|B|=3$, one half is contained in $B$. Adding 420 there leaves at most one quarter of $B$, contrary to the six-quarter bound. Thus $B$ is full too.

Now add 420 on either half. This leaves at most two quarters of $B$ and therefore exactly two. The sum-six assertion for this enlarged cover requires 280, so 280 was already present before adding 420. A redundant 280 could have been removed from the original cover without affecting any hypothesis or the absence of 420, contradicting this same necessity.

## Other available lengths

For a sum of six the same argument applies to **each** quarter of $B$ with the [entire inventory for one quarter](../reserves33/README.md). Its witnessing fibres cannot all be covered by the available supports. Give each added label the digits of 210 at the primes present in its mixed type. At each old witness a new row, column or cell allows deletion of 210. The same [ternary](../reserves33/README.md#ternary-capacity) and [binary](../reserves33/README.md#binary-capacity) restrictions follow. They also apply whenever $A$ is smaller than four, since $B$ must then remain full. Only absent labels are available for this argument.

## Control

The [check](audit.py) verifies the allowed moduli, supports, simultaneous placements and the finite alternatives. The [transcript](audit.txt) records the counts.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
