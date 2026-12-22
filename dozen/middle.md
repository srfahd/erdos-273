# A finite range for the common prime and its exponents

Write $P$ for the last prime of the prefix and $s$ for the next prime. Use independent uniform digits through 7 and the split multipliers of [the prefix calculation](../adaptive/stages.cpp) from 11 through $P$, continuing the pair $(2.68,2.40)$ if necessary. Write $q=P^+(m)$, $e=\nu_q(m)$ and $f=m/q^e$ for each modulus.

## A sufficient prefix bound

Fix $X$, $L=10^l$ and $d=3$. Suppose the distorted probability of escaping all classes with $q\le P$ exceeds the combined charge calculated below. Then a finite cover must contain a family of at least $s$ pairwise disjoint classes with the following properties.

* The same $s\le q\le X$ is the largest prime factor of each modulus. Their number is strictly greater than $q/5$, all $m<L$, and $1\le e\le d$.
* Their congruences reduced modulo $m/q$ have a common solution outside every class of smaller largest prime factor.
* Write $h_i$ for the number of members of this family with $e=i$. Then
$$
\prod_{i=1}^d(1-h_i/q)<1-\theta_q,\qquad
\theta_q=\max\{(s-1)/q,1/5,1-(1-50/q)^3\}.
$$
In particular more than $q(1-(1-\theta_q)^{1/d})$ members of the family have the same exact valuation. This guarantees at least 51 of them. Unless some $h_i=q$, the common solution for the reduced congruences can also be chosen outside every retained class at $q$.

For $s\le q\le X$ retain only classes with $m<L$ and $e\le d$ in forming the distortion. Take a single stage at each such prime with multiplier $c_q=1/(1-\theta_q)$. These multipliers are at most $q$. The additional option $(q/(q-50))^3$ is below 8 for $q\ge107$ and below $5/4$ for $q>700$ since $4\cdot701^3<5\cdot651^3$. At $q>X$ distort against every class, with multiplier 2. Use enough digits for the finite system. As in the [earlier localization argument](../branches/tail.md), deduct from the escaping mass the omitted classes in $[s,X]$ and all classes with $q>X$. Hence
$$
\sum_{s\le q\le X}\mathbb E[1_{E_q}g_{c_q}(\alpha_q)]>0,
\qquad g_c(z)=(1-c+cz)_+ ,
$$
where $E_q$ means escape from all classes at smaller primes, including omissions, and $\alpha_q$ is the uniform fraction of the $q$-coordinate covered by retained classes active at the given earlier coordinates. Indeed every remaining point has a first hit among the retained classes in this interval. Conditioning on the earlier coordinates gives the displayed sum as an upper bound on the mass of these points.

Some earlier coordinates in $E_q$ therefore give $\alpha_q>\theta_q$. Take one representative of each maximal active cylinder in the $q$-adic tree and mark these disjoint cylinders as terminal. Keep the tree to depth $d$, including unused branches. Starting at the root, at each step record all terminal children of the current node. Write $h_i$ for their number at depth $i$. Choose uniformly between the other children and continue. If all children are terminal, stop with $h_i=q$ and set later counts to zero.

Under this auxiliary random choice the expectation of $\prod_i(1-h_i/q)$ equals $1-\alpha_q$. Indeed the stopped paths have zero product. Each uncovered leaf has path probability $\prod_i(q-h_i)^{-1}$ and contributes exactly $q^{-d}$ to the expectation. Thus some path has product less than $1-\theta_q$. Select the recorded representatives along this path. Reducing a terminal child's modulus by $q$ gives its parent on this coordinate, so all recorded classes have a common solution after reduction, by completing the path arbitrarily if stopped and using CRT with the earlier coordinates. A path reaching an uncovered leaf avoids all active retained classes at this prime before reduction as well. Finally $1-\prod_i(1-h_i/q)\le\sum_i h_i/q$ gives the required total. If every $h_i$ were at most $q(1-(1-\theta_q)^{1/d})$, their product of complementary fractions would be at least $1-\theta_q$.

## Omitted classes

Let $a_p,b_p$ be the two multipliers of the split prefix, followed by $a_p=c_p$, $b_p=1$ through $X$. Specifying $i$ low digits at $p$ has conditional probability at most $a_p/p$ for $i=1$ and $a_pb_p/p^i$ for $i\ge2$. For the omitted $m\ge L$ multiply the projection bound by $(m/L)^{1/j}\ge1$. Summing over all products of primes at most $X$ bounds the charge by
$$
L^{-1/j}\prod_{p\le X}\left(1+a_pz_p\left(1+\frac{b_pz_p}{1-z_p}\right)\right),
\qquad z_p=p^{1/j-1}.
$$

