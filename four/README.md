# A factor of 30 or four primes above 7

Every finite cover by distinct moduli $m=p-1$, with $p\ge5$ prime, has at least **30** moduli with largest prime divisor $q\ge31$ for which either

* $k\ge4$, or
* $k=3$ and $30\mid m$,

where $k$ counts distinct prime divisors above 7. Call these moduli exceptional. This leaves open the case in which every modulus has at most three such prime divisors.

## Measure and stages

Suppose there are at most 29 exceptional moduli. Omit only these moduli in constructing the distortion measure. Use the normalization, weighted alternatives and first six stages $11,13,17,19,23,29$ of [the weighted row search](../adaptive/README.md). Through 7 the coordinates are uniform. For $q\ge31$ take first-digit multipliers $100a_q=194,212,230,239,230,200,300$ on successive intervals with inclusive upper endpoints $31,41,53,89,127,1301,\infty$. Use $b_q=a_q$ through 53 in this range and $b_q=1$ above 53. Split the first digit off through 53, then use an unsplit stage.

At $31\le q\le1301$ use the [pair average](../sparse/README.md) with one change to the list. For a product of two power tags from different primes above 7, a cofactor $d$ from the even 7-smooth divisors is allowed only if $15\nmid d$. This implements exactly the nonexceptional restriction. Keep unrestricted even smooth divisors with zero or one tag. As before, retain the smooth product $n\le10^9$, powers through $10^6$ and at most 24 active tags.

The pair's argument in Jensen's inequality, when $s\ge2$ tags are active, is
$$
 z_1+\frac{s}{2}(z_i+z_j)+\binom{s}{2}z_{ij},
$$
where $z_{ij}=0$ for tags of the same prime. Each $z$ sums eligible weights over the corresponding smooth divisors, with the exponent blocks of the pair average. A uniform pair gives the full retained sum in expectation. Evaluate the hinge before averaging. A prescribed pair requires lower bounds on the corresponding valuations. At the same prime impose only the larger exponent. The joint probabilities of these conditions and count $s$ are coefficients of the product of truncated local laws, without normalization. The program combines prefix, middle and suffix products, rounding coefficients upwards at scale $10^{15}$. All products are of nonnegative coefficients. It sums the positive suffix with a common rounded mass as in the pair proof.

For $q\le53$ retain the tests of the pair calculation with the Fermat bound raised to $5\cdot10^{11}$. Use these tests also for zero and one tag throughout. For pairs from $q=59$ onward, keep every $e\ge2$. At $e=1$ use bit masks excluding $1+dijq$ divisible by an odd prime through 503. The candidate exceeds 503. For each sieve prime $r$ the mask of residue $u$ removes precisely those $d$ with $ud\equiv-1\pmod r$. Apply the previous compositeness tests as well when $dijq$ is at most $5\cdot10^{11}$, $10^{10}$ or $49999999$ according as $q<127$, $127\le q<233$ or $q\ge233$. Leave every undecided candidate.

For $q>929$ screen only pairs with both tags through $10^4$. At each $s$, the number of pairs touching a larger retained tag is at most $s-1$ times the number of these tags. Sum the joint probabilities for each such tag and $s$ and multiply by $s-1$. Use this mass in the same pair average, keeping $z_1$ and replacing each individual or product weight by the following uniform bound. For fixed odd part and exponent of $q$, if $3\nmid d$, at most one member of each successive pair of powers of 2 yields a prime, by reduction modulo 3. Count only odd 2-adic exponents in this case, and all exponents if $3\mid d$. Retain $15\nmid d$ in the two-tag bound. Multiply the resulting divisor count by the full geometric weight. This estimates the true contribution also when discarded candidates would have survived the sieve.

## Omissions and infinite tail

Use the [three truncation errors](../six/README.md) with $H_2(s)=1+s+\binom{s}{2}$ in place of $H_3$, $H_1$ in place of $H_2$ for the companions of a missing tag and $H_2(25)=326$ in the last term. The expected bound on the number of eligible smooth divisors remains $245/144$. Sum only over the stages from 31 through 1301, updating the valuation law starting at 11.

Beyond 1301 use the [modulo 105 tail](../sparse/README.md) with the second score counting even divisors not divisible by 15. Use the unrestricted modulo 3 bound on both scores beyond $10^{14}$. For the geometric remainder from 300000 use $H_2(s)^4\le13000\cdot2^s$. Check through 24 and then use $H_2(s+1)/H_2(s)\le(s+2)/s$ to bound successive ratios. The fourth-moment constant is therefore $13000\cdot415625/4$. The geometric ratio $5/8$ still applies.

## Final comparison

By the [projection estimate](../six/README.md), the first power of a prime above 7 costs a factor $a_p/p$, its second $b_p/p$ and subsequent powers $1/p$, besides division by the 7-smooth part. The largest four first-power factors occur at $11,13,17,19$. For the largest prime $q\ge31$ use $1.94/31$. A second power costs a factor at most $1.58/11$. To list all charges exceeding $10^{-5}$, the verifier excludes by these bounds $k\ge5$, repeated primes above 7, $q\ge281$ using $3/281$, and smooth parts at least 120 for $k=3$ or 12 for $k=4$. Enumerate the remaining prime sets and smooth parts and test primality directly. There are 220 charges above threshold. The 29 largest sum to less than $0.000856278$.

The table contributes $0.024493898003547$, the three errors less than $0.000509333$ and the infinite tail less than $0.000870041$. With the early stages and the 29 charges the raw total is below $1.171741159$. For the survivor discount use only table entries for $31\le q\le397$ and $709\le q\le739$, with sum $0.024174830443457$. Add their shell coefficients to both sets of scalar discounts exactly as in the [layer calculation](../layers/README.md). Discarding all other survivor savings enlarges the bound. The weighted search proves a discount of $0.171750$ with 346393 nodes and 2181 residual forests. The strict comparison contradicts a cover.

From the repository root run

~~~sh
dir=four
work=$(mktemp -d)
c++ -O3 -std=c++17 -ftrapv "$dir/stages.cpp" -o "$work/stages"
"$work/stages" 31 1301 > "$work/table"
cmp "$work/table" "$dir/table"
PYTHONPATH=. python3 -B "$dir/check.py"
~~~

The finite table can also be regenerated over disjoint prime intervals and concatenated in increasing order.
