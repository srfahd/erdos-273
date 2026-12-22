# Six prime factors in shifted-prime covers

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](../README.md)

**Theorem.** In any finite cover of the integers by congruences with distinct moduli $m=p-1$, where $p\ge5$ is prime, at least twenty moduli have both $\omega(m)\ge6$ and $P^+(m)\ge31$. Here $\omega$ counts distinct prime factors and $P^+$ is the largest prime factor.

## Set-up

Call those moduli exceptional and suppose there are at most nineteen. Use the measure and comparisons from the [combined proof](../sparse/coupled.md), including the scalar and six-row alternatives through 29. Omit just the exceptional moduli when constructing the measure. As there, use uniform coordinates through 7, split the primes from 11 through 53 into the first digit and the rest, and use the [same multipliers](../sparse/README.md) $a_p,b_p$. In particular $b_p=a_p$ through 53 and $b_p=1$ thereafter, with $a_p=3$ beyond 709.

For $q\ge31$ only moduli with at most five distinct prime factors are included in the comparison. Use the tags of [the pair calculation](../TRIPLES.md). The independent exponents $T_p$ have tails $a_p/p$ at 1 and $a_pb_p/p^i$ at $i\ge2$. The 7-smooth part $n=2^a3^b5^c7^d$ has probability $8/(35n)$, and each $p^i$ for $11\le p<q$, $1\le i\le T_p$ is a tag. We can assume $a>0$.

For a set $I$ of tags put $v=\prod_{i\in I}i$. Let $w_I$ sum the weights of all $hvq^e$ with $h\mid n$ even and $1+hvq^e$ prime, subject to the following restrictions.

* All tags in $I$ must come from distinct primes.
* For $|I|=0$ allow all $h$. For $|I|=1$ exclude $105\mid h$. For $|I|=2$ allow at most one of $3,5,7$ to divide $h$. For $|I|=3$ require $h$ to be a power of 2. Larger sets are excluded.

This is precisely the five-factor restriction because 2 and $q$ have already been counted. In the finite table for $293<q\le709$ we enlarge the single-tag list by allowing all $h$.

For an unsplit stage take weights $q^{-e}$, $e\ge1$, and charge $g_{a_q}(\sum_I w_I)$, with $g_t(x)=(1-t+tx)_+$. For a split stage use just $e=1$ with weight $1/q$, then $e\ge2$ with weights $q^{1-e}$ in a separate payment with multiplier $b_q$ and prefactor $a_q/q$. All charges retain the scalar survivor factor of the shell $\gcd(n,5040)$. Write $U$ for the sum of the weights over allowed exponents before any tests, either $1/q$ on a first digit or $1/(q-1)$ otherwise.

## A third tag conditioned on a pair

Retain $n\le10^9$ and tags at most $10^6$, with retained count $s\le24$. For $s=0,1$ evaluate directly. For $s\ge2$ sample a uniform unordered pair $i,j$ of retained active tags and form
$$
B=w_\varnothing+\frac{s}{2}(w_i+w_j)+\binom{s}{2}w_{ij}.
$$
If $s\ge3$ sample a third tag $l$ uniformly from the remaining $s-2$. Then $B+\binom{s}{3}w_{ijl}$ has conditional mean equal to the full retained sum, by the uniformity of each subset size in the sampling. At $s=2$ use $B$ alone. Applying Jensen to the hinge gives an upper bound.

For different underlying primes, fixing $e$ and the three tags leaves at most $L=\lceil a/2\rceil$ possible powers of 2, by reduction modulo 3. Thus $w_{ijl}\le LU$. Convexity bounds the last hinge by
$$
(1-z)g_t(B)+z g_t\left(B+\binom{s}{3}LU\right),\qquad z=\frac{w_{ijl}}{LU}.
$$
For fixed $i,j$, let $f_s$ be the joint probability of count $s$ and presence of both tags, before dividing by $\binom{s}{2}$. The high endpoint needs only an upper bound $Z_s$ on the joint mass times the conditional mean of $z$. A repeated underlying prime in the pair gives $Z_s=0$.

