# Separating prime digits in a shifted-prime cover

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](README.md)

**Theorem.** Every finite cover by distinct moduli $m=p-1$, with $p\ge5$ prime, has a modulus divisible by a prime at least 59.

This strengthens the first assertion of [the earlier note](PROOF.md). We use the core, normalization, distortion and digit comparison of its Sections 1–5. The two changes are a separate distortion for the first digit of a prime, and a forest estimate for the intersections of additional classes.

## 1. Splitting a prime-power coordinate

Suppose all moduli are 53-smooth. Work first with primes up to 7, as in the earlier note. At every subsequent prime $q$ first reveal the lowest base-$q$ digit. Pay for the classes of exact valuation 1 using multiplier $a_q$. Then reveal the remaining digits together and pay for valuations at least 2 using multiplier $b_q$. A class of valuation at least 2 requires a specific first digit as well. The distortion on the second block is bounded conditional on every first digit. Both steps preserve earlier marginals, and the same construction applies to a trivial block with no classes. The multipliers are the displayed integers divided by 100.

| $q$ | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $100a_q$ | 157 | 162 | 170 | 174 | 191 | 193 | 194 | 212 | 214 | 234 | 244 | 268 |
| $100b_q$ | 158 | 164 | 157 | 152 | 166 | 193 | 194 | 228 | 246 | 257 | 260 | 265 |

For earlier primes $p$, set $a_p=b_p=1$ through 7. Use independent variables $T_p$ with
$$
\Pr(T_p\ge 1)=a_p/p,\qquad
\Pr(T_p\ge j)=a_p b_p/p^j\quad (j\ge 2).
$$
Indeed, the nested-event comparison in the earlier note is applied to the two blocks separately, in reverse order. A requirement of $j\ge 2$ digits becomes the intersection of the first-digit event and an independent initial interval of length $b_p/p^{j-1}$. These intersections are nested.

Write $T=\prod_{p<q}p^{T_p}$ and let $X_q$ sum $1/q$ over even divisors $d$ of $T$ for which $dq+1$ is prime. Let $Y_q$ sum $q^{1-e}$ over the analogous pairs $(d,e)$ with $e\ge 2$ and $dq^e+1$ prime. The comparison gives the following stage cost outside the core, with $g_c(t)=(ct-c+1)_+$ and the earlier fractions $u_j$.
$$
\mathbb E\left[u_{\gcd(T,Q)}
\left(g_{a_q}(X_q)+\frac{a_q}{q}g_{b_q}(Y_q)\right)\right].
$$
In the second payment every class requires the first digit. The comparison puts all those indicators on one event of probability $a_q/q$, and the cost outside that event is zero. This explains the prefactor.

## 2. Finite arithmetic with infinite powers

Write $P_q=\prod_{p<q}(1_{p\ne2}+a_p(1+b_p/(p-1))/p)$, the expected number of even divisors. Use the same one-sided procedure as before. Start with **all** even divisors and all exponents. Delete a pair only if $d\le4\cdot10^{11}$, $q^e\le10^8$, $dq^e\le10^{16}$ and $dq^e+1$ is proved composite by a prime divisor through 127 or by failure of Fermat's base-two test. Thus undecided cases stay in the upper bound. Before the deletions the unweighted linear contribution is
$$
\mathbb E[a_q X_q+a_q b_q Y_q/q]=P_q\frac{a_q}{q}\left(1+\frac{b_q}{q-1}\right).
$$

[The evaluator](split/smooth.cpp) subtracts each deleted linear term using $\Pr(d\mid T)$ and the two credits
$$
\min(a_q X_q,a_q-1)+\frac{a_q}{q}\min(b_q Y_q,b_q-1)
$$
using $\Pr(T=d)$ on $d\le4\cdot10^{11}$. It also computes lower bounds $W_j$ for the remaining hinge payments grouped by $j=\gcd(T,Q)$ on the same finite range. Thus one may further subtract $\sum_j W_j(1-u_j)$.

All probabilities and subtracted contributions are rounded down in units of $10^{-18}$. The enumeration function accumulates point masses and divisibility probabilities separately. For $p^i$ the divisibility probability is the given tail, and the point probability is its product with $1-b_p/p$ for $i=1$ or $1-1/p$ for $i>1$. At $i=0$ the point probability is $1-a_p/p$. Each multiplication rounds down. Prefix addition along prime-power directions computes the two filtered sums exactly at scale $(q-1)q^{\lfloor\log_q 10^8\rfloor}$. No rounding of the inputs to a hinge is used.

