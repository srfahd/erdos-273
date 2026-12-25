# Separating binary rows in configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** We use the rank comparisons of Notes 7 and 16, the low remainder of Note 8 and the 96 high cell bounds from the [Pérez Notes 1–25 archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all these inputs. The calculation uses no assignment deductions from the archive and assumes no previous eliminations on the list of cases.

This excludes a family containing the [mode 3 obstruction](../priorities/README.md). The residue at 432 is free and only five of the other 541 low assignments are needed. Other assignments and other initial residues in case 339 remain open.

## Statement

In translated coordinates, assume the following residues.

| Modulus | 4 | 6 | 12 | 16 | 18 | 36 | 72 | 96 | 108 | 162 | 192 | 256 | 486 | 576 | 768 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Residue | 1 | 1 | 3 | 2 | 5 | 11 | 35 | 14 | 8 | 4 | 10 | 6 | 20 | 26 | 38 |

A region $z$ fixes parity $s$ and residue $j$ modulo 3 with $z=3s+j$. Impose the following additional conditions on any of the indicated classes that are present.

* The classes at 10 and 22 are even.
* The class at 30 lies in region 0.
* The class at 42 lies in region 1.
* The class at 66 lies in region 2.

Under the stated inputs **these conditions exclude a covering**. All higher digits in the five assignments are arbitrary. Every other eligible modulus is unrestricted. In particular there is no bound on the largest modulus. The previously feasible numerical point fails the new necessary inequalities, even if its high charges are replaced by any other charges satisfying the indicated bounds.

The period of the table is $n=2^8 3^5=62208$. In region order the free counts are $(8991,8346,7476,0,0,864)$. Each even region is split into two halves indexed by $u=0,1$ according as the residue modulo 4 is 0 or 2. The sizes are as follows.

| Region | Half 0 | Half 1 | Whole |
|---|---:|---:|---:|
| 0 | 5184 | 3807 | 8991 |
| 1 | 4992 | 3354 | 8346 |
| 2 | 4544 | 2932 | 7476 |

## Pricing the low moduli

