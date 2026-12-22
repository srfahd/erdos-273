# Inserting exceptional moduli in increasing smooth part

**Conditional theorem.** Every finite cover in [the problem](README.md) with the prescribed 28 classes contains **at least 1,292,214 distinct exceptional moduli**. Here an exceptional modulus has largest prime divisor at least 101 and at least four distinct prime divisors above 7. Neither the size of the moduli nor the number of their prime factors is bounded in the hypothesis. This leaves the existence question open.

## Choosing the list for distortion

Write each exceptional modulus as $m=2hvq^e$, where $q\ge101$ is prime, $e\ge1$, $h$ is 7-smooth and $v$ is supported on at least three different primes in $(7,q)$. Put $c(m)=\prod_{p\mid m}c_p$ with the [same caps as before](README.md#1-uniform-estimate). For a subset $S$ of the actual exceptions, distort against all nonexceptional classes and the classes in $S$. We will give two bounds per exception, both independent of $S$.

* For $m\notin S$ use the [individual charge](README.md#3-individual-charges) $c(m)V_{\gcd(m,1058400)}/m$. It uses only the conditional caps and the unchanged uniform marginal through 7.
* For $m\in S$ bound the increment in the comparison at $q$ using the calculation below. Insert the members of $S$ at that prime in increasing $h$, breaking ties arbitrarily. This order concerns the terms of a function bounding the cost of the whole stage. There is only one distortion at $q$.

Choose $S$ by taking the less expensive alternative separately for every modulus. The [weighted mass calculation through 97](README.md#2-a-cover-with-the-prescribed-classes) is unchanged. For $q>97$ apply the [six-row comparison](../rows/README.md#separate-budgets) as in the [finite calculation](finite.md) to the chosen lists. Enlarge the nonexceptional part to every eligible nonexceptional modulus. For any one list, define
$$
Z(s,y)=\sum_{\substack{2d u q^a\text{ on the list}\\d\mid s,\ u\mid y}}q^{-a},
\qquad F(s,y)=g(Z(s,y)),\qquad g(z)=\frac{(20z-7)_+}{13},
$$
where $d$ is 7-smooth, $u$ supported on $(7,q)$ and $a\ge1$. With the independent valuation products $X,Y$ of that comparison the bound is
$$
\mathbb E[\beta(X) F(3X,Y)+(\alpha(X)-\beta(X))F(X/3^{T_3},Y)].
$$
Write this as $\sum_s \lambda_s\mathbb E F(s,Y)$ by collecting the nonnegative coefficients at each argument $s$. The law of $X$ assigns $8/(35x)$ to each 7-smooth $x$.

The term before inserting any exceptions still costs at most $0.0071942201459625$ summed over $q>97$, by the [previous calculation](README.md#2-a-cover-with-the-prescribed-classes). To see why its scalar bound above 173 applies, write the expression inside the expectation as $\alpha F(X/3^{T_3},Y)$ plus $\beta$ times the nonnegative difference of the two function values. Increase $\alpha$ to $1/2$ and $\beta$ to $1/6$. The expectation becomes exactly $\frac12\mathbb E F(X,Y)$ by conditioning on whether $T_3$ vanishes and using the geometric law. This argument uses only the caps at earlier stages, regardless of earlier insertions. It follows that the exceptions must account for **more than** $0.0071039511246345$.

## Bounding a single increment

For a fixed $m\in S$, only arguments $h\mid s$ and $v\mid Y$ contribute. In that case the increase in $F$ is at most $(20/13)q^{-e}$, and it vanishes unless $20Z(s,Y)>7$ immediately after insertion.

Maximizing over units $b\bmod105$ gives the two counts
$$
\begin{aligned}
B(s)&=\max_b\#\{d\mid s:\gcd(2db+1,105)=1\},\\
L(h)&=\max_b\#\{d\le h:d\text{ is 7-smooth},\ \gcd(2db+1,105)=1\}.
\end{aligned}
$$
Indeed $b=u q^a$ is a unit and a prime $2duq^a+1$ exceeds 7. For each divisor $u$ of $Y$, summing over all $a$ costs at most $B(s)/(q-1)$. If $\omega(u)\ge3$, every term available at this step has $d\le h$, yielding the additional upper bound $L(h)/(q-1)$.

Let $D=\tau(v)$, $A=\Omega(v)$ and $r=\Omega(Y/v)$. The number of divisors of $Y$ is at most $N=D2^r$ by submultiplicativity of $\tau$. The number with at most two different prime divisors is at most
$$
J=\min\{N,1+(A+r)(A+r+1)/2\},
$$
since there are $A+r$ available prime powers and at most $\binom{A+r}{2}$ pairs. Therefore
$$
(q-1)Z(s,Y)\le H(r)=J B(s)+(N-J)\min(B(s),L(h)).
$$
The right side increases weakly with $r$, as is clear after collecting $N$ and $J$ with nonnegative coefficients.

Given $v\mid Y$, each residual exponent at a prime of $v$ has tails $p^{-j}$ for $j>0$, and the other exponents keep their laws. All remain independent. Hence $r$ is stochastically dominated by $R=\Omega(Y')$ for an independent copy $Y'$ of $Y$. Also $\Pr(v\mid Y)=c(v)/v$. The charge for inserting $m$ is consequently bounded by
$$
\frac{c(m)}{m}\cdot 2h\sum_{s:h\mid s}\lambda_s
\Pr\left(20H(R)>7(q-1)\right).
$$
Here $c(q)=20/13$ is already included in $c(m)$. No independence between the activation events of distinct moduli is needed.

## Finite calculation and exterior

Use $M=9\cdot10^9$ and a comparison level $\ell=1.45\cdot10^{-9}$. For $m>M$ use the individual charge. Write $k$ for the number of distinct prime factors above 7. The cap product is at most $C_k=1.61^4(20/13)^{k-4}$ since at most four caps exceed $20/13$. The following upper bounds are all below $\ell$.

* For $k=4,5$ use $C_5/M$.
* For $k=6$, the original weights give $V_{\gcd(2h,1058400)}<0.783$ for $1\le h<60$. Use $0.783 C_6/M$ there. For $h\ge60$ use $C_6/(60\cdot214594094)$ since $m/h\ge2\cdot11\cdot13\cdot17\cdot19\cdot23\cdot101$.
* For $k=7$ and $h\le2$ use $0.346 C_7/M$ by the same weight table. Otherwise use $C_7/(3\cdot6223228726)$, from the preceding product times 29.
* For $k\ge8$ use $C_8/192920090506$, adjoining 31 to the preceding product. Each further distinct prime enlarges the denominator by a larger factor than the numerator.

For $m\le M$, [activation.cpp](activation.cpp) sieves odd numbers $2j+1$ through $M+1$. It enumerates $q\le M/(2\cdot11\cdot13\cdot17)$, then $h,q^e$ and the prime powers in $v$ in increasing order of their primes. The recursion at a prime $p$ stops if even using $p$ for all still needed distinct prime factors would exceed $M$. A modulus is retained precisely when $\omega(v)\ge3$ and $m+1$ is prime.

Compute $B(s)$ by divisor sums in the four smooth directions and $L(h)$ by prefix sums in numerical order, separately for every phase. Retain $3x\le10^{13}$ in forming the $\lambda_s$. Add the full probability of the omitted $x$ to each weighted activation probability, since $\alpha\le1$. For fixed $h,D,A,q$, group the retained weights by $B(s)$ after restricting to $h\mid s$. Find the first $r$ satisfying the strict activation inequality, using 25 if none below 25 does. This gives an upper bound by the corresponding tail probability. The index is nonincreasing as $B(s)$ increases.

To compute the tails $P_j=\Pr(R\ge j)$ for $1\le j\le25$, initially zero, adjoin primes in increasing order after processing their stages. With $c_p=a/b$, set $G_0=p/(p-1)$ and use old tails on the right in
$$
P'_j=\frac{(bp-a)pP_j+a(p-1)G_{j-1}}{bp^2},
\qquad G_j=P_j+G_{j-1}/p .
$$
This is convolution with the exponent law. Expanding $G_{j-1}$ gives the summands for positive exponents below $j$ and the remaining tail $c_p/p^j$.

The scale is $10^{17}$. Round each retained weight upwards and each subtracted probability in the omitted mass downwards. Round up the tails, auxiliary $G$ values, weighted activation probabilities, original weights, cap products and final charges. The smaller of the two bounds for each modulus is still an upper bound by the choice of $S$.

The [output](activation.txt) gives 26,102,458 candidates, of which 1,336,346 have rounded charges above $\ell$. Thus the 1,292,213 largest rounded charges dominate any set of at most that many distinct exceptions, including exterior ones. Their sum is
$$
710395033374227/10^{17}<0.0071039511246345.
$$
This proves the conditional theorem.

## Reproduction

Verify the earlier inputs and stage bounds as in [the previous instructions](README.md#4-verification). Then from the repository root run

~~~sh
work=$(mktemp -d)
for src in cell activation
do
    c++ -std=c++17 -O3 -ftrapv reduction/pairs/$src.cpp -o "$work/$src"
done
"$work/cell" > "$work/weights" 2> "$work/rows"
cat "$work/weights" "$work/rows" | "$work/activation" > "$work/actual"
cmp reduction/pairs/activation.txt "$work/actual"
~~~

An [alternative enumeration](activation_alt.cpp) factors each candidate for the part between 7 and the largest prime using its smallest prime factor. It loops over the largest prime last, with a separate sieve for candidates coprime to 6. The [counts and sum](activation_alt.txt) agree. In the same shell run

~~~sh
c++ -std=c++17 -O3 -ftrapv reduction/pairs/activation_alt.cpp -o "$work/alt"
(cd "$work" && ./alt) 2> "$work/alt.log"
cmp reduction/pairs/activation_alt.txt "$work/alt.log"
~~~
