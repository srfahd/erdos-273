# Exclusion of the last representative of the 375 case

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Status.** This is a conditional calculation for [Erdős #273](https://www.erdosproblems.com/273). It assumes the rank comparisons, 96-cell numerical bounds and assignment inequalities in [Sergio Pérez, Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have used the released tables as inputs. We have not independently verified their full derivation. The integer calculation below tests a new set of inequalities for the representative with $`(a_{36},a_{72})=(17,9)`$. The question of existence remains open.

## Statement

Consider a finite covering system with distinct moduli $m=p-1$, with $p\ge5$ prime. Let $`a_m`$ be the residue of the class of modulus $m$. Assume

```math
(a_4,a_6,a_{12},a_{16},a_{18},a_{36},a_{72})=(0,1,3,3,5,17,9).
```

Suppose $`a_{10}`$ is even. Under the stated inputs, **no such covering system exists**. The calculation does not use any upper limit on the largest modulus.

With the additional reduction in [Pérez, Note 25](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/notes/25-single.pdf), this excludes the entire case 375. In the notation $`A_m=a_m+m\mathbb Z`$, every putative cover must satisfy

```math
a_{12}\equiv a_4\pmod2 \quad\text{or}\quad A_{12}\cap A_{16}=\varnothing.
```

Indeed, the opposite hypothesis is precisely the one in Note 25. That note and the preceding reductions permit us to work with the single displayed representative and even $`a_{10}`$. This calculation concerns that representative alone.

## Input and case split

Use the notation of Notes 7, 8, 16 and 25. The seven displayed classes leave 56 positions modulo 144. A region $z=3s+j$ fixes parity $s$ and residue $j\bmod 3$. In order, the six region sizes are $(12,12,12,10,0,10)$. Write $`Z=\{0,1,2,3,5\}`$ for the usable regions. The low list consists of the other eligible 11-smooth moduli through $10^6$. A modulus divisible by 3 can use one region and any other modulus uses one parity. Missing low classes can be inserted, and a class serving only the empty region can be moved arbitrarily without losing coverage. Indeed, the empty region is the class $1\bmod 6$, already covered by $`a_6=1`$.

Moduli 22 and 28 can be inserted if absent. The following three trees partition their parities.

| Tree | 22 | 28 | Original leaves | Certificates |
|---|---|---|---:|---:|
| `odd22` | Odd | Either | 386 | 405 |
| `odd28` | Even | Odd | 280 | 280 |
| `both` | Even | Even | 506 | 506 |
| Total | | | 1,172 | 1,191 |

The three input trees in the released Note 25 directory were designed for $`a_{72}=71`$. We borrow their branch labels and some proposed orders. We recalculate the region profiles, prices and allowed symmetries with $`a_{72}=9`$. At each split, the checker requires a child for every allowed assignment up to permutations of the unused regions of one parity with identical compressed profiles and pure $2,3$ prices. This symmetry relabels the necessary inequalities as in Note 7 § 17. The three even regions are interchangeable, and the two usable odd regions are distinct. A class with $3\nmid m$ fixes only parity. A previously specified region remains fixed. No conclusion of the old leaf calculations is used.

The three new compressed files in this directory contain the certificates for $`a_{72}=9`$, indexed by zero-based depth-first leaf number. They have the same basenames as the released input trees, so keep the two directories separate.

## A joint bound on 96, 108 and 192

Let $P=\operatorname{lcm}(144,96,108,192)=1728$. Before the steps at primes $\ge 5$, the binary and ternary coordinates are uniform. Charge the union of the three pure classes at this point by counting the positions it meets in the free set modulo $P$. The checker enumerates all residue choices in each region and finds the following exact maxima for every nonempty subset.

| Region | 96 | 108 | 192 | 96, 108 | 96, 192 | 108, 192 | All three |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0, 1, 2 or 3 | 18 | 16 | 9 | 32 | 27 | 24 | 40 |
| 5 | 12 | 16 | 6 | 28 | 18 | 22 | 34 |

These counts follow independently from the [local theorem](../pack.md). For example, consider 96 and 108 in region 3, that is, $3\bmod 6$. Only 60 positions in this region remain free modulo 864. The individual classes can meet at most 9 and 8 of these positions respectively. If either misses its maximum, their union meets at most 16. Otherwise, each class lies entirely in the free set. Since $`a_{12}=3`$, every free residue in this region is $9\bmod 12$. The two classes thus agree modulo $\gcd(96,108)=12$, so they intersect in one free residue modulo 864. Again, their union meets at most 16 positions. Doubling gives 32 modulo $P$.

For a fixed triple of region choices, multiply the entry for each region by the total weight of the tests in that region and divide the sum by $P$. Maximize over triples allowed by the leaf. The table respects permutations of the three even regions. This joint price is used on the 1,157 leaves with a single certificate, denoted by the empty string.

## Recomputing the free set

In `odd22`, fifteen leaves use an additional split. In order, the labels and target regions are $(96,3)$, $(192,3)$ and $(108,5)$. In each step we test whether the class meets as many of the current free positions in the target region as possible. The checker enumerates the attainable counts modulo $P$.

| Modulus | Region | Maximum | Second highest | Cumulative choices attaining all maxima |
|---|---:|---:|---:|---:|
| 96 | 3 | 18 | 12 | 4 |
| 192 | 3 | 9 | 6 | 24 |
| 108 | 5 | 16 | 12 | 72 |

* A zero ends this path. If the class serves the target region its contribution is at most the second highest count divided by $P$. If it serves another region the usual individual bound applies there.
* A one means that the class attains the maximum in its target region. Remove its covered positions from the free set and omit the class from all later charges. The next step, if present, uses the reduced free set.

The first split occurs on leaves 1, 31, 35, 45, 49, 113, 115, 116, 117, 120, 121, 122, 123, 130 and 252. The second occurs on the positive path of 1, 31 and 49. The third occurs only on the double positive path of 31. The checker requires the entire list of binary outcomes for each split depth. On these leaves it uses individual prices for all remaining pure moduli.

All choices of residues attaining the indicated maxima are included. At each depth the checker verifies equality of the compressed profiles on a $64\times 27$ grid and of every listed individual pure price across the whole family. Thus it can use one representative for the subsequent inequalities. Only these prices and profiles need agree. For example, the multiplicities at residues modulo 48 may differ when the maximizing classes at 192 differ. Only odd regions change, preserving the symmetry of the even regions used in the original split.

Here is why the same tests apply to the reduced free set. In the comparison of Note 7 § 3, compress each binary row of the new set to an initial segment, then sort the ternary rows in each column. The resulting profile is `rows.profiles` on the new domain. Refinements to higher binary and ternary exponents subdivide each square uniformly, so the occupied fractions are determined by the two ranks truncated at 6 and 3. In particular any further subdivision of the highest binary or ternary rank stays within the first column or row. The low-price calculation uses these fractions at its full precision. For the high charges, the supplied 96 cells truncate the two ranks at 4 and 2. On each such coarse cell use the **largest** occupied fraction among its finer rank pairs, as in `rows.Checker`. This is a pointwise upper bound on the multiplier of a nonnegative charge. The conditional charges and their joint inequalities remain unchanged, since they are defined on the reference ranks before multiplication by the free-set profile.

## Domain transfer lemma

This expands the step queried in [review NVJXNW](https://erdosproblemaday.com/submission/nvjxnw). Suppose a region has an arbitrary free subset depending only on the first $I$ binary and $J$ ternary digits with $I\ge4,J\ge2$. Remove any classes already used to define this subset, requiring that each removed class be disjoint from the subset. Suppose the remaining classes cover the subset. Then the same weighted comparison on the remaining labels holds with the new demand, pure prices, low profiles and upper high profile. The high cell budgets, shape inequalities and assignment bounds are unchanged, provided they are applied to the original reference charges **before weighting by this profile**.

**Proof.** Start with the uniform joint law on the binary and ternary coordinates. At each subsequent step charge any lost conditional mass on its original prefix, as in Note 16 § 6. The demand is thus the initial fraction of all points in the chosen subset. A pure class contributes at most its maximum free count modulo the gcd divided by the lcm. In the rank comparison, compression along one line replaces the occupied positions by an initial interval of the same length and the address conditions by initial intervals of their respective lengths. This is the same increasing-differences comparison as in Notes 7 and 16, with the free indicator as one more argument multiplying a nonnegative increasing cost. It makes no assumption that the indicator came from five classes. Compressing first along the binary direction and then the ternary direction gives the sorted widths. Subdivision replaces each square by equal copies, so low prices can be recomputed at any required precision.

On a coarse high cell the compressed indicator can have several occupied fractions on its finer rank pairs. Conditional on the exact ranks, later activation depends on the ranks, and the residual digit choices contribute the corresponding occupied fraction. Bound this multiplier pointwise by the largest of the fractions. The charge it multiplies is nonnegative. Integration now uses the same conditional reference charge as before. In particular no independence between that charge and the fine rank pair was used. The common terms and assignment inequalities hold before multiplication, so only their coefficients in the weighted sum change.

For example, the representative in this note has 120 free points in region 3 modulo 1728. Removing the class $21\bmod96$ leaves 102. The sorted widths in the nine ternary rows congruent to 0 modulo 3 are $(14,14,14,14,14,14,6,6,6)$. All four maximizing choices give these widths. The next pure maximum at 192 is nine. This small example can be replayed directly.

~~~python
head = {4: 0, 6: 1, 12: 3, 16: 3, 18: 5, 36: 17, 72: 9}
U = [x for x in range(1728) if x % 6 == 3 and
     all(x % m != a for m, a in head.items())]
assert len(U) == 120
for a in (21, 45, 69, 93):
    V = [x for x in U if x % 96 != a]
    counts = [sum(x % 27 == j for x in V) for j in range(0, 27, 3)]
    assert sorted(counts) == [6] * 3 + [14] * 6
    assert max(sum(x % 192 == j for x in V) for j in range(192)) == 9
~~~

## Verifying a weighted test

Each certificate specifies a nonnegative linear combination of individual region tests. For each region test, the caps at 5, 7 and 11, the singleton prime, the target and the order of the 517 listed labels involving these primes are part of the certificate. For the other 33 listed labels use their greatest possible individual benefit on the free residues, subject to the joint bound or the free-set splits above. The low prices use the joint two-prime argument of Note 16. For unlisted 11-smooth classes above $10^6$, apply Note 8 § 2 by grouping according to $`(1_{3\mid m},\gcd(m,385))`$. For each group $g$, let $`r_g`$ be the corresponding bound for the reciprocal sum from `low.remainders`. A compatible test charges at most $`r_g\prod_{\ell\mid\gcd(m,385)}\gamma_\ell`$ for that group. Sum each listed price over weighted tests before maximizing over the permitted regions or parities. For an unlisted group, the same maximum after summing tests works by linearity in $1/m$ and the common multiplier pattern.

It remains to bound the sum of the high charges. Index the released cells by $i=(a,b,c,d,e)$, let $`i_0`$ replace $b$ by zero and put $`r_i=\mu_i/\mu_{i_0}`$, equal to $1,1/3,1/6$ in order of $b$. Use the conditional charges $`X_z(i)`$ summed over all high stages. The common charge in parity $s$ at $`i_0`$ is $`B_s(i_0)`$. Write

```math
C_s(i_0)=\mu_{i_0} B_s(i_0),
\qquad Y_z(i)=\mu_i\big(X_z(i)-B_{\lfloor z/3\rfloor}(i_0)\big)
\quad(b>0).
```

Both quantities are nonnegative. By Note 7 § 6, for cell bounds $`K_i`$ with nonnegative errors $`e_i`$ of total at most $E$,

```math
\sum_s C_s(i_0)\le K_{i_0}+e_{i_0},\qquad
\sum_{z\in Z}Y_z(i)+r_i\sum_s C_s(i_0)\le K_i+e_i\quad(b>0).
```

The released tables `early/early.txt` and `outerx/high.txt` supply $`K_i`$ from their last two columns by subtraction and then addition across tables. In units $10^{-16}$ the two sums are $829189206450314$ and $272896066954993$, with $E=281437906704$ in the same units.

Use `rows.tailweights` for each weighted test. The coefficient on $`\mu_i X_z(i)`$ induces coefficients on $`Y_z(i)`$ and $`C_s(i_0)`$ in ratio $`1:r_i`$ when $b>0$. The certificate may add nonnegative multiples of any first or mixed difference in Note 7 § 5. Their signs follow from monotonicity and supermodularity. It may also use any of the following released bounds with nonnegative multipliers.

* The 123 ordinary bounds of Note 7 §§ 8–9 and later extensions have nonnegative weights $`W_{z,i}`$, maxima $`M_i=\max_z W_{z,i}`$, and saving $G$. For an arbitrary permutation $\sigma$, they bound the sum at $b>0$ of $`\sum_z W_{z,i} Y_{\sigma(z)}(i)+M_i r_i\sum_s C_s(i_0)`$ by $`\sum_i M_i(K_i+e_i)-G`$.
* The ten direct bounds of Note 25 §§ 2–3 price the sum at $b>0$ of $`\sum_z W_{z,i}\mu_i X_{\sigma(z)}(i)`$. In addition to $`M_i`$ on cell $i$, their upper bound has coefficient $`r_i(N_i-M_i)`$ on $`i_0`$, where $`N_i`$ is the greatest sum in a parity. Subtract the corresponding direct saving.
* The 27 complete rows in `lines` have the same direct form and a supplied fixed upper endpoint, recorded as a negative saving. The direct and complete bounds allow permutations preserving the two triples up to exchange.

In these bounds one may drop the nonnegative slot-4 terms on the left. Subtract each selected left side from the expression being bounded and add its right side. For the remaining coefficients on $`Y_z(i)`$ use their maximum $`\rho_i`$ with zero included. Add $`\rho_i`$ to the coefficient on $`K_i+e_i`$ and subtract $`r_i\rho_i`$ from both corresponding coefficients on $`C_s(i_0)`$. Finally charge $`K_{i_0}+e_{i_0}`$ at the larger of zero and the remaining coefficients on the two common terms. The entire error $E$ is paid once at the largest resulting cell coefficient.

The checker uses integer multipliers. Individual low prices round up at scale $10^{16}$ and the weighted demand rounds down. Initial cell coefficients and signed differences round up at scale $10^{14}$. Released mask entries are exactly representable at that scale. An extra factor of six handles $`r_i`$. The last subtraction of $`r_i\rho_i`$ rounds the subtrahend down. All discarded rounding errors thus weaken the contradiction. A strictly positive demand minus the total upper price certifies exclusion. The normalized margin divides by the positive sum of the region test multipliers.

## Replay

Download the [certificate ZIP from the Notes 1–25 release](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). Its SHA-256 is `7342f9a5f0e532e1feb5aa47318dfb5e3cf185d9e1be1a2d6fb4a926de2b1dc5`. Use Python 3.10 or later. Run the following in a fresh directory, with `CHECK` set to the absolute path of this directory's `check.py`. The checker imports code from the extracted Note 25 directory.

~~~sh
unzip Erdos-273-Sergio-Perez-certificates.zip
cd Erdos-273-Sergio-Perez
shasum -a 256 -c MANIFEST.sha256
python3 -B prepare.py 25
cd expanded/note-25
shasum -a 256 -c SHA256SUMS
mkdir -p build
c++ -O3 -std=c++17 -ftrapv -fPIC -shared joint_int.cpp -o build/paired.so
python3 -B "$CHECK" . --fast
~~~

Omitting `--fast` selects the slower pure Python implementation. The optional `--tree` selects `odd22`, `odd28` or `both`. Use `--first` and `--last` for a half-open range of leaves, for example `--tree odd22 --first 31 --last 32` for the four outcomes on leaf 31. A full replay should match [the recorded output](replay.txt). This verifies the new weighted comparisons assuming the external bounds. For their separate checks and regeneration, see [Pérez's verification guide](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/VERIFY.md) and the extracted appendices. The optimization used to find the test combinations is absent from the verification path.

## Additional internal checks

With the same compiled dependency, run the following command from this repository's root, passing the path to the released Note 25 directory.

    python3 -B patterns/case375/audit.py /path/to/expanded/note-25

The [audit](audit.py) checks all 34 certificates involving changes of domain and 16 ordinary controls. It chooses the last maximizing residue at each positive split, uses the [analytic union formula](../pack.md), and recomputes the high charges in a different coordinate system. It still uses the original low prices. The alternative margins are at least the certified margins and differ by less than $10^{-13}$. The comparison checks the same minimum at the reported precision. It does not rederive the released input bounds.
