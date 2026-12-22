# At least 1,564 large moduli in every shifted-prime cover

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](../README.md)

**Theorem.** Suppose finitely many congruence classes with distinct moduli $m=p-1$, $p\ge5$ prime, cover the integers. Then at least **1,564 distinct moduli** satisfy **both** $m>40,000,000$ and $P^+(m)\ge31$, where $P^+$ is the largest prime divisor. There is no assumption on residues.

The argument gives a new way to estimate stages under a size cutoff. It improves [the earlier bound of 651 above four million](../DEGREE.md). It does not settle existence.

## 1. Measure

Put $M=40,000,000$. Call moduli satisfying both conditions exceptional and assume there are at most 1,563. Normalize as in [the first note](../PROOF.md), adding arbitrary missing admissible 7-smooth classes through 10000. Use the full period, omitting only the exceptional moduli when constructing the distortion measure. Take uniform coordinates through 7. At primes 11 through 29 split the first digit as in [the six-row note](../transport/README.md), with exactly its caps

| $p$ | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|
| $100a_p$ |157|162|170|174|191|193|
| $100b_p$ |158|164|157|152|166|193|

Use an unsplit coordinate at every prime $p\ge31$, with $b_p=1$ and $100a_p$ equal to 194, 212, 240, 255, 275, 285 on the successive intervals with inclusive upper endpoints $31,41,53,71,101,\infty$. These bounds apply also to primes absent from the construction. Use the [weighted row search](../adaptive/README.md) with the six early stages above. We will add our bounds to its raw sum and to the scalar survivor discounts for both choices of comparison.

At stage $q\ge31$ put $c=100a_q$ and $L=(q-1)(c-100)$. Use independent valuations with tails $a_p/p$ at 1 and $a_pb_p/p^i$ at $i\ge2$ for $p<q$, with both caps 1 through 7. Let $X$ and $Y$ be their prime power products through 7 and above 7 respectively. We only need $X=2s$, of mass $4/(35s)$ for a 7-smooth $s$. For each exponent $e\ge1$ put
$$
 B_v(s)=\#\{h\mid s: 2hvq^e\le M,\ 2hvq^e+1\text{ prime}\},
 \qquad D_e(s,Y)=\sum_{v\mid Y}B_v(s).
$$
By [scalar compression](../PROOF.md) with the split caps, the cost is bounded by the expectation of the survivor fraction $u_{\gcd(2s,5040)}$ times
$$
 g_{a_q}\left(\sum_{e\ge1} q^{-e} D_e(s,Y)\right)
 \le \sum_{e\ge1}\frac{(cD_e(s,Y)-L)_+}{100q^e},\qquad
 g_a(z)=(1-a+az)_+ .
$$
This is Jensen with weights $(q-1)q^{-e}$. For a weighted row test we can drop the weights on these positive charges. The survivor fraction still applies since we keep the core prefix fixed.

For $q>6500$, $cM/(2q)\le L$, so every term vanishes. The sieve in [layers.cpp](layers.cpp) covers all integers through $M+1$ since $6500^2>M+1$. We can skip an exponent whenever $c$ times even the number of primes $2iq^e+1$ with $2iq^e\le M$ does not exceed $L$.

## 2. Paying for layers of divisors

Fix $s,e$ and $r=\Omega(Y)$, counting with multiplicity. For each $j$ and integer $b\ge1$ put
$$
 N_{jb}=\#\{v\mid Y:\omega(v)=j,\ B_v(s)\ge b\},\qquad C_j=\binom rj.
$$
Here $\omega$ counts distinct primes. Tag the $r$ prime copies by the successive positive exponents up to each actual valuation. Each divisor with $j$ distinct primes selects a different set of $j$ tags, so $N_{jb}\le C_j$. Also $\sum_{j,b}N_{jb}=D_e$.

For any $0\le t_{jb}\le c$ with $\sum C_jt_{jb}\le L$,
$$
 (cD_e-L)_+\le \sum_{j,b}(c-t_{jb})N_{jb}.
