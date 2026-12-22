# A bounded random variable for the middle range of #273

**Status.** The inequality for the expectation below is deterministic. Its numerical test uses random samples. A rejection in that test is statistical evidence about **one placement**. Two requirements for a proof remain, a deterministic bound for the expectation and treatment of the other placements.

Fix the [28 classes, row weights and multipliers](../rows/README.md) from the six-row calculation. For each of the 17959 primes $101\le q\le 200000$, take the same independent valuation variables $T_p$, $p<q$. The row weights after compression, including the factor $1/6$, are $v_{T,j}$. Write
$$
\alpha=\max_{b\bmod2}\sum_{j\equiv b\bmod 2}v_{T,j},\qquad \beta=\max_j v_{T,j}.
$$
Thus $0\le\beta\le\alpha\le1/2$. Let $Z$ sum $q^{-e}$ over all active eligible moduli $fq^e$ at state $T$ before selecting addresses, and $Z_A$ over those with $3\nmid f$. Include **all** powers and states. Put $g(z)=(20z-7)_+/13$.

Use the local rule paying type B first. Because the total payment that can go to B equals at most $(20/13)(Z-Z_A)$, paying as much to B as possible leaves exactly $g(Z_A)$ for A. Using common payments on all rows, then allowing a separate choice of address at each state, bounds the middle range from above by
$$
C=\sum_q\mathbb E[\beta g(Z)+(\alpha-\beta)g(Z_A)] .
$$
This bounds the [finite program](../README.md) as well by monotonicity of both terms.

**Proposition.** The algorithm below defines an integer score divided by $10^{12}$, denoted $Y_h$, on uniform 256-bit strings. For either sample cap $h=384,1536$,
$$
0\le Y_h\le1,\qquad C\le e_0+M\mathbb E Y_h ,
$$
where $e_0<0.000000065$ and $M<0.814$. The [program](test_rows.py) computes $e_0$ and $M$ with denominator $S=10^{36}$.

## 1. Factoring the count

Write $T=xy$ where $x$ is 7-smooth and $y$ has only primes greater than 7. Let $t_p$ be the exponent of $p$ in $x$ and $r=\Omega(y)$ count prime factors with multiplicity. For the two terms in $C$ use weights $w=\beta,\alpha-\beta$ respectively. Each weight depends only on $\gcd(x,176400)$ via [prices.txt](prices.txt). Before testing primality the full cofactor list consists of $2d$ with $d\mid3xy$. For A restrict to $3\nmid d$. The numbers of candidates are $D=n\,\tau(y)$, where
$$
n=(t_2+1)(t_5+1)(t_7+1)
\begin{cases}
t_3+2 &\text{full},\\
1 &\text{A}.
\end{cases}
$$
In particular $D\le K=n2^r$. Each cofactor contributes at most $1/(q-1)$, giving the envelope $g(K/(q-1))$.

Retain $t_p$ up to $(34,22,15,12)$ in order, and $r\le35$. Let $N$ be the full value of $n$, $A_0=\mathbb E N=2(5/2)(5/4)(7/6)$, and $A_1$ its expectation restricted to discarded $x$, obtained by subtraction using exact point masses $\prod_{p\le7}(p-1)/p^{1+t_p}$. Since $\alpha\le1/2$, the contribution from all omissions is at most
$$
\sum_q\frac{10}{13(q-1)}
\left(A_1\mathbb E 2^r + A_0 2^{-36}\mathbb E 4^r\right).
$$
Use $2^r\le 2^{-36}4^r$ for discarded $r$. Each prime $11\le p<q$ multiplies the $b^r$ moment by $1+(b-1)c_p/(p-b)$ for $b=2,4$. Rounding products, both summands and the final term at each prime upwards at scale $S$ gives $e_0$.

## 2. Sampling a dominating distribution

Write the primes from 11 onwards as $p_0,p_1,\ldots$ and $q=p_i$. Let $B_i$ be the probability that all $i$ earlier exponents from 11 onwards vanish. For $p=p_j$ with $c_p=u/d$, the ratio of the point mass at $t>0$ to that at 0 is
$$
a_p(t)=\frac{u(p-1)}{dp-u}p^{-t}.
$$
Compute $B_i$ by multiplying the probabilities $1-c_p/p$, rounding upwards at scale $S$. Use the rounded values below. Define $H_0(0)=1$, $H_0(r)=0$ for $r>0$. Keep $H_{j+1}(0)=1$ and put
$$
H_{j+1}(r)=H_j(r)+\Delta_j(r),\qquad
\Delta_j(r)\ge\sum_{t=1}^r a_{p_j}(t)H_j(r-t).
$$
For each $j$ compute the sum without the constant factor in $a_p(t)$ recursively, starting at zero and updating $s_r=(s_{r-1}+H_j(r-1))/p_j$. Round each update up, then multiply by the constant and round up again to get $\Delta_j(r)$. Thus $B_i H_i(r)$ dominates the mass at $r$.

For each retained $x$ and term, round $\Pr(x)w$ up at scale $S$ and call the result $l$. For each $(q,r)$ sum $l g(n2^r/(q-1))$ over this list, multiply by $B_i H_i(r)$, then round up at scale $S$. The sum $M$ of these block masses is computed using prefix sums of $l$ and $nl$ ordered by decreasing $n$. Select a block proportionally to its mass, then a small component and term proportionally to $l g(n2^r/(q-1))$.