For another prime $r$ write $D_r=\min(T_r,\lfloor\log_r 10^6\rfloor)$, $p_{rk}=\Pr(D_r=k)$ and $W_{rk}=\sum_{u=1}^k w_{ij,r^u}$. For $s\ge3$ use
$$
Z_s=\min\left(f_s,\frac1{(s-2)LU}
  \sum_{r\ne P^+(i),P^+(j)}\sum_{k=1}^{s-2}
       f_{s-k}\frac{p_{rk}}{p_{r0}}W_{rk}\right),
$$
where $r$ runs over earlier primes above 7. Indeed $f_{s-k}$ dominates its part with $D_r=0$. Replacing that event by $D_r=k$ multiplies this part by $p_{rk}/p_{r0}$ by independence, and the sum over possible third tags of $r$ contributes $W_{rk}$. The other primes underlying $i,j$ cannot produce a nonzero third-tag term. Set $Z_2=0$.

The endpoint masses are $f_s-Z_s$ and $Z_s$, each divided by $\binom{s}{2}$. Rounding up both $f_s$ and $Z_s$ before the subtraction is valid because the resulting payment is linear in these two variables with nonnegative coefficients $g_t(B)$ and the difference of the two hinges. The common pair divisor is positive. We then round each nonnegative endpoint mass up separately.

## Integer certificate

[stages.cpp](stages.cpp) uses the sieve, small-prime divisibility tests, exponents $q^e\le10^6$, and integer scales of [the pair calculation](../sparse/README.md). Fermat testing through $5\cdot10^{10}$ is enabled only for $q\le449$. Undecided candidates stay. For a third tag $r^u$, test powers $2^j$ with $j\le14$ only when $q\le449$, $r^u\le10^4$ and $ij' r^u\le5\cdot10^7$, where $i,j'$ denote the sampled pair. Beyond this prefix, or for an untested tag, add $U$ per two powers starting with the odd exponent, using the modulo 3 bound. The screened prefix ends at an even exponent if further powers remain. Cap the total for this tag by $LU$. These are upper bounds for the true weights even where the enlarged primality list would admit more.

The joint probabilities $f_s$ round up in units of $10^{-15}$. The ratios $p_{rk}/p_{r0}$ and their products with $W_{rk}/U$ round up in units of $10^{-10}$. Round $Z_s$ and the two final masses up in units of $10^{-15}$. With $R=(q-1)q^{\lfloor\log_q 10^6\rfloor}$ and $C=100t$, the extra high-endpoint argument in hinge units $1/(200R)$ is $s(s-1)(s-2)CRLU/3$. Round the coefficient up. The positive suffix is summed against the same rounded weight for all four falling factorials of degree 0 through 3. The final per-state charges round up in units of $10^{-15}$.

## Truncation and the tail