$$
Indeed the right side is nonnegative, and the amount removed is at most $L$ in each state. For any event $E$ in the $Y$ variable we can bound the expectation restricted to $E$ and $\Omega(Y)=r$ by using upper estimates for
$$
 W_{jb}=\sum_{\omega(v)=j,\ B_v(s)\ge b}\Pr(v\mid Y,\ E,\ \Omega(Y)=r).
$$
Here $v\mid Y$ denotes divisibility and the probability is **joint**, with no division by the mass of the event. The coefficients $c-t_{jb}$ are nonnegative. Process the layers in decreasing order of the upper estimate divided by $C_j$, omitting $j>r$. Give each the largest feasible $t_{jb}$ until the budget runs out. Within a group the weights decrease in $b$, so only the next layer is needed. A last partial layer removes a fraction of its weight, rounded down. If $c\sum_j C_j\max_v B_v(s)\le L$, with the maximum taken in each group, the bound is zero.

This is why counting the divisors that can occur together helps. A single fixed budget works for every $Y$ in the event, even when the favorable divisors vary with $Y$.

## 3. Evaluating the bound

Use $r<20$. The cost discarded from all exponents of a stage together is at most
$$
 \frac{35a_q}{16(q-1)}
 \left(\prod_{7<p<q}\left(1+\frac{a_p}{p}\left(1+\frac{b_p}{p-1}\right)\right)
 -\sum_{r<20}[z^r]\prod_{7<p<q}\sum_{d\ge0}(d+1)\Pr(T_p=d)z^d\right).
$$
Indeed $D_e\le\tau(s)\tau(Y)$ with $\tau$ the number of divisors, the mean number of even divisors of $X$ is $35/16$, and the difference in parentheses is $\mathbb E[\tau(Y)1_{\Omega(Y)\ge20}]$. The program takes the first term upwards and the coefficients downwards. No shell discount is taken on this error.

For each remaining exponent put $H=\lfloor M/(2q^e)\rfloor$. Truncate each valuation in $s$ at $\lfloor\log_p H\rfloor$ for $p=2,3,5,7$. At a saturated coordinate multiply the point mass by $p/(p-1)$. This is exact because every possible $h$ is at most $H$, and $H\ge9$ in the calculation, so $\gcd(2s,5040)$ also stays fixed. The grid uses a mixed-radix index. For a fixed $v$ mark the allowed $h$ in this grid and sum along each full axis in increasing order. The resulting integer array is $B_v$.

Enumerate every $v\le H$ supported on primes strictly between 7 and $q$ by adjoining prime powers in increasing order of their primes. For a fixed $v$ the joint weights before any restriction to $E$ are the coefficients through degree 19 of
$$
 \prod_{7<p<q}\sum_{d\ge\nu_p(v)}\Pr(T_p=d)z^d .
$$
The program uses prefix and suffix products, grouping equal divisibility count arrays with the same $j$.

For truncated $s\le30000$ take out the points $Y=y$ through $10^8$ for $31\le q\le73$, through $25\cdot10^6$ for $73<q\le149$, and through $5\cdot10^6$ for $149<q\le229$. Otherwise take out no points. All points so removed have $\Omega(y)<20$. Use the actual positive part there, with an upper estimate of each point mass. In the remaining event $E$ subtract **lower** estimates of $\Pr(Y=y)$ from the joint weights for each $v\mid y$ at $r=\Omega(y)$. The same list of prime-step edges computes both operations. Forward in increasing prime powers it sums over divisors for $D_e$. In reverse, from multiples downwards, it sums point masses over multiples of $v$.

All probability and mass bounds in this calculation are integers in units of $10^{-16}$. The single-prime masses are obtained by multiplying the successive tail ratios and then the complement of the next ratio, rounding outwards. For the point bounds start from all valuations zero. When replacing zero at one prime by $d$, multiply by the ratio of the two masses with numerator rounded up and denominator down for an upper bound, and vice versa for a lower bound. Products of polynomials use only nonnegative terms. Checks on narrowing conversions and signed overflow traps are enabled. The [stage table](table) records $q$, the error and then pairs of shell and cost.

## 4. Exceptions and conclusion

Successive conditional caps bound the mass of an exceptional congruence by
$$
 \frac1m\prod_{\substack{p\mid m\\ p>7}}a_p
 \prod_{\substack{p^2\mid m\\11\le p\le29}}b_p.
