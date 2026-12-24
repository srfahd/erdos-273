# From escape through 131 to a bounded family of 137

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Implication.** Suppose a finite system of distinct moduli $m=p-1$, $p\ge5$ prime, covers the integers. Assume its escape mass through 131 under the [projected measure](../next/projected.md) extended by $(a_{131},b_{131})=(2.68,2.40)$ is greater than $0.000000281242$.

Then it has a family of at least **137 pairwise disjoint classes** with all of these properties.

* Their common largest prime factor satisfies $137\le q<5\cdot10^{11}$. Every $m<10^{190}$.
* Reducing each modulus to $m/q$ gives classes with a common point avoiding every original class at smaller largest primes.
* The family contains more than $21q/100$ members. All exponents $e=\nu_q(m)$ are one or two, at least 113 equal.
* For the more frequent valuation the lcm of the cofactors $m/q^e$ exceeds 14,414,400.

## Proof of the implication

Use the [two-valuation proof](../next/family.md) with the stated extension to 131, retaining classes below $10^{190}$ for primes from 137 to $X=5\cdot10^{11}$. Put $k_q=112$ except for $k_{139}=113$, $k_{311}=114$, $k_{541}=118$. Use
```math
\theta_q=\max\left(\frac{136}q,1-\frac{(q-k_q)^2}{q^2},\frac{21}{100}\right).
```
Through 1250 take $x_q$ equal to 49, 35, 25, 18, 8 and 2 on intervals starting respectively at 137, 139, 140, 155, 200 and 300. Use $c_q=1/((1-\theta_q)(1-x_q/100))$. From 1251 through $X$ use $127/100$, with $\theta_q=21/100$ there. Above $X$ take 2.

The [calculation](family.py) uses the same Rankin denominator 6 and the same cutoff $10^{12}$ for the third moment bound. The four upper charges in units of $10^{-15}$ are as follows.

| Charge | Upper bound |
|---|---:|
| $X<q\le10^{12}$ | 3,051,182 |
| $q>10^{12}$ | 41,894,839 |
| Omitted moduli at intermediate primes | 35 |
| Excess from valuations above two | 218,837,418 |
| Sum, rounded up once | 263,783,472 |

This is less than 281,242,000 in the same units. Consequently some earlier fibre avoiding all earlier classes has retained coverage of valuation at most two strictly above $\theta_q$.

As in the [preceding argument](../next/family.md#extracting-the-family), let $t$ count the first digits hit at valuation one and $u$ count the largest number of covered second digits on an unused branch, taking zero if $t=q$. The inequality is
```math
(q-t)(q-u)<\min\left(q(q-136),(q-k_q)^2,79q^2/100\right).
```
Thus $t+u>136$, $t+u>21q/100$ and $\max(t,u)>k_q$. Choosing the corresponding representatives gives the claimed family.

If the cofactor lcm for the larger group were at most 14,414,400, it would appear on the [short-period list](../../checks/weights-local.txt), since that group contains at least 113 and more than $q/10$ members. Among primes from 137 onwards only 139, 311 and 541 on the list allow 113 or more of either exponent. The respective maxima are 113, 114 and 118, contradicting the strict bound at these primes.

Run the following command at the repository root to regenerate the list and verify the exterior budget.

    python3 -B -m cut.after.family

The calculation requires a separate [prefix verification](rectangles.md).