In the [truncation argument](../TRIPLES.md#3-truncation-costs-through-503) use $S=\sum_{11\le p<q}T_p$, $H_j(S)=\sum_{i=0}^j\binom Si$ and $K=(ab+\lceil a/2\rceil)(1+c)(1+d)$. For true primes this smaller bound on allowed even divisors follows by pairing powers of 2 modulo 3 whenever the divisor has no factor of 3, with every other factor fixed. It works for all three errors, since they concern discarded true terms. Its expectation is $(1/2+2/3)(5/4)(7/6)=245/144$. At $31\le q\le709$ use $t_q=a_q(1+b_q/(q-1))/q$ as the Lipschitz cost across both payments. The three errors, without discounts, are bounded by
$$
t_q\left(\mathbb E[K 1_{n>10^9}]\mathbb E H_3(S)
+\frac{245}{144} A\mathbb E H_2(S)
+\frac{245}{144}\mathbb E[3^S]\frac{2626}{3^{25}}\right).
$$
Here $A$ is the expected discarded-tag count from the pair calculation. Indeed companions of a discarded tag are from other primes and hence independent of its presence. Also $H_3(25)=2626$ and $H_3(s)/3^s$ is decreasing for $s\ge25$. The third binomial moment of $T_p$ is $v_p/(p-1)$, where $v_p=a_pb_p/(p-1)^2$ is the second. Adding $T_p$ independently increases the third binomial moment by $t_p\mathbb E\binom S2+v_p\mathbb E S+v_p/(p-1)$ with the old $S$.

For $q>709$ adapt [the modulo 105 tail](../TRIPLES.md#4-all-primes-above-503). Compute separate maxima $k,u,h$ in the unit residue sieve for zero, one and two tags with the above divisor restrictions. For $n>10^{14}$ use $(ab+L)(1+c)(1+d)$ for all three as before. Use
$$
Y=k+uS+h\binom S2+L\binom S3
$$
as an upper bound on $(q-1)\sum_I w_I$. The mean term for the last summand is $(2/3)\mathbb E\binom S3$. The [tail program](high.py) computes the hinge through primes below $600000$, truncating only the subtracted expectation as in the earlier proof. Thereafter use $Y\le K(1+S)+K\binom S2+a\binom S3$, the inequality $(x+y+z)^4\le27(x^4+y^4+z^4)$ for nonnegative terms and $\binom s3^4\le1700000\cdot2^s$. The latter follows by checking through 20 then taking ratios. Thus in the geometric remainder replace the fourth moment constant by
$$
27\left((50+5000)\frac{415625}4+1700000\cdot75\right).
$$

In the fourth moment calculation use the larger original $K_0=a(1+b)(1+c)(1+d)$ in place of $K$. For every even $N\ge600000$ the growth factor in the dyadic block estimate satisfies $((2N-1)/(N-1))^2\le (1199999/599999)^2<4.01$. The geometric ratio is therefore at most $4.01/8$.

## Exceptions and final bound

By the [projection bound](../sparse/README.md), a modulus costs at most the product of $a_p/p$ for its distinct factors above 7 divided by its 7-smooth part. Higher powers can only decrease this. For the largest prime $q\ge31$ the ratio is at most $1.91/31$. The four largest ratios among all primes above 7 occur at $11,13,17,19$ by inspection of the multiplier ranges. For $k=2,3,4,5$ distinct primes above 7 the 7-smooth part is at least $210,30,6,2$ respectively. In each case multiplying the bound for $q$ by the first $k-1$ of those ratios and dividing by the indicated lower bound gives less than $42\cdot10^{-6}$. For $k>5$ further ratios are below one. Fewer than two large primes cannot give six factors.

It suffices to enumerate charges above $21\cdot10^{-6}$. The bounds for $k=4,5$ are already below this threshold. For $k=2,3$ exclude the following cases from this enumeration.

* A repeated prime above 7 contributes an extra factor at most $3/11<1/2$.
* For $q\ge101$ using $3/101$ in place of $1.91/31$ puts both bounds below the threshold.
* For $k=2$ a 7-smooth part greater than 210 is at least 420. For $k=3$ a 7-smooth part other than 30 or 42 is at least 60. These possibilities reduce the bounds by at least half.

For the remaining candidates enumerate sets of $k$ primes from 11 to 97 and the indicated 7-smooth parts, keeping $q\ge31$ and $1+m$ prime. The nineteenth largest bound exceeds $21\cdot10^{-6}$ and the sum of the nineteen largest is below $496\cdot10^{-6}$. Thus the latter is a valid budget for any nineteen exceptions.

[The verifier](check.py) adds the 48 shell charges from 31 through 709 to both scalar discount tables through 29 as in the combined proof. Including the three errors, the infinite tail and the budget for nineteen exceptions, the raw total is below $1.169386$. The [core search](../checks/six.txt) gives a discount of at least $0.169400$ including the forest checks, so the final bound is below $0.999986$. This contradicts a cover.

From the repository root run

```sh
work=$(mktemp -d)
clang++ -O3 -std=c++17 -ftrapv six/stages.cpp -o "$work/stages"
"$work/stages" 31 709 > "$work/table"
cmp "$work/table" six/table
PYTHONPATH=. python3 -B six/check.py "$work/table"
```

The [table](table) is additive across disjoint prime intervals, so the first calculation may also be divided into simultaneous runs followed by integer sums for each shell.
