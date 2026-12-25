# All divisors through 251 and a conditional count beyond 251

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider finite systems with distinct moduli of the form $p-1$ for primes $p\ge5$.
Use the [distortion comparison](../../PROOF.md) with caps 1 through 7,
then 1.48, 1.49, 1.52, 1.47, 1.61, 1.59, 1.57, 1.60
at the eight primes from 11 through 37, then $20/13$.

**Uniform estimate.** At every placement the total scalar stage payment
for $101\le q\le251$ is at most **0.008577205049755126**, where $q$ is
the largest prime factor of the modulus. The list includes every allowed
cofactor, power and number of prime factors. The same calculation gives
a linear functional of 180 prices for use with any compatible table of
[six rows](../rows/README.md).

**Conditional theorem.** Every cover containing the 28 classes of
[127-15](../robust/README.md) contains at least **1,036,560** distinct
moduli with largest prime factor at least 257 and with at least four
distinct prime factors above 7. These 28 classes enter through the initial
margin, the six-row prices and the charges for individual moduli. No upper
cutoff on the moduli is assumed in the theorem.

The unrestricted cost from 257 onwards remains open. In particular the
count leaves open the existence of a cover. Neither assertion uses the
earlier statistical test.

## One price for the two terms

At stage $q$, let $T$ be the product of independent prime powers
$p^{T_p}$ for $p<q$ with $\Pr(T_p\ge j)=c_p/p^j$ for $j\ge1$, where $c_p$
are the caps above. Put
```math
Z(t)=\sum_{d\mid t}\sum_{e\ge1} q^{-e}
\mathbf1_{2dq^e+1\text{ prime}},\qquad g(z)=(20z-7)_+/13.
```
Write $\beta(t)$ and $\alpha(t)$ for the maximum row price and maximum
parity sum of the [middle-range calculation](../test/README.md). Both
depend only on $\gcd(t,176400)$. Put $e(t)=\alpha(t)-\beta(t)$.
The payment to bound is
```math
\mathbb E\left[\beta(T)g(Z(3T))+e(T)g(Z(T/3^{T_3}))\right].
```
Use $\Pr(T=3t)=\Pr(T=t)/3$. Collecting the coefficients of $g(Z(t))$
rewrites this as $\mathbb E[w(T)g(Z(T))]$, where
```math
w(t)=
\begin{cases}
3\beta(t/3)&3\mid t,\\
e(t)+e(3t)/3+e(9t)/6&3\nmid t.
\end{cases}
```
This is the collection of prices in [the activation argument](../pairs/activation.md).
Thus $w$ depends only on the shell $\gcd(t,R)$ with
$R=529200=2^4 3^3 5^2 7^2$, which has 180 divisors.
Also $0\le w\le1/2$. Taking $w=1/2$ gives the scalar bound directly.
Indeed only even valuation products contribute to the scalar comparison,
and conditional on divisibility by 2 the quotient by 2 has the original law.

For 127-15 the [early result](../robust/README.md) uses four possible
row-dependent measures through 37. Its uniform continuation argument
allows all subsequent payments to use the reference caps here with the
single weight vector $(1,0,1,0.94,1,1)$, regardless of which measure was
chosen. We use exactly those weights.

## Retained first and second powers

Put $N=10^9$, $N_2=10^7$, $W=255255=3\cdot5\cdot7\cdot11\cdot13\cdot17$.
Use the divisor-closed set
```math
D=\{1\}\cup\{d>1:P^+(d)<q,\ d/P^+(d)\le N\}.
```
For each of $a=1,2$ retain $d$ unless $2dq^a+1$ has a common factor
with $W$. Apply additional tests for $a=1$ on $d\in D$ and for
$a=2$ on $d\le N_2$. Reject if there is a prime factor from 19 to 97
or a failure of Fermat's congruence to base 2. Every rejected number is
composite since $2dq^a+1>97$. Let $b_a(d)$ be the retention indicator and
```math
X(t)=\sum_{d\mid t}(qb_1(d)+b_2(d)),\qquad K=7q^2.
```
By monotonicity and the slope bound for $g$,
```math
g(Z(t))\le
\frac{20X(t)-\min(K,20X(t))}{13q^2}
+\frac{20\tau(t)}{13q^2(q-1)} .
```
The second term allows every exponent above two.
We compute the positive terms by divisibility and the subtracted term
by grouping extensions of an ordered prefix.

## First moments in the cofactor shells

Write $h(d)=\Pr(d\mid T)$. For $s=\gcd(d,R)$ put
$v_s=\mathbb E[w(T)\mid d\mid T]$. This depends only on $s$, since at
each $p\le7$ the excess valuation above that in $d$ has the original
geometric law. The first-moment contribution of a single cofactor
therefore uses $h(d)v_s$. For the unsieved sum of $h(d)$ at shell $s$
use
```math
A_s=\frac1s
\prod_{p\le7,\ p\nmid R/s}\frac p{p-1}
\prod_{7<p<q}\left(1+\frac{c_p}{p-1}\right).
```
The first product sums over the extra powers at saturated coordinates.

