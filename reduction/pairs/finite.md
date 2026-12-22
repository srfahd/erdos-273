# Pair averages for the stages from 101 through 997

We use the [scalar comparison](../../PROOF.md) and its [six-row version](../rows/README.md). The multipliers are 1 through 7, then $1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60$ at the eight primes through 37, then $20/13$. At the primes $101\le q\le997$ restrict the modulus list used to distort at $q$ to those with **at most two distinct** prime factors strictly between 7 and $q$. Each modulus is even, has largest prime $q$, and is one less than a prime. We need only the caps at earlier stages. We obtain the following upper bounds on the sum of the 143 payments, including every power.

| Information used | Upper numerator in units of $10^{-16}$ |
|---|---:|
| All placements, no survival discount | 84009238904619 |
| [Specified placement of 28 classes](../mixed/README.md), six weighted rows | 74814588489611 |

## A single function for both bounds

Let the independent integer valuations have tails $\Pr(T_p\ge j)=c_p/p^j$ for $j\ge1$. Write $x=\prod_{p\le7}p^{T_p}$ and $y=\prod_{7<p<q}p^{T_p}$. The mass at each 7-smooth $x$ is $8/(35x)$. For a smooth argument $s$ and a divisor $v$ of $y$ put
$$
z_v(s)=\sum_{h\mid s}\sum_{\substack{e\ge1\\ 2hvq^e+1\text{ prime}}}q^{-e},\qquad
F(s,y)=g\left(\sum_{\substack{v\mid y\\\omega(v)\le2}}z_v(s)\right),
\qquad g(z)=\frac{(20z-7)_+}{13}.
$$
Here $\omega$ counts distinct prime factors. Enlarging any finite list to this one increases the estimate by monotonicity.

* In the scalar comparison the valuation product must be even. Conditional on $T_2\ge1$, the law after removing the first factor of 2 is unchanged by the geometric law. Thus we charge $\frac12\mathbb E F(x,y)$.
* With the six rows use the [local payment rule](../mixed/linear.md) that pays cofactors divisible by 6 first. In the notation there the charge is
$$
\mathbb E\big[\beta(x) F(3x,y)+(\alpha(x)-\beta(x)) F(x/3^{T_3},y)\big].
$$
Indeed $h\mid3x$ means either $h\mid x$ with $3\nmid h$, or $h=3d$ with $d\mid x$. These are exactly the two cofactor types after fixing the row. The largest weighted surviving fraction of one row is $\beta$, and the largest sum on one parity is $\alpha$. Thus $0\le\beta\le\alpha\le1/2$. Add the two nonnegative masses at their respective arguments before integrating over $y$.

## Averages and joint probabilities

Let $r=\Omega(y)$ count prime factors with multiplicity. There are $r$ present tags $p^i$ with $1\le i\le T_p$. For two tags $a,b$ let $w_{a,b}=z_{ab}$ if their underlying primes differ, and zero otherwise. The sum in $F$ is exactly
$$
z_1+\sum_a z_a+\sum_{\{a,b\}} w_{a,b}.
$$
For $r=0,1$ evaluate directly. For $r\ge2$ this expression is the average, over unordered pairs of different tags, of
$$
z_1+\frac r2(z_a+z_b)+\binom r2 w_{a,b}.
$$
Each tag appears $r-1$ times. Convexity bounds $F$ by the average of $g$ of these expressions. In particular two powers of the same prime must still be sampled. Only their product contribution is zero.

Retain $r<K=25$. Compute the law of $r$ by multiplying the polynomials of coefficients $1-c_p/p$ at 0 and $c_p(p-1)/p^{j+1}$ at $0<j<K$, modulo $z^K$. To require a tag set the coefficients below its exponent to zero before multiplication, without normalizing. Two tags of the same prime require only the larger exponent. The code uses prefix and suffix products omitting the specified primes.