Let $A(y)$ be the sum of projection bounds over all even numbers supported on primes at most $y$. Its Euler factors are $1_{p\ne2}+a_p(1+b_p/(p-1))/p$. For $s\le q\le700$, the entire charge with $e>d$ is at most
$$
A(q-1)\frac{c_q}{q^d(q-1)}
$$
per prime, by summing first over $e$. Above 700 the multiplier through $X$ is $5/4$. Use $A(X)$ and sum over all integers $q-1\ge700$, giving $5A(X)/(4d\cdot699^d)$ by integration. A modulus counted twice only increases the upper bound.

## The residue test on the omitted classes

Refine both upper bounds by requiring $2\mid m$ and $\gcd(1+m,1155)=1$, necessary because $1+m>11$ is prime. For the Rankin sum retain these requirements while extending over products. For the power sum apply the following factor separately at each prime $q$ and each $e>d$, **before** the integral bound above.

Fix every prime power above 11, including $q^e$ when it is prescribed. Their product is a unit $r$ modulo $1155=3\cdot5\cdot7\cdot11$. At each $p\le11$ the weights for the exponents $0,1,i\ge2$ are
$$
1,\quad a_p x,\quad a_p b_p x^i
$$
respectively. Use $x=p^{1/j-1}$ in the Rankin sum and $x=1/p$ for the power sum. At 2 omit exponent zero from the denominator in the power sum, where $A$ already requires even numbers. Normalize each local list by its sum and take the independent product. The ratio surviving the two requirements is bounded by the maximum over the 480 units $r$ of the probability of
$$
2\mid u,\qquad \gcd(1+ru,1155)=1,\qquad u=\prod_{p\le11}p^{i_p}.
$$
This bound is uniform in the fixed factors and therefore multiplies the full upper bound.

In `wheel` compute numerator weights with upper bounds on $x$ and denominators with lower bounds, using the adjacent integers at scale $10^{30}$ for the root of $p$. Keep exponents below 100 and charge all higher exponents by a geometric series and the union bound. Convolve residues by multiplication with upward rounding. The resulting ratios are below 0.326082 for $j=5$, 0.319602 for $j=6$ and 0.588244 for the power sum.

## The unrestricted stages above $X$

Use the scalar comparison from [the first proof](../PROOF.md) with the split tails just stated and $a_p=2$, $b_p=1$ above $X$. The independent valuation product at $q$ is $T=\prod_{p<q}p^{T_p}$. Write $T=SMH$ using primes through 13, from 17 through 700, and greater than 700, respectively. Let $D=\tau(M)2^{\Omega(H)}$ with $\Omega$ counting prime factors with multiplicity. Conditional on $T$ choose independent uniform divisors $v,w$ of $M,H$ and an exponent $i\ge1$ with mass $(q-1)/q^i$. For a unit $r$ modulo $15015$ let
$$
B_r(S)=\#\{b\mid S: 2\mid b,\ \gcd(1+rb,15015)=1\}.
$$
Every eligible modulus passes this test at $r=vwq^i\bmod15015$. By $\tau(H)\le2^{\Omega(H)}$, counting eligible divisors and applying conditional Jensen bounds the stage charge by $\mathbb E[g_2(DB_r(S)/(q-1))]$.

Use $N=10^{12}$. For $S\le N$, [smooth.cpp](smooth.cpp) computes the functions
$$
F_r(t)=\sum_{u\le N}\Pr(S=u)(B_r(u)-t)_+
$$
at integer thresholds using upward point masses at scale $10^{18}$. Even states are enumerated by prime powers. The counts come from prefix sums in six directions, from $u/p$ into $u$ whenever $2p\mid u$. The raw even divisor count is at most 3600 on the 100907 retained even states. Each suffix sum therefore gives the entire function on integer arguments. For $p=11,13$ use $a_p,b_p$ from the split profile. The point probabilities are $1-a_p/p$ at zero, $a_p(p-b_p)/p^2$ at one and $a_pb_p(p-1)/p^{k+1}$ at $k\ge2$.

