# Bounding the largest prime and the modulus simultaneously

**Fahd Afwallah** · [Reproduction and AI disclosure](../README.md)

Assume that finitely many classes $r_m\bmod m$ with distinct moduli $m=p-1$, $p\ge5$ prime, cover the integers. Write $q=P^+(m)$, $e=\nu_q(m)$ and $f=m/q^e$.

* **Compatible classes.** There is a prime $97\le q<2^{36}$ and a family of at least **97** classes, numbering strictly more than $q/5$, with this largest prime and $m<10^{135}$. They are pairwise disjoint, and the congruences $r_m\bmod(m/q)$ in this family have a common solution outside every class with a smaller largest prime factor. The valuations $e$ may vary.
* **Counts in a finite range.** Inside $31\le q<2^{60}$ and $m<10^{360}$ there must be at least **1,564** moduli with $m>40,000,000$. Inside $31\le q<2^{60}$ and $m<10^{360}$, without the lower size cutoff, there must also be at least **30** moduli for which either at least four distinct primes above 7 divide $m$, or exactly three do and $30\mid m$. These counts may overlap.

There is no restriction on the number, factorization or size of the moduli outside the indicated ranges. We use a different measure for each conclusion.

## 1. The compatible family

Use the [prefix certificate](README.md) with its measure through 89. For $97\le q<X=2^{36}$, omit moduli $m\ge L=10^{135}$ in constructing the distortion, and take an unsplit stage with multiplier
$$
 c_q=\max(5/4,q/(q-96)).
$$
For $q>X$ distort against **all** moduli at that stage with multiplier 2. Use enough digits for the finite cover, extending the product with unused coordinates as necessary. The estimates below charge all omitted classes and all stages above $X$ together less than $661\cdot10^{-9}$.

At earlier coordinates $x$, a class at $q$ is active when $x\equiv r_m\bmod f$, and then occupies one cylinder $r_m\bmod q^e$ of the new coordinate. Let $\alpha_q(x)$ be the uniform fraction in the union of active cylinders for $m<L$. Let $E_q$ be the event of avoiding every class at smaller largest primes, including omitted classes. It is determined by the earlier coordinates alone. Write $\mu$ for the constructed measure. Then any cover satisfies the joint requirement
$$
 \sum_{97\le q<X}\mathbb E_{\mu_{<q}}\big[1_{E_q}g_{c_q}(\alpha_q)\big]>115\cdot10^{-9}.
$$

Indeed let $A$ be the event of avoiding all classes through 89. At each final prefix test the weights before compression lie in $[0,1]$ pointwise. The [prefix calculation](README.md) gives $\mu(A)\ge\mathbb E_\mu[W1_A]\ge1.179085-R$, where $R<1.179084224$. From $A$ remove the omitted classes and all classes with $q>X$. This costs less than $661\cdot10^{-9}$. Each remaining point of a cover has a first prime $q$ where it is covered, necessarily by a retained class at $97\le q<X$. Given the earlier coordinates, the mass on the retained union at $q$ equals $g_{c_q}(\alpha_q)$ by [the distortion comparison](../PROOF.md). The displayed sum counts these first hits, possibly including other points removed in the subtraction.

Thus at some $q$ and some $x$ satisfying $E_q$ we have $\alpha=\alpha_q(x)>1-1/c_q=\max(96,q/5)/q$. Cylinders on the same coordinate are nested or disjoint. Retain one representative of each maximal cylinder. These classes are pairwise disjoint and $\sum q^{1-e}=q\alpha>\max(96,q/5)$ over them. Keep $x$ fixed on earlier coordinates and choose the $q$ coordinate uniformly. The expected number of these classes satisfied after reducing the moduli to $m/q$ is exactly that sum. Some point therefore satisfies at least 97 and more than $q/5$ of the reduced congruences, and CRT gives an integer representative. The earlier coordinates still satisfy $E_q$. Normalization permutes prime-power trees compatibly with reduction, preserving disjointness and simultaneous satisfaction. The added 7-smooth classes do not enter this family.

## 2. The two counts

Use [the large-modulus calculation](../layers/README.md) and [the pair calculation](../four/README.md) separately, with $X=2^{60}$ and $L=10^{360}$. In each proof retain the measure below $X$, omitting that proof's exceptional moduli, and distort against all classes at $q>X$ with multiplier 3.
 All earlier marginals and projection estimates are unchanged. The nonnegative upper charges for the nonexceptional stages below $X$ may still be bounded by their full original sums. The survivor discounts used from these stages concern only finite tables below $X$.

Suppose that the exceptional classes with $q<X$ and $m<L$ number at most 1,563 or 29, respectively. Their costs are bounded by the original selections from the unrestricted lists. All omitted classes with $m\ge L$ and $q<X$, together with the new stages $q>X$, add less than $207\cdot10^{-9}$ by the calculations below. The [large-modulus comparison](../checks/layers.txt) and the [pair comparison](../checks/four.txt) both had raw cost minus threshold below $0.999999650$. The same weighted tests thus still give a strict contradiction.

## 3. Two common estimates

Let $Y=2^{20}$ and $X=2^n$. Use independent valuations with tails $a_p/p$ at 1 and $a_pb_p/p^i$ at $i\ge2$ in the scalar comparison. For unsplit stages $a_p=c_p$, $b_p=1$. Both profiles are uniform through 7.

