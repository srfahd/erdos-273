# Coupling the six-row estimate with the pair calculation

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](../README.md)

**Theorem.** In any finite cover of the integers by distinct moduli $m=p-1$, with $p\ge5$ prime, at least **301** moduli satisfy both of the following conditions.

* The largest prime factor $q$ of $m$ is at least 31.
* Writing $k=\#\{\ell>7:\ell\text{ prime},\ \ell\mid m\}$, either $k\ge4$, or $k=3$ and $3\mid m$.

There is no hypothesis on residues. This strengthens the count in the [pair calculation](README.md), which we use together with the [six-row policy](../transport/README.md).

## One measure, two estimates

Call only the moduli satisfying both conditions exceptional. Assume there are at most 300. Use the same core, normal forms and measure construction as in the pair calculation, now omitting **only these exceptions** from the measure. Through 7 the coordinates are uniform. Use exactly the multipliers of the pair calculation throughout, including its split of the first digit through 53. In particular at the six primes $11,13,17,19,23,29$ the two multipliers are equal at each prime, taking the successive values $1.57,1.62,1.70,1.74,1.91,1.91$.

For $11\le q\le29$ allow every admissible modulus at that stage. Apply the six-row policy to the first-digit payment. Keep the alternative of a scalar survivor discount on both payments as in the six-row proof. The two comparisons may be chosen at each core placement. The argument for the policy uses only the prescribed caps and the 7-smooth uniform coordinates. Its computation and the bound on integer rounding errors hold with these multipliers as well.

For $31\le q\le709$ every modulus used to distort at this stage satisfies the pair restriction. Hence the pair calculation applies. In particular a pair can use powers of 5 and 7 but no factor of 3. At $q>709$ use its entire tail calculation. Retain the full set of truncation errors for the pair method, even those for the six primes already handled separately. This only increases the estimate.

## Combining the tables

[The verifier](coupled.py) creates temporary copies of the C++ sources, checking the number of replacements. It reruns the first pair table through 29 and subtracts it from the table through 409. This subtraction cancels **identical rounded integers**, since each stage rounds before the sums across primes. Thus for each shell $g\mid5040$ the difference $W_g$ is exactly the sum of the upward rounded contributions from 31 through 409. Use $\sum_g W_g$ in the raw bound. For the discount add $W_g$ divided by the shell size, rounded down in units of $1/H$ from the six-row calculation, to **both** sets of scalar discount coefficients. This gives credit for omitted covered points in each shell. The payments above 409 are included without a survival discount.

For the exceptional penalty use $\lambda=1/50000$ as in the pair proof. Add $300\lambda$ and the sum of positive excesses over $\lambda$ among exceptional candidates through a million. Here the candidates must have a prime factor at least 31, tested by stripping all prime factors through 29. The bound outside the enumeration is unchanged. For each divisor of the core period round its group of positive excesses up in units of $1/H$. The resulting penalty decreases when the core union grows. Thus at every prefix in the six-row search, add the current penalty to the required discount before pruning. Use the same forest bound at the residual leaves.

The combined raw cost is below $1.161758$. The search verifies a discount, net of the exceptional penalty, of at least $0.161758$. This bounds the covered probability strictly below one, giving the contradiction.

Run the following command at the repository root using the two tables regenerated as in the [pair calculation](README.md), or their provided copies.

```sh
PYTHONPATH=. python3 -B sparse/coupled.py sparse/first sparse/second
```

The [run](../checks/coupled.txt) used 341415 search nodes, 269576 six-row evaluations and 8839 forest checks. The least surplus over the required discount among the forest checks was $1975279024423/1778112000000000$. The final upper bound is below $0.999999097$.
