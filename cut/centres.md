# Distinct centres for first-digit families

Suppose a finite cover as in the [prefix theorem](README.md) exists. Consider families of pairwise disjoint classes with the same largest prime factor $127\le q<10^{10}$, each of modulus $qf<10^{130}$ with $q\nmid f$. Require exactly $K_q=\max(106,1+\lfloor q/5\rfloor)$ members whose reduced classes modulo $f$ have a common point avoiding every original class at a smaller largest prime factor. Set $D=\operatorname{lcm}_f f$ and let $a$ be that point modulo $D$. Call $(q,D,a)$ the centre of the family.

There must be **at least 2,130 distinct centres** with $D>14\,414\,400$. Even after forgetting $q$, the resulting classes $a\bmod D$ can be chosen pairwise incomparable under inclusion. Different families can share members or have the same largest prime factor.

## Assigning mass to centres

Take the one-level profile of the [tail calculation](tail.py) with $k=105$, $X=10^{10}$ and $l=130$. Its combined charge is at most $0.000079232326405$. By the [first-hit argument](../dozen/hinge.md), the mass of points escaping the prefix whose first hit is at a retained intermediate stage with more than $\max(105,q/5)$ active first digits exceeds
$$
0.000391614828-0.000079232326405.
$$
Indeed, the omissions, primes above $X$ and the hits on all other fibres have already been charged. At each such point take one active representative of valuation one for each of the $K_q$ smallest first digits covered by active valuation-one classes, breaking ties by the least modulus. These representatives give a family as defined above. All points assigned to a fixed centre satisfy $x\equiv a\pmod D$.

For $p\le113$ take the split multipliers $a_p,b_p$ of the prefix. For $127\le p\le700$ take $a_p=1/((1-\theta_p)(1-\operatorname{spare}(p,1)))$, $b_p=1$ as in the tail calculation. Above 700 use $a_p=2$, $b_p=1$, dominating both multipliers used there. By the [projection bound](../dozen/middle.md#omitted-classes), each centre receives mass at most
$$
\rho(D)=\prod_{p^j\parallel D}\frac{a_p b_p^{[j>1]}}{p^j}.
$$

## Bounding the exceptional periods

Set $B=7\,000\,000$. We enumerate all possible pairs $(q,D)$ with $\rho(D)>1/B$. Since all $f$ are distinct even divisors of $D$, we have $q<5\tau(D/2)$. Furthermore
$$
\tau(D/2)^3\rho(D)<26.
$$
The [driver](centres.py) bounds the product by taking local maxima over exponent zero and exponents $1\le j\le5$ of
$(j+[p\ne2])^3a_p b_p^{[j>1]}/p^j$, using 1 at zero. From exponent five on, the ratio is at most $(6/5)^3/2<1$. Every prime above 2999 has local maximum 1. Thus $\tau(D/2)^3<26B<600^3$ for these exceptional periods and every prime factor of $D$ is less than $q<3000$.

The [enumerator](centres.cpp) visits prime powers in increasing prime order, starting with a positive power of 2. At each digit it rounds $10^4/\rho$ down after multiplying the previous lower bound by the new inverse probability factor. These factors are at least one, so exceeding $10^4B$ excludes every extension. Above 700 the first factor is $p/2$, increasing with $p$. Keep nodes with $\tau(D/2)\ge106$ and $P^+(D)<5\tau(D/2)$. There are 469,217 candidates, the largest divisor count being 480.

For each eligible prime $q$ we test
$$
X_q(D)=\#\{f\mid D:2\mid f,\ 1+qf\text{ prime}\}\ge K_q.
$$
We first use trial divisors through 127, then full trial division for surviving pairs. The largest sieved prime has square above $3000D+1$ for every candidate. Exactly 177 pairs remain. The [small-period list](../checks/weights-local.txt) independently confirms that all eligible pairs with $D\le14\,414\,400$ occur here, including any that could have fallen below the mass threshold.

Two families at the same pair share at least $h=2K_q-X_q(D)$ moduli. Each shared modulus fixes a unique reduced residue since the original moduli are distinct. For each $p\mid D$ let $j_p$ be the greatest $0\le j\le\nu_p(D)$ with $X_q(D/p^j)\ge h$. The lcm of the shared cofactors is divisible by $D/C$, where $C=\prod p^{j_p}$. Otherwise all shared cofactors would divide $D/p^{j_p+1}$ for some $p$ with $j_p<\nu_p(D)$. All centres at this pair therefore agree modulo $D/C$, so their number is at most $C$. The verifier finds $C\le2$ throughout.

## Counting

Keep the small-period centres separately. Among the classes $a\bmod D$ obtained from the other centres, retain just the inclusion-maximal classes and choose one associated $q$ per distinct class. This preserves the union since the cover is finite. The projection bounds charge each entire class, regardless of which first hit led to it.

For a retained pair let $M$ denote $10^4$ divided by its rounded lower bound for $10^4/\rho(D)$. The sum of $CM$ over small periods is at most $0.000005396566398$. For the other retained pairs the sum of $C(M-1/B)$ is at most $0.000002759606854$. Every other possible centre costs at most $1/B$. If there are $N$ distinct maximal classes with $D>14\,414\,400$, this gives
$$
0.000391614828 < 0.000079232326405 +
0.000005396566398 + 0.000002759606854 + N/B .
$$
Hence $N\ge2130$.
