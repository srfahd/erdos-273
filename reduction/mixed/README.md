# A conditional obstruction for Erdős–Graham #273

**Fahd Afwallah** · 22 December 2026 · [Reproduction and AI disclosure](../../README.md)

**Theorem.** Suppose a finite cover of the integers with distinct moduli $m=p-1$, $p\ge5$ prime, contains the 28 classes below. Then **at least 10024** of its moduli have both properties

* their largest prime factor $q$ is in $[101,200000]$,
* they have at least two **other distinct** prime factors greater than 7.

There is no bound on the sizes or exponents allowed in any of the moduli. The hypothesis on the placement is essential to this proof. No argument here forces an arbitrary cover to use it. The [statistical test of the unrestricted middle range](../test/README.md) is separate. This theorem uses no sample values or statistical assumptions.

## 1. Placement and measure

Each entry is a modulus followed by its residue. The first 24 pairs are

```
(4,0)    (6,1)     (10,1)    (12,9)    (16,2)    (18,5)
(30,15)  (36,11)   (40,14)   (60,27)   (28,26)   (42,18)
(70,10)  (72,65)   (112,78)  (126,53)  (180,123) (210,192)
(240,22) (280,230) (336,330) (420,318) (630,503) (1008,954)
```

For $96,108,100,196$ use residues $10,17,19,14$ modulo $48,36,20,28$ respectively and fix the additional digit to zero in bases $2,3,5,7$ respectively. See [the exact placement](../twelve/prices.py). Let $U$ be the union, with period $B=1058400$. If only a subset is present and the remaining prescribed moduli are absent, they may be added freely. A simultaneous translation or any permutation of digits preserving all congruences with their moduli also preserves the result.

Call a modulus with both properties an exception. Assume there are at most 10023 exceptions. Add any missing admissible 7-smooth classes through $10^8$. On the entire resulting period use the [distortion measure](../../PROOF.md) constructed from **all classes except the exceptions**. At a prime with an empty list take the uniform conditional distribution. Use [the six-row profile](../README.md), keeping coordinates through 7 uniform, and the same weights $(1,0,0.8700,0.9784,0.9570,0.8708)$ on residues modulo 6. The weighted mass outside all 7-smooth classes is bounded below by
$$
R=2584390525807429963970871432601/28460490127321448448000000000000
$$
by the [small-class calculation](../rows/README.md). Every class charged subsequently may be restricted to the complement of $U$.

## 2. Stages without exceptions

* For $11\le q\le37$ use the [twelve-row calculation](../twelve/README.md). Its cost is at most $8622674315347804/2^{57}$. For $41\le q\le97$ take just the corresponding [six-row terms](../../checks/rows.txt), totaling at most $2403302570162712/2^{57}$. These are alternative comparisons on the same measure. No prime is charged twice.
* For $q>200000$ drop the weights and survivor condition and use the [phase estimate](../tail/phase.md), giving less than $0.000481$ uniformly in all placements. This comparison still holds with the exceptions omitted when distorting earlier primes. Only the conditional caps are needed.
* For $101\le q\le200000$ use six rows. Write $T=xy$ as in the [bounded-variable calculation](../test/README.md) with $x$ 7-smooth and $r=\Omega(y)$. The local rule paying type B first costs at most $\beta g(Z)+(\alpha-\beta)g(Z_A)$ averaged over the states, where $g(z)=(20z-7)_+/13$. Here $Z,Z_A$ use **only nonexceptional** moduli. Every cofactor $f=m/q^e$ at this stage thus has the form $2ha$ with $h\mid 3x$ and $a=1$ or $a=p^i\mid y$ for a prime $p$. There are $1+r$ such choices for $a$. List A requires $3\nmid h$.

For $101\le q\le997$ the [one-prime calculation](linear.md) costs at most $133295792189567/10^{17}$. It averages over the $r$ present powers and uses convexity before summing the joint probabilities. The program treats **every** exponent of each prime.

For $997<q\le200000$ fix $x$ and replace the number of possible $h$ by
$$
b(x)=\max_{s\in(\mathbb Z/105\mathbb Z)^\times}
\#\{h\mid3x:\gcd(1+2hs,105)=1\}
$$
and similarly $b_A(x)$ restricting to $3\nmid h$. Indeed $s=aq^e$ is a unit modulo 105 and any admissible $2haq^e+1$ exceeds 7. Thus
$$
Z\le b(x)(1+r)/(q-1),\qquad Z_A\le b_A(x)(1+r)/(q-1).
$$
[high.py](high.py) computes these maxima by four exponent prefix sums per phase. It first counts $h=d$ when $3\nmid d$ and $h=3d$ for each smooth $d$, then sums over $d\mid x$. It uses the upward bounds for the laws of $x$ and $r$ from [§§1–2 of the bounded-variable calculation](../test/README.md), reused via the Table class. For each of the two terms group the masses times their row coefficients by $b$ or $b_A$ respectively. For fixed $q,r$ sum the positive suffix with numerator $20(1+r)b-7(q-1)$ over denominator $13(q-1)$, using the same weights throughout. Charge the full omission error there, since $1+r\le2^r$. These finite operations give less than $0.000234992621773223$.

