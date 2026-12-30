# Consequences of the three-quarter bound

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Hypotheses

Assume [the frame and estimates for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem), word `0100100`, [geometry 555T](../loss0100/README.md#geometry), with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Write $a_m$ for the residue of the class with modulus $m$. In this note use orientation `101` or `111` unless otherwise stated. The [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) $A,B$ refer to the first and second tests, respectively.

By the [three-quarter theorem](../closeCross/README.md), $A$ has at least three quarters. If it is proper, it has exactly three and $B$ has all four. Independently, [40 has private points in both regions](../spot40/README.md) and [240 occurs with a private point](../spot240/README.md) in all eight orientations under this placement of 150 and 210.

## What missing classes force

**If 600 is absent, or if both 400 and 1200 are absent, then $A$ and $B$ are full. In either case 70 and 210 agree modulo 5, 280 has a private point, and 420 is odd with a private point.** If both 400 and 1200 are absent, 600 has a private point. If 600 is absent, at least one of 400 and 1200 occurs.

To see this, suppose one of the two indicated omissions holds. If $A$ were proper, [the necessary occurrences](../closeCross/README.md#consequences) would contradict that omission. So $A$ is full. Choose any quarter. In the first case add 600 there in $R_0$ with the lift of 150. In the second case add 400 and 1200 on its two binary eighths, each with the lift of 150 and with 1200 in $R_0$. These additions are admissible since 601, 401 and 1201 are prime. They preserve the frame and geometry. By [monotonicity and the quarter construction](../sixReserves/README.md#monotonicity-under-additions), the new $A$ loses the chosen quarter, and $B$ cannot grow.

Now $B$ is full in the enlarged cover, hence also in the original one. Apply [the common digit theorem](../allLeft/README.md), [the necessity of 280](../closeCross/README.md#consequences) and [the location of 420](../full420/README.md) to the enlarged cover. These conclusions concern classes left unchanged, so the original cover also has the common digit, 280 and odd 420. Either of the latter two classes, if redundant in the original cover, could first have been deleted, preserving the omission, contrary to what was just proved. The two omissions cannot hold together because adding 600 in the first case forces one of 400 and 1200 in the enlarged cover. When both 400 and 1200 are absent, deleting a redundant 600 would give the impossible simultaneous omissions.

In particular, **if $|B|=2$, then 600 has a private point**. It must occur by the preceding result. Removing a redundant 600 could create new second-test witnesses in at most one quarter of $R_1$, since its modulus is divisible by 8. The modified $B$ could not become full, a contradiction.

## When neither 420 nor 600 has a private point

Suppose both classes occur and neither has a private point. There is a point covered by the pair alone. Otherwise deleting both would give a cover without 600 and without 420, impossible by the first result above. Every point lost on deleting both belongs to their intersection, one residue class modulo $\operatorname{lcm}(420,600)=4200$, because neither class has a private point.

Both must lie in $R_0$. Indeed deleting 600 alone forces 420 odd, so both are odd by intersection and they agree modulo 6. The progression covered by 6 cannot contain a point covered by this pair alone. If both were in $R_1$, then after deleting 600 the set $B$ would be full. By the second grid test, 420 would have private points in both quarters of its half. The class at 600 could have covered only one of these quarters, contradicting redundancy of 420.

In $R_0$, the class at 600 is an active lift on every fibre of its quarter. The first grid test would give that lift a private point there, so this quarter is the unique missing one in $A$. Moreover **700, 1050 and 4200 must all occur**. Each divides 4200 and each is one less than a prime. If one were absent, delete both 420 and 600 and add the absent class on the residue of their intersection. This covers all lost points while preserving the hypotheses and contradicts the impossibility of simultaneous absence. This argument does not assert that the three additional classes are individually indispensable.

For each $m\in\lbrace 700,1050,4200\rbrace$ there is a point covered by $m$ and by no label outside $\lbrace m,420,600\rbrace$. Otherwise its entire trace is covered by labels outside this latter set, so after deleting 420 and 600 one could move it to cover the intersection. This gives the same contradiction. The point need not be private in the original cover.

In orientation `111` in this case, 70, 210, 100 and 150 all use the same digit at 5. To see this, the four rows of 10, 30, 40 and 60 are distinct by the argument below. Since $A$ is proper, 70 and 210 [agree modulo 5](../allLeft/README.md). Their digit avoids 10 and 30 by [privacy of 70 in both regions](../both70/README.md#conditional-theorem). It avoids 40 by the second-test witness in quarter 1, and it avoids 60 by [redundancy of 420](../both70/README.md#consequence-at-420). Thus it is the fifth digit. Deleting 600 makes $A$ full, so at the first-test witness in quarter 1 the two lifts at 100 and 150 must also use this fifth digit. These four addresses have not changed. If the missing quarter was 1, deleting 420 instead also makes $A$ full. At the resulting first-test witness in quarter 1, the three lifts of 100, 150 and 600 must be distinct lifts of that fifth digit. The intersection of 420 and 600 then puts 420 on it as well.

## The row of 40

For both orientations 100 and 150 differ modulo 25 and avoid the rows of 10 and 30, and 150 avoids the row of 60, by [the two halves](../close13/README.md). Suppose either 100 or 150 is congruent to 40 modulo 5. On quarter 1 of $R_0$, the whole corresponding lift lies in the row of 40. By [simultaneous privacy](../liftR1/README.md#private-columns-in-the-progression-of-30) that quarter cannot be a first-test witness. Thus $A$ is `023` and $B$ is full.

**In this situation 240, 280, 420 and 600 all have private points. Also at least one of 400 and 1200 occurs.** Indeed the necessary occurrences for a proper $A$ apply. Deleting any one redundant class among these four moduli would preserve the collision and hence the properness of $A$, contradicting its necessity. There is also an integer covered by 400 or 1200 and by no label outside this pair, since otherwise both could be deleted. This last assertion is about the union. A point common to both classes need not be private for either individual class.

In orientation `111` the digits of 10, 30, 40 and 60 modulo 5 are all distinct. Use [the private point of 40 in region 0](../spot40/README.md) and [the witness on the half of 100](../close111/README.md) where 10, 30 and 60 are active together. At that witness both lifts avoid those three rows. Thus either **100 and 150 are two different lifts of the fifth digit**, or one or both use the digit of 40 and all the consequences of the preceding paragraph hold. In particular if their digits differ modulo 5 we are in the latter case. Then on any first-test witness in quarter 3 the three rows and two lifts use all five digits. No additional type 5 row can be active there, since it would coincide with a row or contain a lift. For instance, if 270 is in $R_0$, its entire ninth is unavailable for such a witness.

## Verification and limits

The [aggregate check](check.py) reads both sets of transcripts and separates unsuccessful diagnostics. See [the three main drivers](../closeCross/README.md#verification) for the weighted inequalities and the additional replay commands in [the 023 comparison](../try023/README.md#verification), [the other triples](../full420/README.md#verification), [both regions of 40](../spot40/README.md#reproduction) and [the two lifts of 40](../spot240/README.md#verification).

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The [local examples](../local023/README.md) show that the two grid tests by themselves allow the first witness set `023`. They do not construct a global covering system. The results here do not exclude the remaining witness sets, the geometry, the row or Erdős problem 273.