Screen all tags through 6000. Every first power is screened. For larger tags put $l_p=\lfloor\log_p6000\rfloor$. The number of pairs touching any such tag is at most
$$
(r-1)\sum_p(T_p-l_p)_+.
$$
For each prime insert the factor $(j-l_p)_+$ into its polynomial coefficients and convolve with the remaining primes. Sum the results and multiply the coefficient at $r$ by $r-1$. Apply this bound for $r\ge2$ only. For each of these pairs use the full bound $\tau(s)/(q-1)$ for both individual terms and the product, where $\tau$ counts divisors. This handles arbitrarily large prime powers.

## Integer arithmetic

Use $L=q^2(q-1)$ as denominator. For the base, screened tags and their eligible products, consider $m=2hvq^e$ at $e=1,2$. When $m+1$ fits in a signed 64-bit integer, a divisor through 97 or failure of Fermat's base-two test through $10^{12}$ proves compositeness. All candidates exceed 97. Keep all undecided cases and every $e\ge3$. With retention indicators $I_1,I_2$, the numerator at $h$ is
$$
(q-1)(q I_1+I_2)+1.
$$
Prefix sums along the four prime-power directions sum over $h\mid s$.

Round masses, convolution coefficients and payments upwards in units of $10^{-16}$. For a given pair divide the joint mass at count $r$ by $\binom r2$, rounding up again. With the scaled values of $z_1,z_a,z_b,w_{a,b}$ denoted by $D,A,B,C$, the amount to multiply by this mass is
$$
\frac{(20D-7L+10r(A+B)+10r(r-1)C)_+}{13L}.
$$
The positive terms form a suffix. Use the same rounded mass in its three moments against $1,r,r(r-1)$, so the negative constant is harmless. Round up the resulting charge at each $s$, multiply by the upward rounded weights at that argument and round up the total at each prime.

## Omissions

Write $D_r=1+r+\binom r2$. Bound $F(s,y)$ by $20\tau(s)D_r/(13(q-1))$. Use the following upper weights and cutoffs for the two comparisons.

| Comparison | Smooth variable times weight | Mean $N$ | Retain |
|---|---|---:|---|
| Scalar | $\tau(x)/2$ | $35/16$ | $x\le10^{10}$ |
| Rows | $\tau(3x)/2$ | $175/48$ | $3x\le10^{10}$ |

The second uses $\alpha\le1/2$. The means follow from the independent geometric laws. Subtract the retained contributions rounded down from $N$ rounded up, giving $N'$. The omitted cost at each prime is at most
$$
\frac{20}{13(q-1)}
\left[N'\mathbb E D_r + N \frac{D_K}{3^K}\mathbb E 3^r\right]
$$
by independence and the decrease of $D_r/3^r$ for $r\ge K$. When adjoining prime $p$, add $c_p/(p-1)^2+\mathbb E[r]c_p/(p-1)$ to $\mathbb E\binom r2$ using the old mean, then add $c_p/(p-1)$ to the mean and multiply $\mathbb E 3^r$ by $1+2c_p/(p-3)$. These identities follow by summing the tails. All three running values round up. The [program](pairs.cpp) uses signed 128-bit intermediates, checked narrowing of rounded divisions and overflow trapping.

## Reproduction

Run these commands from this directory. The five integer columns are $q$, scalar payment, scalar omission, weighted payment and weighted omission. The last two columns in the console give decimal running totals for convenience.

```sh
c++ -O3 -std=c++17 -ftrapv pairs.cpp -o /tmp/ep273-pairs
/tmp/ep273-pairs ../test/prices.txt 101 997 | cut -d' ' -f1-5 > /tmp/ep273-pairs.txt
diff ../../checks/pairs.txt /tmp/ep273-pairs.txt
python3 -B toy.py ../test/prices.txt
```

The [small check](toy.py) uses $q=101$, smooth cutoff 1200, and tags through 169. It uses direct divisors, integer polynomial multiplication with a common denominator and fractions. The number of unscreened tags is calculated by subtracting all screened incidences from the total. It checks both payments and both omission costs.