## 3. Exceptions on the original residues

Write $W$ for the weight of the row times the indicator outside $U$ **before any compression**. A class modulo $m$ with $d=\gcd(m,B)$ contributes at most
$$
\frac{\prod_{p\mid m}c_p}{m}\,
\frac{d}{B}\max_{j\bmod d}\sum_{\substack{0\le i<B\\i\equiv j\bmod d}}W(i).
$$
The uniform coordinates through 7 give the second factor times the reciprocal of the 7-smooth part by CRT. For every other prime power $p^i$ required by the class, the conditional mass of its specified residue is at most $c_p/p^i$ for every past, even when no class used for distortion has this prime power. These are bounds under the same measure used in §2.

For $m>20000000$ with at most five distinct primes above 7, the expression is at most $1.61^5/20000000$. With six or more, it is at most
$$
1.61^6/(2\cdot11\cdot13\cdot17\cdot19\cdot23\cdot101).
$$
The largest prime is at least 101 and each further ratio is below 1. Both bounds are below $1/1800000$.

[extra.py](extra.py) enumerates smaller candidates by a sieve. For $m=2j$ record every prime from 11 through 200000 dividing $j$ once. A candidate with at least three recorded primes, one at least 101, cannot have another prime above 200000 within the cutoff. Check $m+1$ for primality and round the displayed cost upwards at scale $10^{16}$. Keep the 10648 charges greater than the rounded external bound. Since the moduli are distinct, the sum of the largest 10023 dominates the exceptional contribution. It equals **0.0122492040078019**.

## 4. Conclusion

Using only 6959 exceptions gives a middle charge, including the separately paid exceptions, below **0.01183431**. This crosses the original target $0.011835$ under that restriction. The enlarged margin from §§1–2 allows the stronger theorem. With 10023 exceptions, the difference between $R$ and all the upper charges remains **greater than $0.0000000167$**. See the [exact fraction](../../checks/mixed.txt). The positive weighted mass left uncovered contradicts the assumed cover.

The separate charge applies to the actual classes in the hypothesized cover. It is not a bound for the full program containing every eligible modulus.

## 5. Shorter intervals

Repeat the argument for any cutoff $P$ in the table. For each run remove **only** the exceptions with $101\le q\le P$ from the construction of the measure. Sum the high stages without these exceptions up to $P$, still paying the full omission error. Bound all stages above $P$ by the corresponding unrestricted phase bound. The exceptional charges already sorted for $P=200000$ dominate those needed for every smaller cutoff. This gives simultaneous necessary conditions for a cover containing the fixed 28 classes. Counts refer to distinct moduli with at least two other distinct prime factors above 7.

| Upper endpoint $P$ | Cost allowed for $q>P$ | Moduli required with $101\le q\le P$ |
|---:|---:|---:|
| 10000 | 0.008896 | 1120 |
| 50000 | 0.001996 | 7619 |
| 67000 | 0.001493 | 8371 |
| 100000 | 0.000993 | 9163 |
| 140000 | 0.000700 | 9649 |
| 200000 | 0.000481 | 10024 |

The counts are nested and should not be added. In the last row the next individual charge exceeds the positive margin. Thus simply summing these separate upper estimates for 10024 exceptions no longer proves a contradiction.

## Reproduction

Run the earlier [six-row](../rows/README.md), [twelve-row](../twelve/README.md) and [phase](../tail/phase.md) checks and compare with their included logs. From the repository root use

```sh
work=$(mktemp -d)
clang++ -O3 -std=c++17 -ftrapv reduction/mixed/linear.cpp -o "$work/linear"
"$work/linear" reduction/test/prices.txt > "$work/linear.txt"
diff -u reduction/mixed/linear.txt "$work/linear.txt"
python3 -B reduction/mixed/check_small.py reduction/test/prices.txt
python3 -B -m reduction.mixed.combine
```

The final command reads the checked logs for the two early stages, the small-class bound and the first 143 middle primes. It uses the proved phase threshold, recomputes the remaining middle primes and exceptional charges, and makes the final comparisons with fractions. Use the actual integer totals if porting the twelve-row optimization to a different machine. Its floating-point search only proposes feasible payments.
