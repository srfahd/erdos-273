# Weighted rows chosen at a core prefix

**Fahd Afwallah** · [Reproduction and AI disclosure](../README.md)

**Claim.** Every finite cover in problem 273 has a modulus with a prime divisor at least 79. By the private-point argument in [§5 of the split note](../SMOOTH.md), some prime $q\ge79$ occurs as the largest prime divisor of at least $q$ moduli with the same exact $q$-valuation, whose classes after division of the moduli by $q$ have a common point.

## A family of sufficient inequalities

Assume a 73-smooth cover. Augment it by arbitrary classes for each missing admissible 7-smooth modulus through 10000. Use the same normal form, small-modulus estimate and measure as in [the six-row note](../transport/README.md), extending the multipliers by $100a_q=268$, $100b_q=240$ for $q=71,73$. Apply the six-row estimate to the first digit of **every** $q$ from 11 to 73. Write $R$ for the raw sum, $C$ for the sum of all first-digit credits, $J(U)$ for the scalar discount for later digits alone and $P(U)$ for the six-row payment. All four quantities have the meanings of the six-row note with the expanded ranges. We use $R<1+t$, where $t=173543/10^6$.

Fix a prefix of the core. Write $U$ for its union and $V$ for its complement modulo $Q=5040$. Let $M$ consist of every unplaced 7-smooth modulus through 10000, including unused core moduli. For any weights $0\le w_r\le1$ on rows modulo 6 set
$$
 |A|_w=\sum_{x\in A}w_{x\bmod 6},\qquad
 G_m(w)=\frac{\max_j|V\cap\{x\equiv j\pmod {\gcd(Q,m)}\}|_w}{\operatorname{lcm}(Q,m)}.
$$
This is the maximum weighted mass of one class outside the prefix, by CRT. Write $L$ for the sum of the reciprocal moduli of the prefix minus $|U|/Q$, plus $\sum_{m\in M}(1/m-G_m(1))$. Thus $L$ is the usual small-class overlap bound.

A sufficient test for the impossibility of all completions of this prefix is
$$
 t-L+\frac{|V|-|V|_w}{Q}
 -\sum_{m\in M}(G_m(1)-G_m(w))
 -J(U)-C +P_w(U)\le 0,
$$
where $P_w$ replaces $v_{g,r}$ in the six-row payment by $w_r v_{g,r}$. Indeed, measure the surviving mass outside $U$ with this row weight. Relative to the unweighted comparison the initial mass decreases by $(|V|-|V|_w)/Q$, while each remaining small-class bound decreases by $G_m(1)-G_m(w)$. Keep the full unweighted bound for the tail above 10000. In each retained first-digit state multiply its row inequality by $w_r$ before summing, as in [the row method](../reduction/rows/README.md). Compression within a row does not change its weight. The choice of address of any label must still be common to its states. This gives $P_w$. For first-digit states beyond the cutoff and for later digits use the unweighted bounds, since their contributions are nonnegative and each weight is at most one. The underlying distortion measure is unchanged and preserves the initial marginal on rows. The strict inequality for $R$ therefore gives positive weighted surviving mass whenever the displayed test holds. A cover would have zero surviving mass for every choice of weights.

## Enumeration and arithmetic

The preceding test concerns every completion of the current prefix. It is consequently permissible to try different weights at different nodes. For a specified next class through modulus $m$ one may additionally subtract the difference between $G_m(w)$ and its actual weighted gain outside this prefix. The search uses this test with $w_3=1-a/100$, $w_5=1-b/100$, other weights one, and
$$
 (a,b)\in\{(18,4),(25,10),(16,0),(15,15),(22,17),(28,18)\}
$$
and their reversals. These tests start after 11 classes, so 6 divides the current period. The representative phases for a child thus include an attaining phase of the weighted maximum. For each divisor of $Q$ divisible by 6, the weighted maximum is obtained by comparing six row maxima. Other divisors use the full projected counts. The unweighted scalar and six-row tests of the previous note also remain available.

At a remaining leaf use the forest argument of [§3 of the split note](../SMOOTH.md) with every cardinality replaced by weighted cardinality. The pointwise excess bound still holds because all weights are nonnegative. One may check the best of the tried weighted inequalities before the forest, or the unweighted inequality with its own unweighted forest. The forests use the first 7, 14 or 22 vertices of the previous forest list, or the first 44 or all 83 extra moduli in increasing order.

All stage arithmetic follows the six-row note, with one prime evaluated per process. For $q\le73$ the combined numerator before multiplication by the point mass is at most $(7300+268)268\cdot3\cdot10^{12}<6.1\cdot10^{18}$. The 64-unit point-mass rounding bound suffices since there are at most $20+\lfloor\log_2(4\cdot10^{11})\rfloor$ rounding steps. Scalar shell weights are accumulated before rounding. After rounding payment rates up, labels supported on a single common shell and having the same address type may be combined exactly because their objective functions are proportional. Search units are $1/H$ with $H=10^6\operatorname{lcm}(Q,M_0)$ for the original list $M_0$ of small moduli, and $1/(100H)$ for the weighted tests. Forest arithmetic uses Python integers.

From the repository root run

    python3 -B -m adaptive.check

The verified raw bound is $R<1.173542603883$ with $C\ge98879333827900007/10^{18}$ and 471 payment labels after grouping. There are 292366 nodes and 255088 row evaluations. Of 2377 remaining leaves, the forest tests certify 1715 with 7 vertices, 290 with 14, 342 with 22 and 30 with 83. Every branch therefore forces positive surviving mass. This excludes 73-smooth covers. It leaves unrestricted covers open.

The [run](../checks/adaptive.txt) includes a second implementation. The [payment check](replay_pay.cpp) enumerates retained row states in the reverse prime order with probability scale $10^{24}$, allowing two units of error per prime. The [second search](replay.cpp) computes maxima of free mass directly and must reproduce the same list of residual placements and deficits after sorting. The [alternative forest check](replay_forest.py) eliminates leaves up to the required deficit. The two searches share their stage tables. The last line before PASS reports the raw sum minus the chosen threshold. Its strict inequality to one certifies the weighted tests and does not give a common unweighted probability bound.
