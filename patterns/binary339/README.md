# Separating binary rows in configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** We use the rank comparisons of Notes 7 and 16, the low remainder of Note 8 and the 96 high cell bounds from the [Pérez Notes 1–25 archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all these inputs. The calculation uses no assignment deductions from the archive and assumes no previous eliminations on the list of cases.

This excludes a family containing the [mode 3 obstruction](../priorities/README.md). The residues at 432, 576 and 768 are free. The argument specifies only the first few digits at six further pure moduli. Other assignments and other initial residues in case 339 remain open.

## Statement

In translated coordinates, assume $(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5)$. A region $z$ fixes parity $s$ and residue $j$ modulo 3 with $z=3s+j$. Impose the following additional conditions on any of the indicated classes that are present.

* The classes at 36 and 72 are odd.
* The classes at 10 and 22 are even.
* The classes at 30, 42 and 66 lie in regions 0, 1 and 2, respectively.
* Six pure moduli satisfy the table below.

| Modulus $m$ | 96 | 108 | 162 | 192 | 256 | 486 |
|---|---:|---:|---:|---:|---:|---:|
| $a_m$ modulo the indicated divisor | 2 | 8 | 4 | 10 | 2 | 2 |
| Divisor | 12 | 12 | 6 | 12 | 4 | 6 |

Under the stated inputs **these conditions exclude a covering**. All higher digits are arbitrary. Every other eligible modulus is unrestricted. In particular there is no bound on the largest modulus. The previously feasible numerical point fails the new necessary inequalities, even if its high charges are replaced by any other charges satisfying the indicated bounds.

## Selecting rectangles of free positions

Use period $n=2^8 3^5=62208$. In the Chinese remainder coordinates call each residue modulo 256 a column and each residue modulo 243 a row. Remove the five initial classes, the classes at 36 and 72 and the six in the table. We may select any subset of the remaining domain since a cover still has to cover this subset. A missing class in the table or at 36 or 72 can be inserted with the specified low digits.

In odd regions only region 5 has survivors after the initial five classes. Its binary coordinate is 3 modulo 4 and its ternary coordinate is 2 or 8 modulo 9. The odd class at 36 meets at most one of these two row groups. In the other group the class at 72 removes at most half the columns. Select 32 columns and all 27 rows of that group. For example, $(a_{36},a_{72})=(11,35)$ leaves exactly the columns 7 modulo 8 and the rows 8 modulo 9.

Each even region is split into two halves indexed by $u=0,1$ according as the residue modulo 4 is 0 or 2. Initially all 81 rows have 64 columns in half 0 and 48 columns in half 1, accounting for the class at 16. In half 1 the class at 256 removes at most one column in each region. Classes at 192 and 96 remove at most 4 columns in region 1 and 8 columns in region 2, respectively. All these column removals are independent of the row inside the indicated region. The class at 162 removes 3 rows in region 1 and the class at 486 removes one row in region 2, in each case across both halves. Finally 108 removes at most 9 rows in half 0 of region 2.

Thus we may choose rectangles of these dimensions with the row set for half 0 contained in that for half 1.

| Region | Half 0 | Half 1 | Whole |
|---|---:|---:|---:|
| 0 | $64\times81$ | $47\times81$ | 8991 |
| 1 | $64\times78$ | $43\times78$ | 8346 |
| 2 | $64\times71$ | $39\times80$ | 7664 |

In particular the sorted list of row widths depends only on this table, both in each half and in their union. The checker uses a canonical domain with these same sorted widths. It uses no information about the particular higher digits of the selected rows or columns.

## Pricing the low moduli

Use tests on whole regions as well as tests on their halves. All masses refer to the full period. For each test separately use the occupied profile after compressing the binary coordinate and then the ternary coordinate as in Note 7 §3 and the [change of domain at 375](../case375/README.md#recomputing-the-free-set). The caps at 5, 7 and 11 may differ between tests. For listed labels involving 5, 7 or 11 use the ordered marginal prices of Note 16 with this test's profile. The sublist argument applies within each test.

For any remaining listed pure modulus $m=2^a3^b$ its class in a rectangle of size $w\times h$ has mass at most

```math
 \frac1m\min\!\left(1,\frac{2^a w}{256}\right)
          \min\!\left(1,\frac{3^b h}{243}\right).
```

Indeed, conditional on the class, its binary residue is uniform on $\max(1,256/2^a)$ columns and its ternary residue is independently uniform on $\max(1,243/3^b)$ rows. In the whole even region take the sum of the two bounds for $a=1$ and their maximum for $a\ge2$.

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

The [certificate](cert.json.gz) has 337 region tests tagged `p`. The arguments are the region, half (2 means the whole region), the three caps in thousandths, the singleton prime, the target bit of Note 16 and the order of the 517 listed labels involving 5, 7 or 11. Each is paired with a positive integer multiplier. There are also 81 `H` records adding nonnegative multiples of the shape inequalities of Note 7 §5.

A `d0` record with indices $z,i,j$ adds a nonnegative multiple of $\mu_j(D_{0,z,j}-D_{0,z,i})$ for $i\le j$. A `d1` record adds a nonnegative multiple of the corresponding difference of $D_1$. Its stored multiplier is negative because the checker substitutes $D_0-X+X_{i_*}$ for $-D_1$. A null lower index means zero. Of these records 61 are for $D_0$ and 99 for $D_1$. Any remaining coefficient of $\mu_i D_{0,z,i}$ is bounded using $0\le D_{0,z,i}\le X_{z,i}$.

The final coefficients multiply $\mu_i X_{z,i}$. Use the [two maxima at 375](../case375/README.md#verifying-a-weighted-test) without assignment masks. More explicitly, on each cell with $b>0$ the common component is $X_{z,i_0}$, shared in its parity. Bound the remaining nonnegative specific charges by their largest coefficient $\rho_i$ with zero included. By Note 7 §6 this costs $\rho_i(K_i+e_i)$ less $\rho_i$ times the common components with mass $\mu_i$. The checker converts the resulting common coefficients to mass $\mu_{i_0}$ by the ratio of the two masses. Now use the larger remaining common coefficient with zero included for each cell with $b=0$. Charge the total error once at the largest final cell coefficient.

The weighted demand less all upper charges, divided by the sum of the test multipliers, exceeds $0.000005056906467$. This contradicts the necessary inequalities for every choice of high charges.

Run `python3 -B check.py "$NOTE25"` with the extracted absolute path as for the [375 calculation](../case375/README.md#replay). If the archive's integer accelerator has been built, `--fast` selects it. Both versions use exact arithmetic and give the [same output](replay.txt). The check relies on the stated external estimates.

## Two audit paths

[geometry.py](geometry.py) checks all 648 odd choices of 36 and 72, the 8192 binary and 19683 ternary choices for the six projected classes, the nested row sets and the pure prices by a gcd count. [audit.py](audit.py) shares the low-price routine but enumerates the assignments modulo 12 and re-evaluates the final estimate with the second increment in place of the first.

~~~sh
python3 -B geometry.py "$NOTE25" --fast
python3 -B audit.py "$NOTE25" --fast
~~~

Compare [geometry.txt](geometry.txt) and [audit.txt](audit.txt).
