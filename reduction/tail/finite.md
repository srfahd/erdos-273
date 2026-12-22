# A finite cutoff for the unrestricted scalar sum

The following calculation works with the scalar valuation model of PROOF.md §3 for *all* admissible moduli. It does not impose a restriction on the number, sizes, or multiplicities of primes in a modulus. Through 7 the multipliers are 1. For primes 11 through 37, use either 20/13 throughout or the sequence 1.48, 1.49, 1.52, 1.47, 1.61, 1.59, 1.57, 1.60. Use 20/13 thereafter. For tail estimates we take the pointwise maximum of the two sequences, legitimate by stochastic monotonicity of the preceding valuations. Let $g(z)=(20z-7)_+/13$.

Run `python3 finite.py` with the Python standard library. The following bounds use no survivor discount.

| $Q$ | Upper bound on $\sum_{q>Q}\mathbb E g(Z_q)$ |
|---:|---:|
| 140000 | 0.001406 |
| 200000 | 0.000977 |
| 500000 | 0.000382 |
| 1000000 | 0.000195 |

## A first-moment distribution

As in the sieve modulo 105, let $B$ be the maximum, over units $r$ modulo 105, of the number of even divisors $b$ of the 7-smooth component of $T$ for which $\gcd(1+rb,105)=1$. Set
$$
M=B\prod_{11\le p<500}(1+T_p),\qquad U=\sum_{500\le p<q}T_p.
$$
Here and below products and sums indexed by $p,q$ range over primes. For $q>4300$, fixing the remaining part of a divisor and $e$ gives a unit phase modulo 105. Summing over the other factors and then $e$ gives $(q-1)Z_q\le M2^U$. The two random factors on the right are independent.

Instead of rounding all masses and later multiplying by potentially huge values, store upper bounds on $\mathbb E[M\,1_{i}]$ at upward-rounded bins $i$ for $\log_2 M$ in units of $1/64$. States with $M=0$ contribute zero. Bin $C=32\cdot64$ collects overflow and uses a representative of $+\infty$. An upper bin index is sufficient since the loss divided by the product increases in the product. The common integer scale is $D=10^{30}$.

Compute $B$ by four prefix sums over exponents of 2, 3, 5 and 7, with caps 28, 18, 12 and 10. For the omitted states use $K=T_2(1+T_3)(1+T_5)(1+T_7)$ in place of $B$. Their entire first moment goes into overflow by subtracting retained values of $K$ from $35/16$. For the third moment start with $\mathbb E K^3$ from the geometric laws and subtract the retained expectation of $K^3-B^3$.

At each prime $11\le p<500$, a valuation $t\le20$ shifts the index up by $\lceil64\log_2(t+1)\rceil$, with weight multiplier $(t+1)\Pr(T_p=t)$. For $t\ge21$ assign to overflow the weight factor $c_p(22+1/(p-1))/p^{21}\le23c_p/p^{21}$. The logarithmic roundings use integer bit lengths. The third moment grows by $1+c_p(7p^2-2p+1)/(p-1)^3$.

## Primes from 500 through $N=10^8$

In each block $[n,m)$ with $m-n\le n/128$, count the primes by a sieve. For estimating the block and updating to the next block, replace every valuation therein by an independent one with tails $20/(13n^i)$ for $i\ge1$. Include all of them before paying any cost in the block. The resulting sum stochastically dominates the original $U$ at each payment. Also use denominator $n-1$ in place of $q-1$.

Store the weights $\mathbb E[2^U1_{\min(U,36)=j}]$. For one prime the multiplier at $j=0$ is $1-20/(13n)$, then $2^j20(n-1)/(13n^{j+1})$ for $1\le j<36$. Sum the geometric tail starting at $j=36$ into that last bin. Raise the vector to the block count by repeated squaring and capped convolution. The third moment multiplier for $2^U$ is $1+140/(13(n-8))$. All weights and third moments round up.

For bins $i,j$ with finite representatives $x_i\ge2^{i/64}$ and $2^j$, the payment is bounded by the product of their first-moment weights times
$$
\frac{(20-7(n-1)/(2^jx_i))_+}{13(n-1)}.
$$
If either bin is overflow, replace the subtracted term by zero. The $x_i$ are computed by six upward square roots. For each $j<36$ sum over the positive suffix in $i$. Use the same rounded weights for both terms, rounding the reciprocal-weight sum down before subtraction. Every intermediate rounding thus preserves an upper bound.

## The infinite remainder

For even $A\ge N$, each prime in $[A,2A)$ divides $\binom{2A}A\le4^A$. There are at most $A/13$ of them since $4^{13}<N$. Each raises the third moment by at most $1+11/A$. Over the whole block the factor is at most $e^{11/13}<7/3$, verified by the upper estimate $(1-11/(13\cdot10^5))^{-10^5}$. Write $E$ for the computed third moment bound up to $N$. Since $g(z)\le2z^3$ by maximizing the ratio for positive $z$, and $q-1\ge A$ at these odd primes, the total for $q>N$ is at most
$$
\frac{2(7/3)E}{13N^2}\sum_{k\ge0}(7/12)^k < \frac{E}{N^2}.
$$
The code adds this quantity to the finite sums and compares by integer inequalities. The printed decimals are for information only. The estimates leave the finite range below the chosen cutoff unresolved.

## Optional refinement through 13

To use the second multiplier schedule only (profile 1), run `python3 -B wheel13.py` from this directory. The script compiles the helper `wheel13.cpp` in a temporary directory. This variant replaces 105 by $15015=3\cdot5\cdot7\cdot11\cdot13$, and the 7-smooth component by the 13-smooth component. In the definition of $M$ start the product at 17. For every even 13-smooth $m\le10^{13}$ the helper takes the maximum of the number of admissible divisors over all 5760 unit phases. For each phase it uses prefix sums along each prime-power direction, adding the previous value at $m/p$ whenever $2p\mid m$. All needed predecessors belong to the same list. The $m$ here are valuation profiles and need not themselves be admissible shifted-prime moduli.

For larger components take the crude number $L=T_2\prod_{3\le p\le13}(1+T_p)$ of even divisors, putting the first moment of omitted states in overflow. The full first and third moments of $L$ are obtained by independence from
$$
\mathbb E L=\prod_{p\le13}(1_{p\ne2}+c_p/(p-1)),\qquad
\mathbb E L^3=13\prod_{3\le p\le13}\left(1+c_p\frac{7p^2-2p+1}{(p-1)^3}\right).
$$
Subtract the exact first moment on retained components, and the third-moment improvement there. The distribution weight of each state is the product over $p$ of $(p-c_p)/p$ at exponent zero and $c_p(p-1)/p^{t+1}$ at $t>0$. Use block lengths $\max(1,\lfloor n/512\rfloor)$, shortened at each requested cutoff. All other arguments are unchanged.

| $Q$ | Upper bound on $\sum_{q>Q}\mathbb E g(Z_q)$ for profile 1 |
|---:|---:|
| 100000 | 0.001449 |
| 140000 | 0.001029 |
| 200000 | 0.000714 |
| 500000 | 0.000281 |
| 1000000 | 0.000146 |

The same relaxation from $q>4300$ gives approximately 0.0261992. In particular these tail estimates cannot simply be used at 4300 in a calculation requiring 0.0015. The arithmetic of the intermediate finite range still matters.
