# A scalar tail bound retaining the distribution of phases

Use profile 1 of [the scalar comparison](finite.md), with multipliers $1$ through 7, then $1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60$ through 37, then $20/13$. For $q>500$ we bound the unrestricted scalar sum, without using survival information. The finite interval relevant to the remaining problem is still open.

| Cutoff $P$ | Upper bound on $\sum_{q>P}\mathbb E[g(Z_q)]$ |
|---:|---:|
| 4300 | 0.018019 |
| 10000 | 0.008896 |
| 50000 | 0.001996 |
| 67000 | 0.001493 |
| 100000 | 0.000993 |
| 140000 | 0.000700 |
| 200000 | 0.000481 |
| 500000 | 0.000179 |
| 1000000 | 0.000084 |

For the previous 200000 cutoff the scalar budget falls from 0.000714 to 0.000481. The same 0.000714 budget can now be used at 140000. The target 0.0015 for the tail starting at 4300 remains out of reach of this estimate.

## A shared phase

Write $W=15015=3\cdot5\cdot7\cdot11\cdot13$. Factor the valuation product as
$$
T = S\,17^\ell M H,
$$
where $S$ is 13-smooth, $M$ uses primes from 19 to 499, and $H$ uses primes from 500 up to but excluding $q$. Put $U=\sum_{500\le p<q}T_p$ and $D=(\ell+1)\tau(M)2^U$. In this note $\tau$ counts divisors. Only even $S$ can contribute. Given the valuations, independently select $i$ uniformly in $\{0,\ldots,\ell\}$, $v$ and $w$ uniformly among the divisors of $M$ and $H$ respectively, and $e\ge1$ with mass $(q-1)q^{-e}$. Write $a=17^ivwq^e$.

For a unit $r\bmod W$ define $B_r(s)$ to be the number of even divisors $b\mid s$ with $\gcd(1+rb,W)=1$. For a unit $u\bmod17$ let $B_{r,u}(s)$ impose also $1+ub\not\equiv0\bmod17$. Set $r=a\bmod W$. Use $B=B_r$ when $i>0$ and $B=B_{r,a\bmod17}$ when $i=0$. Every admissible $b a$ passes these tests because $1+b a>17$. Counting the exponents and divisors and using $\tau(H)\le2^U$ gives
$$
Z_q(T) \le \frac{D}{q-1}\mathbb E[B(S)\mid T].
$$
By convexity of $g(z)=(20z-7)_+/13$ the payment is bounded by the conditional mean of $g(DB(S)/(q-1))$. All the choices of phase above are independent of $S$. This permits integration over $S$ **before** maximizing over phases. There is no random sampling in the verifier.

## Convex functions of the threshold

Retain $s\le10^{14}$. In the version using only $W$, let
$$
F_r(t)=\sum_{s\le10^{14}}\Pr(S=s)(B_r(s)-t)_+,\qquad t\ge0.
$$
In the version also using 17, replace $B_r$ by $B_{r,u}$ and maximize the resulting sum over the 16 units $u$. In both cases each $F_r$ is decreasing and convex. The C++ code rounds the point masses upwards in units of $10^{-18}$, calculates the counts by prefix sums on the six prime exponents, checks that they are bounded by 6000, and evaluates the functions at integer $t$ by suffix sums. Thus $F_r$ will denote these upper functions with rounded masses.

For $0\le k\le32$ let $\nu_k(x)$ be the expectation of the number of divisors of $M$ congruent to $x\bmod W$, multiplied inside the expectation by the indicator that $M$ is squarefree with exactly $k$ prime factors. The program starts at $k=0,x=1$ with weight 1. A prime $p$ updates each weight to
$$
(1-c_p/p)\nu_k(x)
+\frac{c_p(p-1)}{p^2}\left(\nu_{k-1}(x)+\nu_{k-1}(x/p)\right),
$$
with missing indices zero and division modulo $W$. This accounts separately for exponent zero and exponent one, and in the latter case for inclusion or omission of $p$ in a divisor. Each update rounds up in units of $10^{-18}$.

For fixed $\ell,i,H,w,e$ and such a $k$, the phases $r$ are a unit multiple of $x$ modulo $W$. The multiple is independent of $M$. The cost on this part of the law, including its probability, is bounded by
$$
\frac{20D}{13(q-1)2^k}\,Q_k\left(\frac{7(q-1)}{20D}\right),
\qquad Q_k(t)=\max_\pi\sum_x \nu_k(x)F_{\pi(x)}(t),
$$
where $D=(\ell+1)2^{k+U}$. The denominator $2^k$ is the number of choices of $v$. Maximizing over permutations $\pi$ is valid since multiplication by a unit is a permutation. Sorting both arrays in the same order gives the maximum by the rearrangement inequality. For the other $M$ use $Q_{-1}(t)=\max_r F_r(t)$, with prefactor $20D/(13(q-1))$ for each such $M$ and with the original $D$.

Each $Q$ is convex as a maximum of convex functions. The piecewise linear interpolation through its integer values therefore bounds it above. It vanishes from $t=6000$ onwards and the interpolation equals
$$
\sum_{j=1}^{6000}w_j(j-t)_+,\qquad
w_j=Q(j-1)-2Q(j)+Q(j+1)\ge0.
$$
The C++ code uses integer arithmetic at scale $10^{36}$ for the $Q$ values and checks all second differences.

## First moments and the infinite remainder

Use the first-moment bins of [the previous calculation](finite.md). For $Q_k$, $k\ge0$, place $j w_j$ at $j2^k$. For $Q_{-1}$ place $j w_j$ at $j$ and multiply by the first-moment distribution of $\tau(M)$ restricted to the remaining $M$. To get that distribution, compute the upper bins for all $M$ as before and subtract lower bounds for $2^k\Pr(M\text{ squarefree with } k\text{ factors})$ at $2^k$. The binary exponent contributes exactly one unit of $\log_2$, hence these subtractions are in the same bins. If $\ell$ is fixed, multiply the bin locations by $\ell+1$, using once the first-moment table that sieves by 17 and $\ell$ times the table that omits 17, all scaled by $\Pr(T_{17}=\ell)$. This accounts for the uniform choice of $i$. Exponents $\ell>20$ go to overflow using the weaker table.

On $S>10^{14}$ bound $B(S)$ by $L(S)$, the number of even divisors, and put the corresponding first moment into overflow. For the third moment ignoring the extra sieve by 17, Jensen gives
$$
\mathbb E[Z_q^3]\le
\frac{\mathbb E D^3}{(q-1)^3}\left(
\mathbb E[L(S)^3\,1_{S>10^{14}}]
+\max_r\sum_{s\le10^{14}}\Pr(S=s)B_r(s)^3\right).
$$
The point masses in the maximum are rounded upward. For the discarded first and third moments take the full products for $L(S)$ in [the earlier note](finite.md) and subtract lower bounds for the retained terms by recursion with downward rounding.

All remaining arithmetic, including upward shifts in bins of width $1/64$ for $\log_2$, uses the previous verifier at scale $10^{30}$. The blocks starting at $n\ge500$ use length $\max(1,\lfloor n/512\rfloor)$ shortened at reported cutoffs, up to $N=300000000$. The function paid by each first-moment bin is increasing in its location. Thus all shifts, capped sums and use of the full block of primes for each $q$ give upper estimates. Use the same elementary third-moment estimate beyond $N$.

Run `python3 -B phase.py` from this directory with a C++17 compiler supporting signed 128-bit integers and overflow trapping. The program reuses `finite.py` and builds its helper in a temporary directory.