Use tests on whole regions as well as tests on their halves. All masses refer to the full period. For each test separately use the occupied profile after compressing the binary coordinate and then the ternary coordinate as in Note 7 §3 and the [change of domain at 375](../case375/README.md#recomputing-the-free-set). The caps at 5, 7 and 11 may differ between tests. Use the maximum count in a single residue modulo $\gcd(n,m)$ divided by $\operatorname{lcm}(n,m)$ for a listed pure modulus. For the other listed labels use the ordered marginal prices of Note 16 with this test's profile. The sublist argument applies within each test.

Add the weighted prices before maximizing over assignments. A listed modulus with a factor 3 has one region, and a modulus prime to 3 has one parity. Both can contribute to the tests on the corresponding whole regions. In the half tests a class with $v_2(m)=1$ may contribute to both halves. A class with $v_2(m)\ge2$ contributes to just one half. Its choice must be the same in all regions of the chosen parity. An empty region may be omitted when maximizing because its contributions vanish. Missing classes do not enlarge the bound since prices are nonnegative.

For an unlisted 11-smooth modulus each compatible whole test charges at most
```math
 \frac1m\prod_{p\in\{5,7,11\},\ p\mid m}\gamma_p .
```
For a half test this bound applies in the chosen half for $4\mid m$. For $v_2(m)=1$ it can be halved in each half, since fixing the binary digit cuts the starting uniform class mass in two and leaves the other coordinates unchanged. The mean of the sums for the two choices is bounded by the larger sum. Thus the same maximum over one choice of half always suffices for the unlisted moduli. Apply it after weighting the tests and use the reciprocal bounds grouped by divisibility by 3 and $\gcd(m,385)$ from `low.remainders`.

## Sharing the high charges

Use the 96 reference cells $i=(a,b,c,d,e)$ with masses $\mu_i$ of Note 7. Let $i_*=(1,b,c,d,e)$ and $i_0=(a,0,c,d,e)$. Write $X_{z,i}$ for the conditional charge on the **whole region** before multiplying by its free profile. The reference law is independent of the three caps for the low stages, by Notes 7 and 16. The caps affect the coefficients of $\mu_i X_{z,i}$ in each test. The upper profile on a coarse cell is the maximum of the occupied fractions on its refinements. In a half test this profile vanishes at $a=1$ since the binary width is at most $1/4$.

Fix an even region $z$, a high stage $q$ and a realization of all reference ranks with $T_2\ge1$. Write $A$ for the active sum from compatible classes of binary valuation one. It is independent of the value of $T_2$ in this range. Write $B_u$ for the active sum from the other compatible classes assigned to half $u$. Both $B_u$ vanish at $T_2=1$. Compression within a half uses the same rank thresholds for these classes since the widths $2^{-v_2(m)}$ are measured in the full binary coordinate.

Set $h=h_q$ and write
```math
 d_0=h(A+B_0)-h(A),\qquad
 d_1=h(A+B_0+B_1)-h(A+B_0).
```
The charge in half $u$ is bounded by $h(A)+d_u$. For half 1 this uses increasing differences. Each $d_u$ is nonnegative and nondecreasing in **every rank**, since $A,B_0,B_1$ are nondecreasing and $h(x+y)-h(x)$ is nondecreasing in both nonnegative arguments. The two increments sum exactly to the whole charge less $h(A)$.

Write $D_{u,z,i}$ for the conditional expectation of $d_u$ in cell $i$, summed over high stages. The ranks are independent. Comparable cells can be coupled by keeping the unchanged ranks identical and raising the changed ranks. Thus the $D_u$ are nondecreasing in the cell coordinates and
```math
 D_{0,z,i}+D_{1,z,i}=X_{z,i}-X_{z,i_*}.
```
At $b=0$ only classes prime to 3 are active, so each $D_u$ is shared across the three even regions at that cell. For the separate tests it suffices to use the following upper charges.

| Test | Charge before the profile and change of law |
|---|---|
| Whole region | $X_{z,i}$ |
| Half 0 | $X_{z,i_*}+D_{0,z,i}$ |
| Half 1 | $X_{z,i}-D_{0,z,i}$ |

These inequalities preserve the same whole-region $X$ for every test. In particular the 96 cell estimates on the whole regions still apply.

## Certificate

The [certificate](cert.json.gz) has 287 region tests tagged `p`. The arguments are the region, half (2 means the whole region), the three caps in thousandths, the singleton prime, the target bit of Note 16 and the order of the 517 listed labels involving 5, 7 or 11. Each is paired with a positive integer multiplier. There are also 118 `H` records adding nonnegative multiples of the shape inequalities of Note 7 §5.

A `d0` record with indices $z,i,j$ adds a nonnegative multiple of $\mu_j(D_{0,z,j}-D_{0,z,i})$ for $i\le j$. A `d1` record adds a nonnegative multiple of the corresponding difference of $D_1$. Its stored multiplier is negative because the checker substitutes $D_0-X+X_{i_*}$ for $-D_1$. A null lower index means zero. Of these records 74 are for $D_0$ and 97 for $D_1$. Any remaining coefficient of $\mu_i D_{0,z,i}$ is bounded using $0\le D_{0,z,i}\le X_{z,i}$.

The final coefficients multiply $\mu_i X_{z,i}$. Use the [two maxima at 375](../case375/README.md#verifying-a-weighted-test) without assignment masks. More explicitly, on each cell with $b>0$ the common component is $X_{z,i_0}$, shared in its parity. Bound the remaining nonnegative specific charges by their largest coefficient $\rho_i$ with zero included. By Note 7 §6 this costs $\rho_i(K_i+e_i)$ less $\rho_i$ times the common components with mass $\mu_i$. The checker converts the resulting common coefficients to mass $\mu_{i_0}$ by the ratio of the two masses. Now use the larger remaining common coefficient with zero included for each cell with $b=0$. Charge the total error once at the largest final cell coefficient.

The weighted demand less all upper charges, divided by the sum of the test multipliers, exceeds $0.000014853845160$. This contradicts the necessary inequalities for every choice of high charges.

Run `python3 -B check.py "$NOTE25"` with the extracted absolute path as for the [375 calculation](../case375/README.md#replay). If the archive's integer accelerator has been built, `--fast` selects it. Both versions use exact arithmetic and give the [same output](replay.txt). The check relies on the stated external estimates.
