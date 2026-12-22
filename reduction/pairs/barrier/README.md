# Two obstructions to extending the divisor estimate

These are lower bounds on two **upper-bound formulas**. Neither bounds the actual covered probability from below. The reference budget for the [specified placement](../README.md) is $R$ minus the cost through 97 used there, less than $0.014299$ for the remaining primes. These comparisons test specific proposals for spending that budget.

## 1. Keeping the phase maximum for triples

In [equation (1)](../high.md) allow up to three distinct primes in $v$, and replace $D_j$ by $\sum_{i=0}^3\binom ji$. This is a valid padding length by the same argument with subsets of at most three tags. Suppose that for the products of three earlier distinct primes the generic phase bound is used for every exponent. The largest mask, 7, is now possible. The contribution for those products alone in this formula is **greater than 0.01531** for $173<q\le997$.

Indeed, keep only squarefree $v$ with three prime factors in $(7,q)$. For these $k=3$. Take $r\le10$ and even smooth $x\le10^6$ in (1). For each mask choose the single permitted phase
$$
u=\gcd(v,11\cdot13\cdot17)
$$
in place of the maximum. This gives a lower bound on that maximum for all exponents, whose weights sum to 1. Evaluate $B^*_u(x)$ and weight by $8/(35x)$. All quantities in this calculation are nonnegative. [triples.py](triples.py) rounds down at $10^{-14}$ and adds products in descending order of the number of primes when adjoining a new prime. It obtains $1531082431540/10^{14}$. [triples_check.py](triples_check.py) enumerates the triples and divisors directly at scale $10^{22}$, giving $153108243870339542269/10^{22}$. This obstruction depends on taking a maximum over phases for the products under consideration.

## 2. Unrestricted products with exact primes

Next allow all $v$ supported on $(7,q)$ and take $D_j=2^j$. This works since there are at most $2^{\Omega(Y)}$ divisors of $Y$. Even with **exact primality** in (1), the right hand side is too large to use it for the full cost above 97. Here the stochastic replacement $R\mid v\mid Y$ by $k+R'$ and the averaging over individual divisors are still part of the formula.

Keep only $101\le q\le1601$, exponent $e=1$, $x=2s$ with $s\le10^{12}$ 7-smooth, $r,k\le14$, and $v\le N=750000000$. Replace $B_{vq}(2s)$ by the smaller count
$$
b_v(s)=\#\{h\mid s: hv\le N,\ 2hvq+1\text{ prime}\}.
$$
Partition the retained $v$ by $k=\Omega(v)$, $\lfloor\log_{32} v\rfloor$, $v\bmod 3$ and the primality of $2vq+1$. For a group $G$ put $M_G=\sum_{v\in G}a_v$ and $J_G(s)=\sum_{v\in G}a_v b_v(s)$. Taking the positive part **after** summing over the group gives a lower bound. Since $\theta_1=(q-1)/q$, that bound summed over groups and smooth arguments at $q$ is
$$
\sum_{s,G}\frac{4}{35s\cdot13q}
\sum_{r=0}^{14}\Pr(R=r)
\left(20J_G(s)-\frac{7(q-1)M_G}{2^{r+k}}\right)_+.
$$
The factor $4/(35s)$ is the mass of $2s$.

[lower.cpp](lower.cpp) sieves the progression $2iq+1$ for $1\le i\le N$ as in [the dual calculation](../../dual/README.md). Every possible prime divisor through $\sqrt{2Nq+1}$ other than 2 and $q$ yields one progression to remove, skipping the value equal to that prime. The code checks that the sieve limit suffices. Recursion over increasing primes and their powers lists each $v$ once. On adjoining $p^i$ multiply the weight by $c_p/p^i$. Use a lower estimate for $J$ and an upper estimate for $M$. Add weights at smooth $h$ with $hv\le N$ passing the sieve and use four prefix sums to obtain $J_G(s)$.

For the probabilities at $r$ the factor for prime $p$ with $c_p=a/b$ is
$$
\frac{bp-a+(a-b)z}{b(p-z)}.
$$
After multiplication by $p-z$, coefficient comparison gives a recursion with nonnegative terms because $a\ge b$. Keep lower coefficients. The scale is $10^{15}$ for divisor weights and these coefficients. Round the amount to subtract upwards before taking the positive part. Round the remaining nonnegative products down, with the final bound in units of $10^{-17}$. The [227 stage bounds](../../../checks/barrier-primes.txt) sum to
$$
1459966727909904/10^{17}=0.01459966727909904.
$$
Thus more accurate primality tests alone cannot make this particular relaxation fit. The estimate does not obstruct retaining several correlated divisors together or keeping the exact conditional law.

## Reproduction

Run in this directory. The last two program arguments give the upper and lower prime cutoffs, so the stages can also be evaluated in disjoint intervals.

    python3 -B triples.py
    python3 -B triples_check.py
    python3 -B toy.py lower.cpp
    c++ -std=c++17 -O3 -ftrapv lower.cpp -o /tmp/ep273-barrier
    /tmp/ep273-barrier 750000000 1601 101 | cut -d' ' -f1-2 > /tmp/ep273-cost
    diff ../../../checks/barrier-primes.txt /tmp/ep273-cost
    python3 -c 'print(sum(int(x.split()[1]) for x in open("/tmp/ep273-cost")))'

## A local diagnostic for the conditional law

In the unrestricted version of [the divisor average](../high.md) take $q=101,e=1$ and fix $v$ and $x$. Write $j=B_{101v}(x)$. Instead of padding the list of divisors, take its actual size $D=\tau(Y)$ under the condition $v\mid Y$. The part of the bound that depends on this choice of length is $\mathbb E(j-35/D)_+$. For $j\ge1$ it equals
$$
 j-35\mathbb E(1/D)+\sum_{d\le35}\Pr(D=d)(35/d-j)_+ .
$$
For $j=0$ the expression with the positive part is zero. At each prime with valuation $i>0$ in $v$, the local factor of $D$ is $1+i+G$ with $\Pr(G\ge t)=p^{-t}$. The other valuations have the original laws. Multiply the reciprocal moments and convolve the factors for products up to 35. Truncating the local residual exponents before 38 leaves every probability through 35 exact. For the upper bound on the reciprocal moment add the full omitted mass at each prime before multiplying. The earlier comparison uses $2^{\Omega(v)+R'}$ with an unconditional copy of the total exponent $R'$.

[conditional.py](conditional.py) evaluates both expressions with fractions. For example, at $v=143,x=60$ the interval for the conditional version is $[0.201534028512,0.201534028513]$ and the earlier version gives $[0.319499164697,0.319499164698]$. These [18 local comparisons](../../../checks/conditional.txt) do not estimate the sum over all arguments or all primes. They do not prove an improvement of the full bound through infinity.

    python3 -B conditional.py