For an arithmetic size check, $\tau(n)\le4n^{1/3}<30000$ on the retained range. To see the first inequality maximize $(e+1)/p^{e/3}$ separately for each prime. Only $2,3,5,7$ give a maximum above 1, attained at $3,2,1,1$ respectively, with product below 4. Thus each scaled prefix sum is at most $3\cdot10^{12}$. With the integer multipliers at most 268 and $q\le53$, the combined numerator before multiplication by the point mass is at most $(5300+268)\cdot268\cdot3\cdot10^{12}<4.5\cdot10^{18}$. The extra factor $10^{18}$ fits in signed 128-bit arithmetic. The sum of the initial linear expectations over all stages is below 4 by the displayed product formula, so the accumulated positive contributions fit in signed 64-bit arithmetic at the chosen scale.

## 3. A forest at each leaf

Use the prefix pruning of the earlier note, adding a bonus at full core placements only. Write $V$ for the uncovered subset modulo $Q=5040$ and consider the 22 additional moduli given in [the checker](split/check.py). For each such $m$, each phase projects onto a class $C_m$ modulo $\gcd(m,Q)$. Relative to the individual minimum overlap already charged, the extra charge for this choice is
$$
\frac{\max_{C'_m}|V\cap C'_m|-|V\cap C_m|}{\operatorname{lcm}(Q,m)}.
$$
For each edge $m,n$ with $\gcd(m,n)\mid Q$, charge also
$$
\frac{|V\cap C_m\cap C_n|}{\operatorname{lcm}(Q,m,n)}.
$$
The edge condition guarantees compatibility of the two phases whenever their projections intersect. These charges can be combined on any forest because a point outside the core hit by $k>0$ classes belongs to at most $k-1$ of the edge intersections. That is at most the excess beyond the individual charges. Each vertex charge is counted only once.

Use pairwise minima of the two vertex costs plus the edge cost as scores. Greedily add positive-score edges in decreasing order, skipping cycles. Minimize the resulting sum by tree recursion. For each phase at a vertex, add to its own charge the minimum child-subtree charge plus edge charge for each child independently. Sum the minima at the roots. All costs use the earlier exact common scale. This strategy does not require the forest to be optimal. The forest approach to union bounds is also used in [earlier computational work](https://github.com/the-omega-institute/trureturing/issues/9507).

## 4. Check

Run `python3 -B -m split.check` from the repository root with Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic and overflow trapping. The unweighted sum including the small-prime upper bound 1.066208 is strictly below 1.163520849. The discount, including both the forest and the compressed survivor term, is at least 0.163521. Thus the covered probability is strictly below 0.999999849. This contradicts the assumed cover.

See [the output](checks/split.txt). A [second verification](split/replay.py) reuses the C++ tables, searches at fixed period 5040 and eliminates leaves of the forest one at a time. At each leaf of the core search it can discard phases whose vertex cost already attains the remaining target. Run `python3 -B -m split.replay` to reproduce [this check](checks/split-replay.txt).

## 5. A common largest prime power

**Corollary.** In any such cover there is a prime $q\ge59$ and an integer $h\ge1$ such that at least $q$ distinct moduli have largest prime factor $q$ and exact valuation $h$ at $q$. One can choose $q$ of them whose congruences, each reduced modulo $m/q$, admit a common solution.

Use the private-point argument for minimal covers, as in [Gerry Myerson's answer](https://mathoverflow.net/questions/253250/covering-systems). Discard redundant classes one by one until the cover is irredundant. Let $L$ be the least common multiple of this subcover. Its largest prime factor $q$ is at least 59 by the theorem. Let $q^h$ be the exact power dividing $L$. Choose a class whose modulus has this power and a point $x$ covered by that class alone. Consider the $q$ points
$$
x+tL/q,\qquad 0\le t<q.
$$
Every modulus of lower valuation divides $L/q$, so its class misses all of these $q$ integers. The points are distinct modulo $q^h$, so each remaining class can cover at most one. Choose a covering class for each point. Its modulus $m$ has largest prime $q$ and $m/q\mid L/q$, proving the compatibility and the count. The largest prime of the original cover could be larger if it has redundant classes.

## Why capping the hinge directly fails

One tempting change would replace $g_c(z)$ by $\min(1,g_c(z))$ after alignment of digits. The one-digit comparison then need not hold. For $q=11$ take the eighteen distinct cofactors
$$
2,6,8,18,30,32,36,42,56,60,80,90,120,128,162,192,210,216.
$$
Each gives a prime $11d+1$. Assign the first nine moduli to one parity and the others to the other parity, with residues $0$ through $8$ modulo 11 on each side. All other earlier digits required by each modulus may be zero. On the fibre where those digits are zero, with both parities available, the sum of the two payments for multiplier 2 is $2g_2(9/11)=14/11$. Alignment onto one parity followed by capping gives at most 1. This is a local obstruction to the modified comparison. It says nothing about whether an actual cover exists.
