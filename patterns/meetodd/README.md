# Private points for 28 and 40 in configuration 339

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the translated [339 setup](../residual339/README.md), including the external comparison results and charge bounds of [Pérez, Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) used in the [adaptive](../adaptive339/README.md) and [intersection](../meet339/README.md) tests. The argument applies to every one of the 58 remaining pairs for 36 and 72. No further assignments or bounds on the sizes of the moduli are prescribed.

In a putative cover let $C_m$ be the class with residue $a_m$ modulo $m$. Let $R_n$ comprise all even numbers congruent to $a_n$ modulo 3. A private point of $C_m$ belongs to no other class of the cover. For each of the following ordered pairs $(m,n)$, the set $C_m\cap R_n$ must contain a private point of $C_m$.

| $m$ | $n$ | Consequence |
|---:|---:|---|
| 28 | 42 | $a_{28}\not\equiv a_{42}\pmod 7$ |
| 40 | 30 | $a_{40}\not\equiv a_{30}\pmod 5$ |
| 40 | 60 | $a_{40}\not\equiv a_{60}\pmod {20}$ |

Thus $C_m$ and $C_n$ are disjoint in each row. Indeed all these classes occur and are even by the earlier arguments. If the two meet, choose a point of intersection. Every point of $C_m\cap R_n$ differs from it by a multiple of $3m$, which is a multiple of $n$. Therefore $C_n$ already covers the whole slice. The congruence restrictions follow by taking the greatest common divisor in each row.

The four classes at 10, 30, 40 and 60 must consequently be **pairwise disjoint**. Every other pair among them has nested moduli. An intersection would make the class of larger modulus redundant, contrary to its necessity in 339. As a check, their union has density $1/10+1/30+1/40+1/60=7/40$.

One can therefore strengthen the [digit normalization](../residual339/README.md#reduction-to-three-representatives) to take the residues of 10, 40 and 30 modulo 5 to be 0, 1 and 2, respectively. Their first base-5 digits differ by disjointness and the greatest common divisors. Use the same permutation of that digit throughout the even integers, taking the digit of 60 to 3 if it differs from all three. This preserves all lower congruence relations and leaves higher digits unchanged. For 60, digit 1 requires a different half from 40, and digit 2 requires a different region from 30. Likewise the first base-7 digits of 28 and 42 can be fixed to 0 and 1.

## Relation to the December update

All three disjointness conclusions and the first two private-point conditions also appear in Sergio Pérez's 26 December package `05-case-339/Erdos-273-339-six-results.zip` in the [base archive](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). These calculations were developed separately using the same previous comparison framework. For the third pair the local tests differ. Pérez's `bundle/private/README.md` finds a private point of 60 in each of its two lifts modulo 120. Here we find a private point **of 40** in the region of 60, even when one considers a union of several other classes that might make 40 redundant in that region. Pérez's [subsequent case exclusion](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/README.md) is not used in this verification. No priority claim is made.

## The regional test

Suppose a private point is missing from the stated slice. Suppress the class $C_m$ throughout the region $r=a_n\bmod 3$. This means precisely that when testing coverage there we may ignore $C_m$. Every point there is still covered. Other regions keep the full class. No new modulus is introduced.

In the notation of the [adaptive test](../adaptive339/README.md), retain the original list of labels. On region $r$ move $m$ to the end of the order, then give its marginal price the value zero. All earlier prices agree with pricing just the shorter list, since each ordered difference uses only the preceding labels and the current one. This works for every allowed assignment. When $m=28$ the checker requires a constant cap at 7 in tests on $r$. The label 40 never changes a cap. Thus every cap that varies is still controlled by a label present where required. No other change to the low prices, pure deductions, remainders or high inequalities is needed. In particular each branch allows the other charges to be redistributed subject to those inequalities.

For a variable-cap test the inherited checker still requires the three labels 28, 40 and 88 at the front of the stored order. After deleting $m$ in the one region, every label that actually controls a varying cap there remains at the front with its previous relative order. The [audit](audit.py) deletes $m$ from the pricing list itself in that region, computing the same prices without the final marginal.

The [reduction to representatives](../residual339/README.md#reduction-to-three-representatives) maps even regions to even regions and preserves private points as well as intersections. For each of the three representatives the checker fixes $n$ in each orbit of even regions of equal profile and pure prices. It verifies the tree with this region marked as used. Within the tree only unused regions of identical parity and profile may be interchanged. The pair $(11,35)$ has one initial orbit and the pairs $(11,0)$ and $(11,6)$ each have two. For the latter the same multipliers are checked on both domains. We allow both parities of 88 by insertion if necessary. Since adding a class cannot create a missing private point for another class, this step preserves the contradiction hypothesis.

The checker obtains the following counts. The last column is the minimum normalized margin, multiplied by $10^{15}$ and rounded down.

| Pair | Leaves | Region tests | Variable caps | Least margin |
|---|---:|---:|---:|---:|
| (11,35) | 16 | 731 | 123 | 1479530513 |
| (11,0) | 22 | 1119 | 131 | 457823088 |
| (11,6) | 22 | 1119 | 131 | 457823088 |

All margins are positive, excluding the absence of the indicated private points. These tests by themselves do not exclude the three representatives.

## Replay

Set NOTE25 and prepare the optional accelerators as for the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
python3 -Bu audit.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt). Omit the fast option to use Python integer prices. In the output, a key records $n$, the parity of 88 encoded as 0 or 3, the representative value of $a_{72}$ used to generate the multipliers and the region $r$. The [optional search](search.py) takes the same dependencies as the [even-pair solver](../even339/README.md#replay). To generate candidates separately run

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/private339.json.gz
~~~

If a split on 30 puts it in the same region as 60, the test omitting 40 for 30 alone suffices. The solver can reuse that tree without assuming anything about the residue at 60. All exported [multipliers](cert.json.gz) are checked with the actual branch restrictions.