Since $r$ is independent of $S$, the maximum over $r$ is taken after integrating over $S$. This maximum is convex. If $F$ denotes the rounded maximum its piecewise linear interpolation is
$$
\sum_{j=1}^{3600}w_j(j-t)_+,\qquad
w_j=F(j-1)-2F(j)+F(j+1)\ge0,
$$
an upper bound for all real $t\ge0$. At $t=(q-1)/(2D)$ it suffices to insert first-moment weight $jw_j$ at $j$, as in [the phase calculation](../reduction/tail/phase.md).

For $S>N$ use the raw number of even divisors $R=T_2\prod_{3\le p\le13}(T_p+1)$. Preserve its distribution over bins. Start with first-moment weights for all $R$ by independence. For a factor $k>0$ add $\lceil64\log_2 k\rceil$ to the bin number, and multiply the weight by $k$ times the point probability. Cap the bin number at 2048, the overflow bin. Subtract lower first-moment weights for each retained $S$ in exactly the bin where its raw contribution was inserted. Thus no $S>N$ is subtracted. Only after this subtraction insert the weights $jw_j$ above. Multiply by $\tau(M)$ using the same bin rule. Through 13 retain exponents below $h=61$, and above 13 through 700 use $h=21$. Larger exponents contribute to overflow using a first-moment factor at most $(h+2)a_pb_p/p^h$, by the geometric series. The retained $S$ all have exponents below 61.

Use the [block convolution](../reduction/pairs/joint/README.md) for primes above 700 through $N$. In a block with least integer $n$ and $t$ primes of common multiplier $a$, use $t$ independent valuations with tails $a/n^i$, including the whole block before charging any of its primes. This dominates the valuations at every stage in it. The upper weights for $2^{\Omega(H)}$ are grouped by $\Omega(H)$ clipped at 36. For each of the $t$ primes in a block above $X$, combine the two tables by multiplying the first-moment weights by
$$
\left(\frac2{n-1}-\frac1{2^k x}\right)_+ ,
$$
where $x$ is the upward representative of the first bin, $k$ the second bin and either overflow discards the subtraction. This function increases in both representatives. The [suffix sums](../reduction/tail/finite.md) round down the reciprocal-weight sum used in the subtraction.

## Counting primes and controlling the infinite remainder

Use a direct sieve to $10^6$ followed by [quotients.cpp](quotients.cpp). Its two tables compute the number of primes through every $x\le10^6$ and every $x=\lfloor N/i\rfloor$, $1\le i\le10^6$, respectively. Start at $C(x)=x-1$. Before sieving by $p$ the entries count the smaller primes already processed and the integers at least two with no smaller prime divisor. A prime is detected by $C(p)>C(p-1)$. In decreasing order of $x\ge p^2$ subtract $C(\lfloor x/p\rfloor)-C(p-1)$, removing the composites with least prime factor $p$ exactly once. The smaller argument is already in one of the tables because $\lfloor\lfloor N/i\rfloor/p\rfloor=\lfloor N/(ip)\rfloor$. The tables agree at $10^6$. Taking differences gives exact block counts. Split at $X$. For the omitted-class products in each block the least integer gives an upper bound for each local factor.

Use the third moment $E$ of the raw number of even divisors through 700 multiplied by the third moment of $2^{\Omega}$ for primes above 700 through $N$. The factors through 700 are [those of the split calculation](../branches/tail.md). Each prime in a later block contributes at most $1+7a/(n-8)$. For $x=N2^k$, the interval $(x,2x]$ has at most $2x/39$ primes by the central binomial coefficient bound since $x>2^{39}$. Each contributes at most $1+14.02/x$. The block growth is at most $G=21/10$ since $\exp(28.04/39)\le(1-28.04/3900)^{-100}<G$. Using $g_2(z)\le(32/27)z^3$ and summing the geometric series bounds the remaining cost by
$$
\frac{2(32/27)EG}{39N^2(1-G/4)}.
$$

## Verification

Run the following command at the repository root.

    python3 -B -m dozen.middle --direct

The optional check compares every quotient count through $10^7$ against a direct sieve. To compute a single row append the five integers $P,X,l,j,d$ in order. All products and convolutions after the phase table round upwards at scale $10^{30}$ except the explicit lower subtractions. Roots are checked by integer powers. The four costs are for $X<q\le N$, $q>N$, $m\ge L$ and $e>d$ respectively, with the last two restricted to the intermediate range. The last column rounds their sum up in units of $10^{-15}$. Each row requires its own prefix bound. The exterior charges alone do not control the remaining intermediate hits.
