# From escape through 131 to a bounded family of 137

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Implication.** Suppose a finite system of distinct moduli $m=p-1$, $p\ge5$ prime, covers the integers. Assume its escape mass through 131 under the [projected measure](../next/projected.md) extended by $(a_{131},b_{131})=(2.68,2.40)$ is greater than $0.000161060055$.

Then it has a family of at least **137 pairwise disjoint classes** with all of these properties.

* Their common largest prime factor satisfies $137\le q<5\cdot10^{11}$. Every $m<10^{148}$.
* Reducing each modulus to $m/q$ gives classes with a common point avoiding every original class at smaller largest primes.
* The family contains more than $21q/100$ members. All exponents $e=\nu_q(m)$ are one or two, at least **134** equal.
* Either **137** or more share an exponent, or there are at least **122** of each exponent and at least **258** altogether.
* For the more frequent valuation the lcm of the cofactors $m/q^e$ exceeds **14,414,400**. If neither group reaches 137, this holds for both groups.

## Proof of the implication

Use the [two-valuation proof](../next/family.md) with the stated extension to 131, retaining classes below $10^{148}$ for primes from 137 to $X=5\cdot10^{11}$. Use
```math
\theta_q=\max\left(1-\frac{(q-133)^2}{q^2},\frac{21}{100}\right).
```
Through 1250 take $x_q$ equal to 38, 28, 20, 16, 8 and 2 on intervals starting respectively at 137, 139, 140, 155, 200 and 300. Use $c_q=1/((1-\theta_q)(1-x_q/100))$. From 1251 through $X$ use $127/100$, with $\theta_q=21/100$ there. Above $X$ take 2.

The [calculation](family.py) uses the same Rankin denominator 6 and the same cutoff $10^{12}$ for the third moment bound. The four upper charges in units of $10^{-15}$ are as follows.

| Charge | Upper bound |
|---|---:|
| $X<q\le10^{12}$ | 2,152,334,523 |
| $q>10^{12}$ | 35,097,331,767 |
| Omitted moduli at intermediate primes | 12,762,491,189 |
| Excess from valuations above two | 110,449,159,080 |
| Sum, rounded up once | 160,461,316,557 |

This is less than 161,060,055,000 in the same units. Consequently some earlier fibre avoiding all earlier classes has retained coverage of valuation at most two strictly above $\theta_q$.

As in the [preceding argument](../next/family.md#extracting-the-family), let $t$ count the first digits hit at valuation one and $u$ count the largest number of covered second digits on an unused branch, taking zero if $t=q$. The inequality is
```math
(q-t)(q-u)<\min\left((q-133)^2,79q^2/100\right).
```
Thus $t+u>21q/100$ and $\max(t,u)\ge134$. If both groups have size at most 136 put $v=q-136$, $a=136-t$ and $b=136-u$. The first bound gives
```math
v(a+b)+ab<6v+9.
```
Since $v\ge1$, this implies $a+b\le14$, proving the group and total bounds. For $q\ge149$ we have $v\ge13$, so $a+b\le6$ and both groups have at least 130 members.

The more frequent exponent occurs more than $q/10$ times. When neither group reaches 137, $21q/100< t+u\le272$ implies $q<1296$. Each group then exceeds $q/10$ by the bounds just proved, using 122 below 149 and 130 otherwise. Every group so considered has at least 122 members. By [enumeration](../../weights/README.md#4-the-intermediate-primes-and-a-common-period), a cofactor lcm of at most 14,414,400 would put the group on the [short-period list](../../checks/weights-local.txt), which allows at most 118 members for primes from 137 onwards.

## A group with the same exponent

At this same $q$ we can also use a different reduction. Let $n_2$ count **all** covered second digits on all branches left by the first digits. Keep a single valuation, choosing the larger of $t$ and $n_2$ and taking one class per distinct residue modulo $q^e$ at that valuation. These classes are disjoint. They agree after removing **the full power** $q^e$ because their earlier coordinates were active at the same point. For $e=2$ this gives agreement modulo $m/q^2$, which is weaker than agreement modulo $m/q$. The size cutoffs and avoidance of earlier classes are unchanged.

The selected group has at least **137** members with only one possible exception. Indeed
```math
tq+n_2>q^2-(q-133)^2=266q-17689.
```
If $t\le136$ and $q\ge139$, then $n_2>130q-17689\ge381$. If $q=137$ and $t\le135$ then $n_2>258$. This leaves only
```math
q=137,\qquad t=136,\qquad 122\le n_2\le136.
```
Here the 136 first digits and all the $n_2$ second digits on the sole unused branch already give the family in the theorem, with agreement modulo $m/q$.

In all cases the selected group has at least $\lfloor21q/100\rfloor$ members. Otherwise $t$ would be at most $\lfloor21q/100\rfloor-1$ and $n_2<q$, contradicting $t+n_2/q>21q/100$. Thus the same short-period exclusion applies to the selected group.

## Replay

Run the following command at the repository root to regenerate the list and verify the exterior budget.

    python3 -B -m cut.after.family

The calculation requires a separate [prefix verification](rectangles.md) and [divisor correction](extra.md).
