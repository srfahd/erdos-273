# Locating a family of at least 131 classes

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Suppose there is a finite cover with distinct moduli $m=p-1$, $p\ge5$ prime. Write $q=P^+(m)$ and $e=\nu_q(m)$.

**Theorem.** There is a family of at least **131** pairwise disjoint classes with the following properties.

* The same prime $131\le q\le 5\cdot10^{11}$ occurs throughout, and every $m<10^{160}$.
* Reducing each modulus to $m/q$ gives a common point avoiding every original class with smaller largest prime factor.
* The family contains more than $21q/100$ members. Each has $e=1$ or $2$, and at least **127** share the same $e$.
* Either at least **131** share the same $e$, or both groups have size at least **109** and together at least **239**. In the latter alternative with neither group reaching 131, for $q\ge137$ the bounds improve to **120** each and **250** together.
* The least common multiple of the cofactors $m/q^e$ for the more frequent exponent exceeds **14,414,400**.

The upper bound on $q$ is automatically strict since the endpoint is composite. This is separate from the [private-point conclusion](projected.md), which has no upper cutoffs and guarantees at least $q$ with a common valuation, possibly for a different prime.

## A positive mass of first hits

Use the [projected prefix](projected.md) through 127 with $t=0.185235$. Its escape mass exceeds $0.000054556525$. Retain the classes with $131\le q\le X=5\cdot10^{11}$ and $m<10^{160}$ at these stages. Set
```math
\theta_q=\max\left(1-\frac{(q-126)^2}{q^2},\frac{21}{100}\right).
```

At $q=131$ replace this by the slightly larger $\theta_{131}=1-23/131^2$.
Through 1250 set $x_q$ to 38, 28, 16, 8, 2 on successive intervals beginning at 131, 137, 140, 200, 300. Use $c_q=1/((1-\theta_q)(1-x_q/100))$. From 1251 through $X$ take $c_q=127/100$. Here $\theta_q=21/100$, since the other term is decreasing and already smaller at 1251. On the whole intermediate range $\delta_q=1-1/c_q-\theta_q>0$. Above $X$ use $c_q=2$ on all classes.

Use the [first-hit estimate](../README.md#2-simultaneous-accounting-above-113) with the new prefix and these multipliers. On an earlier fibre let $\alpha$ be the fraction hit by retained classes of valuation at most two, and $\beta$ the sum of $q^{-e}$ over active retained classes with $e>2$. When $\alpha\le\theta_q$ the conditional mass of retained hits is at most
```math
(1-c_q+c_q(\alpha+\beta))_+\le c_q(\beta-\delta_q)_+.
```
Charge omissions separately. Thus in a cover, unless there is a first retained hit on a fibre with $\alpha>\theta_q$ outside every earlier class, all prefix escape must be paid for by the following four charges.

Apply the [block and third-moment calculation](../README.md#two-refinements-of-the-tail-estimate) and [excess estimate](../../dozen/hinge.md) with $d=2$, Rankin denominator 6 and the parameters just given. The distributions through 17 and their sieve tables are unchanged. At 127 the split profile is now $(2.68,2.40)$. At later primes through 1250 the caps on the first and subsequent digits are $a=\min(q,c_q)$ and $b=c_q/a$. This gives the prescribed tails $\min(1,c_q/q^j)$, since the code checks that $c_q\le q^2$. The remaining blocks use the constant multipliers stated above.

The [computation](family.py) gives the following upper bounds in units of $10^{-15}$.

| Charge | Upper bound |
|---|---:|
| $X<q\le10^{12}$ | 854,406,508 |
| $q>10^{12}$ | 13,217,737,996 |
| Omitted moduli at intermediate primes | 76,682,257 |
| Excess from valuations above two | 40,240,876,494 |
| Sum, rounded up once | 54,389,703,254 |

The sum is below 54,556,525,000 in the same units. The required fibre therefore exists.

## Extracting the family

Choose one representative on each of the $t_1$ distinct first digits covered by valuation one. On the other first digits count the total $n_2$ of covered second digits, and let $u$ be the largest such count on a single branch, using zero if there is no such branch. Choose one class per covered second digit there. These $t_1+u$ representatives are pairwise disjoint and agree after reduction on a point with the prescribed earlier coordinates and, if needed, that first digit. The earlier coordinates avoid all earlier classes. The normalization preserves these claims by the [prefix argument](../README.md#1-uniform-escape-through-113).

By the strict condition on $\alpha$ we have

```math
(q-t_1)(q-u)\le q(q-t_1)-n_2 < \min\big((q-126)^2,79q^2/100\big).
```

For $q=131$ we additionally have $(q-t_1)(q-u)<23$. Thus $\max(t_1,u)\ge127$, and the second upper bound gives $t_1+u>21q/100$.

Suppose $t_1,u\le130$. Write $v=q-130$, $a=130-t_1$ and $b=130-u$. At $q=131$, $(1+a)(1+b)<23$, so $a+b\le21$. At $q\ge137$, $v(a+b)+ab<8v+16$ with $v\ge7$, hence $a+b\le10$. These inequalities give the group and total bounds in the theorem. In particular at least 131 classes occur in either alternative.

The more frequent valuation contributes at least 127 classes and more than $21q/200$. By the [local enumeration](../../weights/README.md#4-the-intermediate-primes-and-a-common-period), a cofactor lcm of at most 14,414,400 would allow at most 118 such classes. The verifier regenerates the [enumeration](../../checks/weights-local.txt).

## Verification

Run from the root with assertions enabled.

~~~sh
python3 -B -m cut.next.check --jobs 5 --rebuild
python3 -B -m cut.next.family
~~~

Both the [prefix](../../checks/projected127.txt) and the [exterior estimate](../../checks/family131.txt) are needed for this theorem. They give no contradiction for a cover containing the required family.
