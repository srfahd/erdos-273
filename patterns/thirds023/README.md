# Locating 180 and fixing the digit of 270 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. We use [orientation `111` and the specified witness sets](../joint023/README.md#theorem-for-the-specified-witness-sets). In particular $A$ consists of quarters 0, 2 and 3, and $B$ of all four quarters. Write $a_m$ for the residue at modulus $m$. A digit is a residue modulo 5. The half $H_0$ of 28 consists of quarters 0 and 2, the half $H_1$ of 60 of quarters 1 and 3.

## Conditional result

**If 270 lies in the progression of 42, its digit is that of 30 and the residue of 180 is fixed modulo 12.** More precisely
```math
a_{270}\equiv a_{30}\pmod5,\qquad
a_{180}\equiv a_{30}\pmod6,\qquad
a_{180}\equiv a_{28}\pmod4.
```
Moreover, 180 and 150 take the two distinct digits of 40 and 100 in some order. Two simultaneous pairs of congruences hold.
```math
\begin{aligned}
a_{126}&\equiv a_{378}\pmod9,& a_{126}&\not\equiv a_{378}\pmod7,\\[1pt]
a_{198}&\equiv a_{396}\pmod9,& a_{198}&\not\equiv a_{396}\pmod{11}.
\end{aligned}
```

**In either region of 270**, both 112 and 280 are on $H_0$, the classes at 378 and 396 lie in $R_1$, and 240 is odd. Also 180 has a private point, and if it is in $R_0$ it occupies $H_0$.

## Proof and dependencies

The [earlier alternatives](../joint023/README.md) already give existence of 180 and a private point of 270 in $H_0$. With 270 in $R_1$ they also give a private point of 270 in $H_1$, as well as the positions of 378 and 396, parity of 240 and half of 280 just claimed.

1. With 270 in $R_0$, use the [selected mass comparison at 112](../left112T/README.md) and its [extension to 378, 396 and 240](../moreLeftT/README.md). The [half restriction on 112](../low112T/README.md) then gives the [half restriction on 280](../low280T/README.md). [Substitution on disjoint supports](../left180T/README.md) gives the conclusions about 180 in this branch.
2. With 270 in $R_1$, the [half restriction on 112](../right112T/README.md) uses no position of 180. The [local substitution on a third](../high180T/README.md) excludes $R_0$ on $H_1$ for 180. The [opposite comparison](../low180T/README.md) excludes $R_1$ on $H_0$ and proves privacy. If both 180 and 270 were in $R_1$, [the two overlap tests and the empty event](../digit180T/README.md) would force both to use the digit of 30 on distinct thirds.
3. [Combining disjoint supports at 11](../union198T/README.md) and [at 7](../union126T/README.md) gives the two pairs of congruences independently of the digits in the preceding step. The proof splits the discount at 5 on the outer ternary strip before averaging mixed prices. These congruences and step 2 give [the digit of 270](../again100T/README.md). In particular the two earlier inconclusive comparisons for the digit of 100 have been superseded.
4. Still with 270 in $R_1$, [transporting the thirds of 126, 198 and 396](../right180T/README.md) rules out 180 in $R_1$. Independently of the digit found in step 3, [the joint tests using the eighth of 336](../even180T/README.md) exclude an even 180. Thus 180 lies in $R_0$ on $H_0$. The congruences modulo 6 and 4 determine its residue modulo 12 because the two residues have the same parity. The [two-thirds price at 70](../third70T/README.md) and the [covered lift of 150](../match180T/README.md) give the two remaining digits of 180 and 150.
5. For 270 in $R_1$ the [quarter test at 240](../high240T/README.md) shows that in $R_0$ on $H_1$ it would need quarter 3, the digit of 40 and the digit of 100 at 150. In $R_0$ on $H_0$ the [two overlap tests](../low240T/README.md) force the digit of 60. This allows [two disjoint omissions at 70](../omit240T/README.md), excluding that half. Thus in $R_0$ only quarter 3 is left for 240, with 180 and 240 both using the digit of 40. A position in $R_1$ is also open.

## Reproduction

The [driver](replay.py) checks the [paired transcripts](check.txt) and can regenerate each table and audit. Use [the same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The two numerical modes use integer or rational arithmetic and share parts of the implementation. The counts include repeated tests. They describe the checks on this series of deductions. The earlier series has a [separate replay](../joint023/README.md#reproduction).

### Why the last ternary split matters

The [diagnostic](diagnostic.py) takes the weights used in A and B in cases `312` and `314` of [the even 180 test](../even180T/README.md). Taking extrema over all ternary positions at once gives two negative margins in both [fast](fast.txt) and [signed](signed.txt) arithmetic. These show only that the indicated weights fall short. The final proof separates A, B and C, retaining the weights for A and B and using different weights for C. The driver reports these two diagnostic computations separately from the positive comparisons.

## Scope of the remaining work

Both regional alternatives for 270 remain open, as do this witness configuration, the geometry, the twelve-pair family and the covering problem. A proof by exclusions would have to handle all other targets as well and justify the external estimates or avoid them.
