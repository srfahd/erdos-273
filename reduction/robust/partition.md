# A cost of separating divisors

On 127-15, a direct use of Jensen's inequality to separate large-prime
divisors gives too large a bound for the [middle range](../test/README.md).
The calculation below concerns one particular upper bound on the
middle-range expression. A lower bound on that upper bound leaves the
original expression open.

## The proposed upper bound

Keep the reference law and row weights $b=(1,0,1,0.94,1,1)$ used in
[the diagnostic](README.md). Write $T=SR$ for its 7-smooth component
and its component supported on $11\le p<q$, respectively. Set
$k=\Omega(R)$, $H=2^k$, and $g(z)=(20z-7)_+/13$.
For each divisor $d\mid R$ put
```math
 z_d=\sum_{h\mid 3S}\sum_{e\ge1}
 \frac{\mathbf 1_{2hdq^e+1\ {\rm prime}}}{q^e}.
```
For $a_d$ impose also $3\nmid h$. Thus $Z=\sum_{d\mid R}z_d$ and
$A=\sum_{d\mid R}a_d$ are the two loads. Let $\alpha$ be the greater
parity sum of the six row prices at $S$ and $\beta$ the largest single
row price, both including $b$. The statistical calculation concerns
the expectations of $\beta g(Z)+(\alpha-\beta)g(A)$.

Since $\tau(R)\le H$, append $H-\tau(R)$ zero terms and apply Jensen
to the resulting average. This gives
```math
 \beta g(Z)+(\alpha-\beta)g(A)
 \le \frac1H\sum_{d\mid R}
 \left(\beta g(H z_d)+(\alpha-\beta)g(H a_d)\right).
```
The advantage of the right side is that each summand depends only on
$q,S,d,k$. Summing the expectations of the right side from 101 through
200000 costs at least $1261237401796255/10^{17}=0.01261237401796255$.
This exceeds the budget of $0.012364431626$ rounded up, even if we add
back the full $0.000026$ truncation fee. This result uses a subset
of certified primes. It is independent of the
[trial-division obstruction](screen.md). It does not address $H=\tau(R)$
or estimates that group more primes before applying Jensen.

## Checking the lower bound

Restrict to $e=1$, $k\le14$ and the following ranges.

| Primes $q$ | Maximum $d$ | Maximum $S$ | Lower numerator in units $10^{-17}$ |
|---|---:|---:|---:|
| 101–503 | 150000 | 700000 | 1164666995259691 |
| 509–997 | 30000 | 50000 | 71765963505837 |
| 1009–1999 | 15000 | 50000 | 24804443030727 |

Use the [dual calculation](../dual/README.md) to obtain the lower
endpoints for $\Pr(d\mid R,\ \Omega(R)=k)$ on scale $10^{16}$. For
each $q,d$, form counts $X,Y$ for $q a_d,q z_d$ at first powers by
the same divisor sums over the smooth states. Each accepted integer
$n=2hdq+1$ has a prime certificate. Its predecessor has known
factorization. For each distinct prime $p\mid n-1$ the checker finds a
base $u$ with
```math
 u^{n-1}=1\pmod n,\qquad u^{(n-1)/p}\ne1\pmod n.
```
Thus the order of this unit contains the full power of $p$ in $n-1$.
All the orders divide $\varphi(n)$, forcing $n-1\mid\varphi(n)$ and
primality. Failure to find a witness only decreases a count.
Montgomery multiplication uses radix $2^{64}$ and $n<2^{58}$. The
only initial bases are at most 37. The modular inverse and reduction
use unsigned wraparound modulo $2^{64}$, and the sum before shifting
is below $2^{124}$.

For each $S$, place a mass $8(\alpha-\beta)/(35S)$ at count $X$
and $8\beta/(35S)$ at count $Y$, rounding each down on scale $10^{17}$.
At each $k$ take the weighted sum over counts $j$ of
$(20Hj-7q)_+/(13qH)$ and round down on the same scale. Multiply by
the probability lower endpoints, sum over $k$ and round down once
more for this $q,d$. Every quantity being multiplied is nonnegative.

From the repository root run

    python3 -B reduction/robust/partition.py

The [replay](partition.txt) reports the subtotal and cumulative lower
numerators for each prime range.

## Independent check on three primes

Run the following command separately.

    python3 -B reduction/robust/partition.py --audit-only

At 101, 509 and 1009 the [second implementation](direct.cpp) uses
direct convolution instead of dividing generating functions,
explicit divisor lists instead of the divisor sums, and ordinary
modular arithmetic. It uses scale $10^{18}$. The numbers of divisors
and accepted primes match in each case. The [last column](audit.txt)
is the difference between lower numerators at a common scale of
$10^{18}$. The discrepancy is at most 11,197 units. This test is a
cross-check on those three primes only.