To subtract the rejections by $W$ even beyond the finite tree, first
collect $h(u)$ by residue $x\bmod W$ for all $u$ supported on
$7<p<q$. Starting with unit mass at 1, each new $p$ preserves the current
array and adds the old entries at $x$ with factors $c_p/p^j$ at
$xp^j\bmod W$ for $j\ge1$. Call the lower array $H$. For all $y$ compute
```math
F(y)=\sum_x H(x)\mathbf1_{\gcd(1+2xy,W)>1}.
```
To do so, first compute the complementary sum using the six prime
coordinates in turn. At a prime $p\mid W$, fix all other coordinates and
sum the $p$ entries over $x\bmod p$. For output coordinate $y\bmod p$
subtract just the entry at $x=-(2y)^{-1}\bmod p$ if $p\nmid y$.
Each update applies the single-coordinate coprimality test. Subtract
the result from the total of the **same lower array**, yielding $F$
exactly for those rounded input masses.

For each 7-smooth $b$, a lower bound for $F(bq^a)/b$ goes to the
rejection total for $s=\gcd(b,R)$. This represents $d=bu$.
Separately subtract $h(d)$ for each additional rejection inside its
finite range, only when it passed the test by $W$. Let $A_{s,a}$ be
the resulting upper bounds. The coefficient paid against $v_s$ is
```math
\frac{20}{13q^2}\left(q A_{s,1}+A_{s,2}+\frac{A_s}{q-1}\right).
```

## Grouping every possible next prime