For $r>0$ select the largest occupied index $j<i$ with probability $\Delta_j(r)/H_i(r)$ by binary search. Choose its exponent $t$ proportionally to $p_j^{-t}H_j(r-t)$, then continue with $(j,r-t)$. The exponent distribution uses the exact ratios of the rounded table entries. For this transition the joint selection probability times $H_i(r)$ is at least $a_{p_j}(t)H_j(r-t)$. By induction, multiplying the probability of the entire path by $M$ dominates
$$
\Pr(x)\Pr(y)\,w\,g(K/(q-1)).
$$
The ideal selection process in this section uses a continuous uniform number. The finite-bit implementation is justified below.

## 3. Computing the score

Enumerate the $D$ candidate divisors in mixed radix order of their exponents. Take $k=\min(h,D)$ successive positions with a stride coprime to $D$, starting from a uniform position. When $k=D$ simply use all positions. Each position is included with probability $k/D$. For a cofactor $f$ test $fq+1$ and $fq^2+1$ for compositeness. Discard only those with a divisor among the odd primes up to 47 or failing Fermat's base-two test. All tested numbers exceed 47. Let $a,b$ count the retained candidates at these two powers. Keep every larger power without testing. Use
$$
V=\frac{D}{k}\left(\frac{a}{q}+\frac{b}{q^2}+\frac{k}{q^2(q-1)}\right).
$$
Its conditional expectation is at least the true sum for the selected term. By convexity and monotonicity the expected $g(V)$ dominates the required hinge. Since $V\le K/(q-1)$, the ratio $g(V)/g(K/(q-1))$ belongs to $[0,1]$. The denominator is positive on the sampled support. Round the ratio **up** at scale $10^{12}$. The [scorer](score.cpp) uses GMP for the powers, products and final division. The count cap satisfies $K\le35\cdot24\cdot16\cdot13\cdot 2^{35}<2^{53}$ and the stride multiplication uses 128 bits.

Use one uniform 256-bit string to select a half-open dyadic interval of length $2^{-256}$ in $[0,1)$. Carry that whole interval through each cumulative distribution by exact affine rescaling. If it crosses any branch boundary, including the choice of starting position, return 1. Otherwise its score is the same at every point of the interval. Integrating over the intervals therefore dominates the ideal continuous calculation. This proves the proposition.

## 4. A one-sided statistical test

Let $L=0.011835$ and let $a$ be $(L-e_0)/M$ rounded down at scale $10^{12}$. Under the null hypothesis $C\ge L$, each score has expectation at least $a$. With independent uniform bits, $1+a-Y_h$ is nonnegative with conditional expectation at most 1, even if $h$ is chosen from earlier results. Start at 1 and multiply by these factors, rounding the running product down at scale $10^{90}$. The result is a nonnegative supermartingale under the null. The probability of ever reaching $2^{128}$ is then at most $2^{-128}$. Indeed, stopping at the first crossing or a fixed horizon preserves the upper bound 1 on the expectation, and the stopped value on the crossing event is at least $2^{128}$. Let the horizon increase.

The [first protocol](https://github.com/srfahd/erdos-273/tree/33bcde8a281dbbb2582f2252c61c11b457bad565/reduction/test) used 131072 trials with $h=384$. Its [result](../../checks/test-first.txt) was inconclusive at this level. The [extension](https://github.com/srfahd/erdos-273/tree/202c64634e106e281aa5a69bf9c95d9570774e9e/reduction/test) continued the same product with 131072 further trials with $h=1536$. The [combined result](../../checks/test-combined.txt) crossed the threshold, with sample estimate $e_0+M\bar Y=0.01083264\ldots$. The estimate is for a dominating expectation averaged over the two caps, so it may overestimate the true cost. Its sampling error has no fixed sign.

The probability bound is the type-I error guarantee **under the stated sampling model**. It does not assign a probability to the truth of an inequality. The implementation uses operating-system random bytes. The two retained tapes allow exact replay. They cannot establish independence or ideal randomness. The observed rejection supplies no deterministic upper bound for $C$.

### Inverting the same test

For the given scores, each factor and hence the rounded product is nondecreasing in the integer threshold. Find the smallest integer $k$ at which the final product crosses $2^{128}$ using threshold $k/10^{12}$. Return $e_0+Mk/10^{12}$ as an upper confidence endpoint. If the product does not cross within the searched range, report no endpoint. Indeed, if an endpoint is reported and $C$ is at least that endpoint, the product at the fixed threshold $\lfloor 10^{12}(C-e_0)/M\rfloor/10^{12}$ must have crossed. The same supermartingale argument bounds the probability of this event by $2^{-128}$. If $C<e_0$ it cannot occur. This inversion requires no extra independent samples.

[The calculation](../../checks/test-inverted.txt) gives $k=14179883205$, hence **0.011540433** after upward rounding of the endpoint. The same sampling assumptions apply. This confidence endpoint must not be used as an arithmetic bound in a proof.

## Reproduction

Run from the root with Python 3.10+, C++17 and GMP including the C++ headers. Regenerate and verify the row table with [the row instructions](../rows/README.md) to check the input separately.

```sh
cmp reduction/rows/prices reduction/test/prices.txt
cd reduction/test
python3 -B test_rows.py replay draws.bin
python3 -B test_rows.py replay draws.bin second.bin
python3 -B invert.py replay draws.bin second.bin
```

The `new` mode creates the last tape at a fresh path. A replay is the same experiment and adds no statistical information.
