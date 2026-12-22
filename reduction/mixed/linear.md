# A deterministic upper bound with at most one earlier prime above 7

Fix the placement of 28 classes, row weights and distortion multipliers of the six-row calculation. For the primes $101\le q\le997$, retain all admissible moduli $m=fq^e$ with $e\ge1$ and every prime factor of $f$ below $q$, subject to **one restriction**. The part of $f$ supported on primes above 7 must be 1 or a power of one prime. Neither the size of that power nor the exponent of $q$ is bounded.

With the row coefficients $\alpha,\beta$ of the middle-range test and $g(z)=(20z-7)_+/13$, the resulting cost satisfies
$$
\sum_{101\le q\le997}
\mathbb E[\beta g(Z)+(\alpha-\beta)g(Z_A)]<0.001333.
$$
Here $Z$ sums the active weights $q^{-e}$ of the retained list, while $Z_A$ restricts to $3\nmid f$. The coefficients are nonnegative. They depend on the 7-smooth part $x$ of the valuation product $T=xy$ through $\gcd(x,176400)$. The estimate uses the local rule paying type B first. Moduli for which $f$ has two or more distinct prime factors above 7 must be treated separately.

## One tag

Write $r=\Omega(y)$, counting prime factors with multiplicity. For each prime $11\le p<q$, the tags present are all $p^i$ with $1\le i\le T_p$. There are $r$ tags. For either list of classes write the sum as
$$
Z=z_1+\sum_{p^i\mid y,\ i\ge1} z_{p^i}.
$$
For a tag $a$ or $a=1$, its cofactors are $f=2ha$ with $h\mid3x$, additionally $3\nmid h$ for list A. This follows by fixing the row modulo 6 before compressing the other digits. The part $z_a$ adds $q^{-e}$ when $2haq^e+1$ is prime. Distinct tags index disjoint lists even when they are powers of the same prime. This uses the one-prime restriction.

If $r=0$ the cost is $g(z_1)$. For $r>0$, Jensen's inequality gives
$$
g(Z)\le\frac1r\sum_{p^i\mid y,\ i\ge1}g(z_1+r z_{p^i}) .
$$
Consequently one needs only $\Pr(r=0)$ and the joint probabilities $\Pr(\Omega(y)=r,\,T_p\ge i)$ for each tag. The coefficients $z_a$ depend on $q,x,a$ alone, irrespective of which other tags appear.

## Omissions

For $x=2^i3^j5^k7^l$ let $n(x)=(i+1)(j+2)(k+1)(l+1)$ count all $h\mid3x$. Each tag or the base contributes at most $n(x)/(q-1)$ after summing all powers of $q$. Using $\alpha\le1/2$ gives the pointwise bound
$$
\beta g(Z)+(\alpha-\beta)g(Z_A)
\le \frac{10}{13(q-1)}n(x)(1+r).
$$

Retain $x\le10^{11}$ and $r<K=28$. The mean $N=\mathbb E n(x)$ is $2(5/2)(5/4)(7/6)=175/24$. Compute an upper bound $N'$ on the discarded smooth first moment by subtracting $\sum_{x\le10^{11}}8n(x)/(35x)$ over the 7-smooth values from $N$. The mass at $x$ is $8/(35x)$. The variables $x$ and $y$ are independent. Since $(1+r)/3^r$ decreases in $r$, the loss at each prime is at most
$$
\frac{10}{13(q-1)}
\left[N'(1+\mathbb E r) + N\frac{K+1}{3^K}\mathbb E 3^r\right],
\quad
\mathbb E r=\sum_{11\le p<q}\frac{c_p}{p-1},
\quad
\mathbb E 3^r=\prod_{11\le p<q}\left(1+\frac{2c_p}{p-3}\right).
$$
All indices $p,q$ range over primes. The identities follow by summing the independent tails $c_p/p^e$ for $e\ge1$.

## Finite calculation

Use denominator $L=q^2(q-1)$ for each cofactor weight. For $a\le5000$, test $2haq+1$ and $2haq^2+1$ for compositeness. Discard a number only if divisible by an odd prime through 97 or if it fails Fermat's base-two test. The numbers tested exceed 97. If the second test input would exceed signed 64-bit range, keep it. With $b_1,b_2$ the two retention indicators, the scaled cofactor weight is
$$
(q-1)(qb_1+b_2)+1.
$$
The 1 includes every exponent from 3 onwards. At larger tags take the full reciprocal sum $1/(q-1)$, a scaled weight $q^2$ per cofactor.

For each tested tag and the base, loop over 7-smooth $d\le10^{11}$ and store the contribution from $h=3d$ and also $h=d$ if $3\nmid d$. For list A use only the latter. Four prefix sums along increasing prime-power coordinates then give the two totals at $x$, since $h\mid3x$ is equivalent to one of these two disjoint forms with $d\mid x$. Untested tags use $n(x)$ and $n(x)/(j+2)$ for their counts.

The scale for probabilities and costs is $U=10^{17}$. For $\Omega(y)<K$ it suffices to convolve the first $K$ point masses, $1-c_p/p$ at zero and $c_p(p-1)/p^{t+1}$ at $0<t<K$. Store upward-rounded masses. Prefix and suffix convolutions omitting $p$ give the law for the other primes. Multiply by each mass at $p$ and sum over exponents $t\ge i$ to obtain the joint probability. All products in these computations round up at scale $U$. Sum the joint probabilities over untested tags before the Jensen calculation since they have identical weights.

Write $B$ and $D$ for the scaled base and tag weights, and $P_r$ for the upper estimate on the joint probability in integer units. Use
$$
\frac{1}{13LU}\sum_{r=1}^{K-1}
\left\lceil\frac{P_r}{r}\right\rceil(20B-7L+20rD)_+
$$
for that tag. Positive terms form a suffix since $D\ge0$. Use the same rounded weight for the constant and linear terms when summing that suffix, even if $20B-7L$ is negative. Add the separate term at $r=0$. After multiplying the two charges by their exact row coefficients and $8/(35x)$, round their sum up for each $x$ in units of $1/U$.

In the omission calculation the initial $N$ rounds up, subtracted terms round down, and means, moments and final payments round up. The sieving products use signed 128-bit arithmetic. Integer narrowing of the rounded divisions is checked, and signed overflow trapping is enabled. Decimal output is for display.


## Reproduction

Use the row table supplied with the middle-range test. The first command builds the full calculation. The last checks a smaller example against Python using direct divisors, exact coefficient convolutions and fractions. For that check $q=101$ and $x\le10000$. It cross-checks both the retained terms and the omission bound.

```sh
clang++ -O3 -std=c++17 -ftrapv linear.cpp -o /tmp/ep273-linear
/tmp/ep273-linear ../test/prices.txt
python3 -B check_small.py ../test/prices.txt
```

The columns are prime, cost on retained states, omission bound, cumulative bound (all three in $1/U$ units) and cumulative decimal.

The 143 stages sum to at most $133295792189567/10^{17}=0.00133295792189567$, including $218086084168/10^{17}$ for omitted states.