Build the [first-crossing tree](../../dozen/README.md#2-first-crossings)
starting from 1. Append each possible prime factor in nondecreasing order
and stop after the first product above $N$. The nodes are exactly $D$.
The same divisor transform as in that proof computes $X(n)$ from the
labels $qb_1(n)+b_2(n)$ on all nodes. Divisor closure follows by deleting
factors. In particular a divisor that keeps the largest factor has the
product of the remaining factors at most $N$.

Given $T$, let $n$ be the longest prefix of its ordered prime factors
with product at most $N$. For a given $n$, conditioning on this prefix
being the longest forces every possible next factor $p$ with $np\le N$
to be absent as an additional factor. If there is a further factor at
most 7, omit this event from the subtraction. Otherwise the price is
$w(n)$. The remaining possibilities are primes
```math
p\ge P^+(n),\quad 7<p<q,\quad np>N,
```
with $P^+(1)=1$. Independently at each such prime, the chance $a_p$ of
at least one additional copy is $1/p$ if $p\mid n$ and $c_p/p$ otherwise.
This uses only coordinate-wise conditioning. Denote the corresponding
indicators by $I_p$.

The divisor sets of $np$ outside the divisors of $n$ are disjoint for
different $p$. Each new divisor has a strictly higher exponent than $n$
at precisely that one prime. Hence
```math
X(T)\ge X(n)+\sum_p I_p\big(X(np)-X(n)\big).
```
Put $L=(K-20X(n))_+$ and
$D_p=\min(L,20(X(np)-X(n)))$.
If $L>0$, the conditional mean of $\min(K,20X(T))$ is at least
```math
K-L\prod_p(1-a_pD_p/L).
```
Indeed $1-\prod_p(1-I_pD_p/L)\le\min(1,\sum_p I_pD_p/L)$
pointwise, and the factors are independent. If $L=0$ the lower bound is
$K$. Thus all possible next primes contribute through their own
increments. The method ignores additional gains that need two different
new primes or further repetitions of one.

Multiply the displayed bound by the mass of the prefix with the small
coordinates fixed and sum by state shell $\gcd(n,R)$. Divide by
$13q^2$ and subtract against the prices $w_s$.

## Directed arithmetic and results

[The evaluator](crossings.cpp) uses scale $10^{18}$. The unrestricted
moments and final positive coefficients round up. The residue arrays,
small-part reciprocals, rejection weights, prefix masses and final
subtractions round down. A rounded zero in a lower recurrence allows
its remaining terms to be dropped. For the conditional product, start
with the lower prefix mass $m$ and update $l\gets l-\lfloor l a_pD_p/L\rfloor$
starting from $l=m$. Thus $l$ bounds the residual product times $m$
from above. The credit $mK-lL$ bounds the charge to subtract from below.
This uses nonnegativity of the conditional lower bound, even if $m$ itself
has rounded down. The modular powering routine is as in the
[first-crossing calculation](../../dozen/cross.cpp). Use signed overflow
traps and unsigned Montgomery arithmetic. All tested moduli are below
$2^{58}$.

Each [stored line](coefficients.txt) gives the prime, tree size, leaves,
mass lost to rounding on the partition of prefix events and 180 pairs of
integers in increasing order of the divisors of $R$. Each pair consists
of a payment against $v_s$ and a credit against $w_s$.
[The checker](check.py) transfers the payments to the $w$ coordinates
by exact geometric convolution on each of the four primes through 7.
It uses fractions and rounds the final bound up once.

| Range | Nodes | Uniform scalar bound | Weighted bound for 127-15 |
|---|---:|---:|---:|
| 101–223 | 1,909,512,996 | 0.007575137514728971 | 0.006955767579479962 |
| 101–251 | 3,201,319,922 | 0.008577205049755126 | 0.007817825046733749 |

The intervals overlap. Their charges must be used separately.

## A conditional count

Fix $Q=223$ or $251$. Call a modulus exceptional if $q>Q$ and it has at
least four distinct prime factors above 7. Use the same argument as the
[activation proof](../pairs/activation.md), with all classes through $Q$
included for distortion. Beyond $Q$ first charge the nonexceptional
classes by [the uniform bound for pairs](../pairs/high.md). For each
exception choose between its individual charge outside the list and the
activation bound inside the list. The insertion bound applies at its own
prime using only the nonexceptional classes there and the exceptional
ones inserted earlier at that prime. Restrictions on the lists at primes
below $q$ are unnecessary because all past coordinates enter through
their density caps.

The comparison for the selected lists is valid for each initial profile
of 127-15 by the [uniform continuation proof](../robust/README.md).
For the individual charge, condition on the original small coordinates.
For each surviving row $r$, its original profile weight times the product
of its cap ratios at the modified primes dividing the modulus is at most
the reference row weight $b_r$. This follows from the same product
inequality with each ratio raised to at least 1. The individual charge
using the reference weights therefore also bounds this charge under the
chosen initial measure.

Subtract the appropriate weighted row above and the corresponding
[nonexceptional charge](../pairs/high.txt) from the exact
[margin through 97](../robust/runlog). This leaves the following strict
lower bounds on the sum of the exceptional charges. There is no separate
truncation fee or prime tail in this count, since the two inputs already
cover all powers and the second covers arbitrarily large primes.

| $Q$ | Charge for nonexceptions beyond $Q$ | Required exceptional charge exceeds |
|---:|---:|---:|
| 223 | 0.0020818465183782 | 0.00383381752774479 |
| 251 | 0.0016461963176743 | 0.00340741026119490 |

Use the [two enumeration programs](charges.py) with cutoff $M=16\cdot10^9$
and comparison level $10^{-9}$. Write $m=2hvq^j$ with $h$ 7-smooth and
$v$ supported on primes strictly between 7 and $q$. Put
$C=1.61\cdot1.60\cdot1.59\cdot1.57$, $c=20/13$ and
$u=2\cdot11\cdot13\cdot17\cdot19\cdot23\cdot227$.
If there are $k\ge4$ distinct prime factors above 7, their caps have
product at most $Cc^{k-4}$. For $m>M$ use the individual estimate.

* For $k\le6$ use $Cc^2/M$.
* For $k=7$ and $h\ge2$ use $Cc^3/(2\cdot29u)$. The same bound holds
  for $h=1$ since the original weight table gives $V_2\le0.223<1/2$.
* For $k\ge8$ use $Cc^4/(31\cdot29u)$, as each additional distinct
  prime grows the denominator by a larger factor than the numerator.

All three expressions are below $10^{-9}$. Inside the cutoff the
[main](charges.txt) and [alternate](alternate.txt) enumerations give
47,567,863 candidates for $q>223$. In the alternate program the stride
for a prime index is raised to 400,000 to accommodate the larger range.
Keep the rounded charges above $10^{-9}$ and sum the largest of them.

| $Q$ | Above comparison level | Number summed | Upper sum in units $10^{-17}$ |
|---:|---:|---:|---:|
| 223 | 1,468,087 | 920,084 | 383381643743346 |
| 251 | 1,266,634 | 1,036,559 | 340740934443582 |

Since moduli are distinct, the displayed sums dominate any selection
of at most that size, including exceptions outside the cutoff.
Both sums are strictly below the corresponding required amounts.
The second row gives the theorem.

## Verification

First check the earlier inputs by the instructions for
[127-15](../robust/README.md) and [the pair bound](../pairs/high.md).
Use Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic
and overflow traps. Run from the repository root.

~~~sh
python3 -B reduction/grouped/check.py
python3 -B reduction/grouped/check.py --rebuild
python3 -B reduction/grouped/check.py --counts
python3 -B reduction/grouped/check.py --alternate
python3 -B reduction/grouped/audit.py
~~~

The first command reads the stored table. The second regenerates every
line. Its C++ program also accepts disjoint prime intervals as the first
two arguments with the last two arguments fixed at 1000000000 and
10000000. Concatenate the outputs in increasing prime order.
The next two commands perform the optional count checks separately.

[The small audit](audit.py) compares the full residue transform with
direct summation at 14 arguments for $q=101$. It also uses $W=105$,
$N=128$, $N_2=64$ and evaluates all 180 shells independently. It lists
the divisors and uses exact geometric series for each residue cycle.
The [rounded differences](audit.txt) are nonnegative and at most
$62\cdot10^{-18}$ for payments and $49\cdot10^{-18}$ for credits.