$$
In [check.py](check.py), fix $\theta=70/10^8$. For an exceptional modulus write $y/d$ for the numerator product and form $x$ starting from 2 and multiplying by one $p$ for every factor $a_p$ or $b_p$ appearing in that product. Thus $x\mid m$. Enumerate the primes between 11 and 997 in increasing order. Take zero or one copy at each prime, also permitting two copies through 29. Use one generic copy of 1009 per distinct prime above 997, with multiplier 2.85. For these generic copies the resulting $x$ need only satisfy $x\le m$.

The maximum possible charge at this node is bounded by $y/(d\max(x,M))$. If this is at most $\theta$ and $x\ge M$, all further extensions decrease the bound. The verifier checks that every node with generic copies has bound at most $\theta$, continuing through the first such $x\ge M$. For every remaining node above threshold, list the multiples $m$ of $x$ satisfying $m>M$, $y/(dm)>\theta$ and $m+1$ prime. For each distinct $m$ keep the largest positive excess $y/(dm)-\theta$ in this list. This covers the actual numerator of every exceptional modulus that could require an excess. Extra representations can only enlarge the bound.

There are 1,517 positive excesses, with sum below $0.000119591$. Since the moduli are distinct, we can charge 1,563 times $\theta$ plus that sum.

The sum charged before discounts for all stages through 29 is below $1.145011610087$. The shell table contributes $0.0255192407249749$, the discarded tail $0.0000051074464862$. With 1,563 individual charges included the total is **less than 1.171749650**. Add each shell charge divided by its shell size to both early discount coefficients, rounding down to the grid of the weighted search. On a given prefix a charge $w$ multiplied by the surviving fraction can use an upper estimate $w'$ on both sides of this calculation, since that fraction is nonnegative.

The [search](../checks/layers.txt) with threshold $0.171750$ covers every normalized prefix. There are 268,082 nodes, 222,223 row evaluations and 1,468 forest checks. The strict slack proves positive surviving mass in each case, possibly using different row weights. This contradicts the assumed cover.

## Reproduction

Run at the repository root with assertions enabled.

~~~sh
work=$(mktemp -d)
c++ -O3 -std=c++17 -ftrapv layers/layers.cpp -o "$work/layers"
"$work/layers" 31 6500 > "$work/table"
cmp "$work/table" layers/table
python3 -B -m layers.check
~~~


The last command also runs the [second implementation](../adaptive/README.md) for the early payments, core search and forests. The printed raw sum minus threshold is a comparison for the weighted tests.

## Independent checks

Run `python3 -B -m layers.direct` at the repository root. This checks which primes have active exponents, all 286 tail charges by exact polynomial products, and 30 individual shell costs for $q=31,43,59$, including saturated valuations. It computes the divisors of each retained point directly. The [log](../checks/layers-direct.txt) gives the surpluses in units of $10^{-16}$.

A different check for the excesses uses [a direct sieve](sieve.cpp). For every local multiplier $A$ in the numerator product one has $A^4\le(95/100)^4p$ at its prime $p$, by checking each interval at the smallest possible prime. An excess requires at least four multipliers since $2.85^3<\theta M$. Thus for any such modulus
$$
 \theta^4m^4 < (y/d)^4 \le (95/100)^{16}m/2,
$$
so $m<10^8$. The program enumerates the 3,327,801 primes $m+1$ for $M<m\le10^8$, factors each $m/2$ by its smallest prime factor, and compares all positive excesses one by one as fractions against the product search.

## Limit of this certificate

For a diagnostic the direct sieve also keeps charges down to $65/10^8$ in that finite interval. It finds 1,564 distinct admissible candidates with $P^+(m)\ge31$ whose **individual upper bounds** sum to more than $0.00121431644$. The early raw sum exceeds $1.145011610086$. Adding the same shell and error totals to these two lower bounds on the **formula** exceeds $1.17175027$. Thus even summing those charges individually would overrun the particular threshold $1.171750$. This is a limitation of that budget. It says nothing about whether those candidates can participate in a cover or about their actual union probabilities.