| Application | $n$ | $j$ | $L$ | Upper bound $c$ on $[Y,X)$ | multiplier $d$ above $X$ |
|---|---:|---:|---:|---:|---:|
| Compatible classes | 36 | 9 | $10^{135}$ | $5/4$ | 2 |
| Counts | 60 | 20 | $10^{360}$ | 3 | 3 |

In the first row use the exact multipliers below $Y$. In the second use the common upper envelope $a_p=3$ for $p\ge11$, $b_p=3$ from 11 through 53 and $b_p=1$ above 53. This envelope bounds the moments and the projection factors. The last column specifies the actual hinge used at all primes above $X$.

For $Y\le t\le X$ we will use
$$
 \sum_{Y<p\le t}\frac{\log p}{p}\le \log(t/Y)+1.4.
$$
Indeed put $\psi(u)=\sum_{p^k\le u}\log p$ and $A(u)=\sum_{p^k\le u}(\log p)/p^k$ over positive powers. For integer $u\ge2$ all prime powers in $(\lceil u/2\rceil,u]$ contribute factors to $\binom{u}{\lfloor u/2\rfloor}$ by the factorial formula. The binomial coefficient is at most $2^u$, or $2^{u-1}$ for odd $u$ since there are two central terms. Induction gives $\psi(u)\le2u\log 2$. The same factorial formula gives
$$
 \log(u!)/u\le A(u)\le \log(u!)/u+\psi(u)/u .
$$
By bounding $\log(u!)$ between the integral of $\log x$ from 1 to $u$ and that integral plus $\log u$, we have
$\log u-1\le A(u)\le\log u-1+1.4$ for $u\ge Y$, using $\log2<0.694$. Take $u=\lfloor t\rfloor$ and subtract the lower bound at $Y$. By partial summation against $1/\log t$ this also gives
$$
 \sum_{Y<p<X}1/p\le\log(n/20)+1.4/\log Y .
$$

### The stages above $X$

For the valuation product at $q>X$, let $D$ count its even divisors. Dropping primality and survival restrictions, each even cofactor contributes at most $\sum_{e\ge1}q^{-e}=1/(q-1)$. The entire charge is at most
$$
 h\sum_{q>X}\mathbb E D^3/(q-1)^3 ,
$$
since $g_d(z)=(1-d+dz)_+\le hz^3$ for $z\ge0$, with $h=32/27$ for $d=2$ and $h=1$ for $d=3$ by differentiation.


Write $M_k$ for the third moment product over primes below $2^k$. Its factor at 2 is $\mathbb E T_2^3=13$. At odd primes the factor is
$$
 \mathbb E(1+T_p)^3
 =1+\frac{a_p}{p}\left(7+b_p\frac{19p^2-20p+7}{(p-1)^3}\right)
$$
by summing $(3i^2+3i+1)\Pr(T_p\ge i)$ for $i\ge1$ and adding 1. At $p>Y$ this is at most $1+7.01a_p/p$, so
$$
 M_n\le M_{20}\exp\left(7.01c(\log(n/20)+1.4/\log Y)\right).
$$
For $k\ge n$, each interval $(2^k,2^{k+1})$ has at most $2^{k+1}/k$ primes by the central binomial coefficient bound. Consequently $M_{k+1}/M_k\le F=\exp(14.02d/n)<4$. Within this block $\mathbb E D^3\le M_n F^{k-n+1}$ and $q-1\ge 2^k$. The total charge above $X$ is at most
$$
 \frac{2h M_n F}{n X^2(1-F/4)}.
$$

### Large moduli supported below $X$

The [projection bound](../six/README.md) charges a single class at most the product of the valuation tails at its prime powers. Indeed, given the earlier blocks, specifying $r$ low digits of the current block has conditional probability at most its multiplier divided by $p^r$. Multiply these bounds over the revealed blocks. This holds for omitted classes as well. Put $z_p=p^{1/j}/p$. Multiply each charge by $(m/L)^{1/j}\ge1$ for $m\ge L$. Distinctness allows the sum over all products of primes below $X$, with no further restrictions. This gives
$$
 L^{-1/j}\prod_{p<X}\left(1+a_pz_p(1+b_pz_p/(1-z_p))\right).
$$
Above $Y$, $b_p=1$ and $(1-z_p)^{-1}<1.001$. The function $t^{1/j}/\log t$ decreases and then increases, with the larger endpoint value at $X$ on this interval. Hence the logarithm of the portion of the product above $Y$ is bounded by
$$
 1.001c\,\frac{2^{n/j}}{n\log 2}\left((n-20)\log 2+1.4\right).
$$

### Arithmetic

[tail.py](tail.py) sieves to $Y$, rounds each running product up at scale $10^{30}$ and checks each upper root for $p^{1/j}$ by integer powers. It uses $0.69<\log2<0.694$ and $\log(36/20)<0.588$, $\log(60/20)<1.099$. Lower bounds for exponentials use positive Taylor terms through degree 11. Upper bounds use $(1-x/10000)^{-10000}$ for $0<x<100$, rounded up. The following strict upper bounds are in units of $10^{-9}$.

| Application | $q>X$, all sizes | $m\ge L$, $q<X$ | Combined |
|---|---:|---:|---:|
| Compatible classes | 376 | 285 | 661 |
| Counts | 7 | 200 | 207 |

The [driver](check.py) checks these inequalities as fractions. For the counts use the [four](../four/README.md) and [layers](../layers/README.md) certificates as well. The intermediate stages for the first row can have positive loss when the compatible family exists. The argument does not exclude that case.

