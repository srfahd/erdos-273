# Separating the families

Use the [106-member bound](centres.md) and its notation, always taking exactly $n=K_q$ representatives. Among the families with $D>14\,414\,400$ there exist **at least 760** such that for any two, each contains at least eleven original classes absent from the other. The total number of distinct representatives in each family can exceed 106 when $q$ is large. We allow reuse of the other classes.

## The cost of almost agreeing

Fix one family $F$ of $n$ representatives and a point $a$ common to the reduced congruences. We bound the probability, under the one-level measure with $k=105$, that a random point $y$ satisfies at least $n-10$ of these reduced congruences. All cofactors $f$ are distinct even integers with $P^+(f)<q$.

Let $E$ be the lcm of all prime powers dividing at least eleven of the $f$. It is even. The event requires $y\equiv a\bmod E$. Let $h$ count the $f$ that do not divide $E$, so $h\ge n-X_q(E)$. Each such $f$ needs at least one additional condition
$$
y\equiv a\bmod p^{1+\nu_p(E)},\qquad \nu_p(f)>\nu_p(E).
$$
Assign each of these $f$ to just one such prime. Each prime receives at most ten assignments.

Suppose $h\ge10j$ for some $1\le j\le12$. Retain exactly $10j$ assignments. Order them by the assigned prime so that each prime occupies a contiguous block of at most ten places. Arrange the list in $j$ rows of ten. Each column contains $j$ distinct primes. Call a position successful when its assigned additional condition holds. For a column with $b$ failures, the number of subsets of $j-1$ successful positions is at least $2-b$ for $j\ge2$. Indeed it equals $j$ if $b=0$, one if $b=1$ and zero otherwise. On the event in question there are at most ten failures in the whole array. Thus **the average of these subset counts over the columns is at least one**.

Write $\lambda_p=\max(a_p,b_p)/p$ with the [projection multipliers](centres.md). For any subset of a column, the probability of agreement modulo $E$ and all the additional matches is at most
$$
\rho(E)\prod_{p\ \mathrm{in\ the\ subset}}\lambda_p.
$$
This is the projection bound for one simultaneous congruence, since each prime is used at most once in the column. Take expectations of the average above, multiplied by the indicator of agreement modulo $E$. Each column sum is largest for the $j$ largest probabilities. Thus our event costs at most
$$
\rho(E)L_j,\qquad
L_j=\sum_{i=1}^j\prod_{1\le t\le j,\ t\ne i}\lambda_{(t)},
$$
with probabilities in decreasing order. Use $L_0=L_1=1$. The first twelve probabilities occur below 3000 since all later bounds are $2/p$.

We may also use $10(j-1)+r$ assignments for $3\le j\le12$ and $1\le r\le10$. Fill the array in row order, leaving the last row incomplete if necessary. There are $r$ columns of length $j$ and $10-r$ of length $j-1$, all of length at least two. Count successful subsets one shorter than their own column. The same proof gives the factor
$$
(rL_j+(10-r)L_{j-1})/10 .
$$

## Exceptional periods and selection

Take $B=2\,700\,000$. For $\rho(E)\le1/B$ agreement on $E$ already suffices for an upper bound $1/B$ on the event. Otherwise $v=\tau(E/2)$ satisfies $v^3<26 B<413^3$. For $h\ge120$ the column bound always suffices since $L_{12}<3\cdot10^{-9}$. When $h<120$,
$$
P^+(E)<q<5n<5(v+120)<3000.
$$
Use the [same enumeration](centres.cpp) with `-DPACKING`, now retaining even periods whose rounded cost $T\le10^4 B$. Set $L_j^*=\lceil10^{12}L_j\rceil/10^{12}$. Choose an assignment count $H_E$ giving a bound at most $1/B$ with $\rho(E)$ replaced by $10^4/T$. Take ten times the first $j$ with $10^4 L_j^*/T\le1/B$. If $j\ge3$, shorten the last row as far as the displayed mixed bound with $L^*$ permits.

If $h<H_E$, at least $k=n-H_E+1$ original cofactors divide $E$. Hence $n\le v+H_E-1$. Test only periods with $v+H_E-1\ge106$ and $P^+(E)<5(v+H_E-1)$. There are 291,621 candidates with $v\le336$. The same trial division as before leaves 43 pairs with $X_q(E)\ge k$. For any fixed such pair, two exceptional families share at least $2k-X_q(E)$ of the moduli with cofactors dividing $E$. Applying the [multiplicity argument](centres.md) with $k$ in place of $K_q$ bounds the number of possible residues $a\bmod E$ by $C\le2$. Thus the union of **all** exceptional events costs at most the sum of $10^4 C/T$ over the 43 pairs, rounded up to $0.000025798504232$.

Among the original families with $D>14\,414\,400$ choose a maximal subcollection with the required pairwise differences. Each unselected family shares all but at most ten classes with some selected family. Indeed the primes must agree for any nonempty intersection, and the sizes at a given prime are equal. Every point assigned to the unselected family therefore agrees with at least $n-10$ reduced congruences of that selected family. This bounds the mass of points assigned to **any** of the large-period families by the exceptional payment plus $1/B$ times the number selected. Using the small-period estimate as well, the number selected exceeds
$$
B(0.000391614828-0.000079232326405-0.000005396566398-0.000025798504232)>759.
$$
This proves the claim.
