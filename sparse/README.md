# Triple products in shifted-prime covers

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](../README.md)

**Theorem.** Consider any finite cover of the integers by congruences with distinct moduli $m=p-1$, where $p\ge5$ is prime. Put $k=\#\{p>7:p\text{ prime}, p\mid m\}$. At least **154** moduli satisfy $k\ge4$ or both $k=3$ and $3\mid m$. Each has at least five distinct prime factors.

Assume at most 153 exceptions, defined by the preceding condition. Use the proof of [the earlier theorem](../TRIPLES.md) with the measure built without exceptions. Split the first digit as in [the split calculation](../SMOOTH.md) through 53 only. Use $a_p$ given in [stages.cpp](stages.cpp) (the cap divided by 100) and $b_p=a_p$ through 53, then $b_p=1$ above 53. After 709 use $a_p=3$. The law through 7 is uniform. Valuation tails are $a_p/p$ at 1 and $a_p b_p/p^i$ at $i\ge2$.

Use the pair Jensen argument on each split payment and on each unsplit payment. The pair restriction on the even 7-smooth divisor $d$ is now precisely $3\nmid d$. This explicitly retains arbitrary powers of 5 and 7. Above 127 on pairs with modulus at exponent 1 exceeding $10^{10}$ test only divisibility by 3 at exponent 1. For every prime through 709 use the pair calculation, including beyond 151. For $q\le53$ the first calculation keeps only exponent 1. The second starts with $1/(q-1)$ per cofactor and subtracts $q^{1-e}$ for each discarded $e\ge2$. The second payment has prefactor $a_q/q$. Above 53 use a single payment. Fermat's base-two test above the sieve is applied only through $5\cdot10^{10}$. Undecided candidates stay, including all $q^e>10^6$ in the appropriate block. Other primality tests and upward rounding follow the earlier theorem.

To see the pair restriction, exactly two different earlier primes above 7 together with $q$ give $k=3$. The nonexceptional condition then excludes the prime 3 from the smooth part. Products of three or more earlier primes above 7 always give exceptions.

Use the same truncation errors as in TRIPLES.md with these replacements. A single cofactor now costs $t_p=a_p(1+b_p/(p-1))/p$ across the blocks by the Lipschitz bounds. Every omitted pair costs up to the full 7-smooth divisor count times that factor. Thus for $L$ the omitted-tag expectation, charge $t_q(35/16)L(1+\mathbb E S)$. The contribution to $L$ at $p$ is $a_p b_p/(h_p(p-1))$ for $h_p$ the largest retained power. The valuation mean is $t_p$, second binomial moment $a_p b_p/(p-1)^2$, generating function $1+(z-1)a_p(1+b_p z/(p-z))/p$.

Above 709 replace the second modulo-105 score by the maximum count for $3\nmid d$. Beyond the smooth enumeration use the original mod-3 upper bound for both scores and use the same fourth moment $415625/4$ for each. Update the distribution with the preceding generating function. Its numerator over $p-z$ has nonnegative coefficients. The geometric remainder begins at 300000.

The exceptional weight is the old weight using $a_p$, with an additional factor $b_p$ at each repeated prime. Use threshold $1/50000$. Above a million use the five largest ratios $a_p/p$ divided jointly by 2 for $k\ge5$. For three or four factors replace the primes in each multiplier range by the smallest distinct ones and truncate powers at 2. This preserves the numerator and lowers the denominator. Check every possible exponent assignment with denominator at least the maximum of a million and the reduced product times 6 or 2 respectively. The last range has more than five primes through 1000.

Use the survivor savings through 409 only and add the forest bonus of [the split calculation](../SMOOTH.md). Let $w_m(U)$ include the greatest possible proportion of a class outside the core, as in [the earlier count test](../TRIPLES.md). For $\lambda=1/50000$ put
$$
P_j(U)=j\lambda+\sum_{m\ \mathrm{exceptional}}(w_m(U)-\lambda)_+.
$$
This bounds the total exceptional cost for at most $j$ such classes. The sum after the fixed term needs only the 474 candidates retained by the sieve. Each term is nonincreasing when the core grows. Use the prefix search with $P_{150}$ subtracted from the discount. The [calculation](../checks/sparse.txt) gives raw cost below $1.157821$ and discount net of $P_{150}$ at least $0.157900$. Since $P_{153}=P_{150}+3/50000$, the covered probability for at most 153 exceptions is below
$$
1.157821-0.157900+3/50000=0.999981.
$$
This contradicts a cover.

Run from repository root.

```sh
work=$(mktemp -d)
clang++ -O3 -std=c++17 -ftrapv sparse/stages.cpp -o "$work/stages"
"$work/stages" 0 > "$work/first"
"$work/stages" 1 > "$work/second"
PYTHONPATH=. python3 -B sparse/check.py "$work/first" "$work/second"
```

The finite stage tables are included as [first](first) and [second](second). For a [direct comparison](../checks/sparse-toy.txt) on seven reduced calculations and a second enumeration of the core with the first table, run

    python3 -B sparse/replay.py
    python3 -B -m sparse.independent sparse/first

