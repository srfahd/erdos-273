# A necessary odd class at 88 and a restriction at 66

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [previous word reduction](../whole389/README.md#adaptive-choice-of-caps) and the [combined high estimates](../high389/README.md) with the external numerical and high-stage hypotheses of Sergio Pérez. Consider a finite cover of all integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. A private point belongs to just one class of that cover. Write $a_m$ for the residue at $m$. In case 389 take

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2 .
```

Assume one of the following twelve pairs.

| Residue at 36 | Residues at 72 |
|---:|---|
| 10 | 6, 22, 30, 70 |
| 22 | 6, 30, 46, 70 |
| 34 | 6, 22, 30, 46 |

By the [earlier result](../routes389/README.md), 30, 42 and 60 are necessary with residues 3 or 5 modulo 6. Let $R_0$ be the progression of 30 modulo 6 and $R_1$ the other of these two progressions.

* **If 30 and 42 agree modulo 6**, 88 must occur with an odd residue and a private point. The class at 66 must lie in $R_1$ and have a private point. The class at 22 has a private point in $R_1$. Among the private points of 22, 66 and 88 in $R_1$ there are **at least three distinct residues modulo 88**.
* **If 22 is absent or even**, 42 and 66 both lie in $R_1$, and 66 has a private point. If 60 is also in $R_1$, 88 must have an odd residue and a private point.

The second statement is strengthened by [a further comparison at 108](../rows103/README.md). These are restrictions within the twelve-pair family.

## Sixteen exclusions

Use the [transformed regions](../routes389/README.md#proof) indexed by $z=3(x\bmod2)+(x\bmod3)$. Regions 0 and 1 are the images of $R_0,R_1$ on the transformed even parity. Regions 3 and 5 are the two small regions. The sizes after the seven frame deletions are $24,24,0,4,0,6$ modulo 144. The fixed labels 10, 28 and 40 serve the transformed even parity. A word records 30, 42, 22, 60, 66, 70 and 88 in order. A modulus prime to 3 pays in both regions of its parity, coded 0 or 3. For a modulus divisible by 3 its digit gives the one region charged. Missing classes and those hitting no free point may be charged nominally. A dot in a filename accepts either large region for 60.

For each word first decide the region of 162. For some words decide that of 486 as well. A small destination means 3 or 5. A missing class can be assigned a small destination. The [first verification](replay.txt) makes every required choice explicitly, and the [second verification](confirm.txt) maximizes prices over the permitted destinations within each file.

| Group | Words | Files | Tests | Shape records | Checks | Minimum scaled margin |
|---|---:|---:|---:|---:|---:|---:|
| `000.103` | 2 | 3 | 447 | 462 | 8 | 75,158,109,783 |
| `0001000` | 1 | 3 | 450 | 478 | 4 | 18,923,919,683 |
| `013.003` | 2 | 3 | 226 | 470 | 8 | 8,223,637,645 |
| `013.300` | 2 | 3 | 230 | 477 | 8 | 62,929,707,125 |
| `013.500` | 2 | 3 | 222 | 455 | 8 | 28,195,121,701 |
| `013.000` | 2 | 5 | 457 | 822 | 20 | 46,768,547,552 |
| `013.303` | 2 | 5 | 364 | 823 | 20 | 3,006,310,251 |
| `013.503` | 2 | 5 | 391 | 831 | 20 | 2,181,924,583 |
| `0131103` | 1 | 5 | 590 | 776 | 10 | 6,541,646,163 |

In the first five groups `r0` and `r1` remove 162 in the indicated large region, while `c35` charges 162 in a small region. The label 486 is unrestricted. In the last four groups `0` and `1` again remove 162 and leave 486 unrestricted. For `S0` and `S1` charge 162 in a small region and remove 486 in the indicated large one. For `SS` charge both in small regions. No case removes two rows at once. All cases retain the full prices of 70 in both large regions and allow every placement at 210.

## Why one row suffices

For $m=162$ or $486$, write $m=2N$ where $N=81$ or $243$. The large region containing this class is full before its removal. On the grid of period $16N$ delete one row modulo $N$ in that region, omitting $m$ from the list of pure labels. Every retained point must be covered by the other labels. This changes their mixed and high prices as well as the demand.

The position of the deleted row has no effect. If $r$ is its transformed residue modulo $m$ in region $z$, translate the ternary coordinate there by $4z-r$, keeping every other prime coordinate fixed. This is a multiple of 3, so the region is unchanged. For even moduli divisible by 3 the action is uniform within each residue modulo 6. For even moduli prime to 3 it leaves the relevant digits unchanged. It therefore preserves congruence partitions at every allowed modulus. The large regions are full and neither small region moves. This gives representative $4z$ modulo $m$. The [finite check](audit.txt) tests all 216 possible rows and 19,872 pure-label maxima on the two grids.

Each large row has eight columns modulo 16. Of the $N/3$ rows in the selected region exactly one is lost. After ordering rows by width the fraction occupied at ternary rank one is $17/18$ for 162 or $53/54$ for 486, at every binary rank. At rank zero it is zero, and from rank two on it is one. The other regions have the same compressed profiles as before. In a region where no label is removed we use its actual grid, lifted if needed. No independent placement of one label in two incompatible regions is allowed.

## The weighted inequality

Apply the [whole-region comparison](../wide389/README.md#whole-region-comparisons) on the grid just constructed. Each `p` record specifies a region, the whole-region marker 2, three caps in thousandths, singleton 5, target index 0 for 7 and an order of the 517 mixed labels. Compute the demand and the [mixed and pure prices](../rederive339/README.md#3-derivation-of-the-low-prices) on that grid. Charge each listed label at its most expensive permitted destination after summing prices with the supplied weights. The 16 remainder groups and the 96 high cells use the [same elimination](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them) with the combined table and common error. Each `H` record pays for a first or mixed shape inequality. The weights and orders are stored in the gzip files.

Subtract all upper charges from the weighted demand, divide by the sum of the test weights, multiply by $10^{15}$ and round down. A cover requires a nonpositive result. All 106 checks are positive. The independent computation takes the minimum for each file. This agrees with the first minimum in 18 files and exceeds it by one unit in 17. The [rounding calculation](rounding.txt) separates the first calculation's downward rounding of demand and upward rounding of the remainder and high coefficients. Their total effect is less than one unit per file.

The [enumeration](frontier.txt) leaves 21 of the preceding 37 words at this stage. In the agreement branch only `0000100` and `0001100` survive. In particular removing a redundant 88 or a redundant 66 would give a forbidden word by assigning code 3 to the deleted class. Both classes therefore have private points. Also 22 is odd by the preceding reduction. If 22 is absent or even, the three possibilities at this stage are `0130100`, `0130103` and `0131100`. They give the second assertion by the same deletion argument.

## An exchange in the agreement branch

Work in the original coordinates and assume 30 and 42 agree. Write $A,B,C$ for the residues modulo 22 of 22, 66 and 88 respectively. Both $B$ and $C$ differ from $A$, since 22 divides both moduli and both classes have private points. Remove these three classes. Call an uncovered point a gap. All gaps are in $R_0$ or $R_1$, since all three classes are odd and 6 already covers 1 modulo 6. A residue modulo 22 in either region specifies one class modulo 66 by the Chinese remainder theorem.

There must be a gap over $A$ in $R_1$. Otherwise put 22 over $B$, put 66 over $A$ in $R_0$, and restore 88. This covers all gaps and puts 66 in the forbidden region. Thus 22 has a private point in $R_1$.

There must also be **at least two distinct gap residues modulo 88 outside $A$ in $R_1$**. Otherwise restore 22, put 66 over $C$ in $R_0$ and use 88 on the sole remaining residue in $R_1$, or omit it if none remains. This is again impossible. Each replacement preserves the frame and the coincidence at 30 and 42.

* If $B\ne C$, the three classes are disjoint. Every gap is an original private point, proving the bound of three. If 88 has no private point in $R_1$, the two residues outside $A$ there are over $B$. In this case gaps over $A$ must occupy at least two residues modulo 88 across the two regions. Otherwise use 22 over $B$, 66 over $C$ in $R_0$ and 88 on the sole residue over $A$. Counting a private point of 88 over $C$ gives at least five distinct private residues globally.
* If $B=C$, the same argument with 22 over $B$, 66 over $A$ in $R_0$ and 88 covering the remaining part of $A$ in $R_1$ requires two residues over $A$ in $R_1$. These are private for 22. Of the two gap residues over $B$ there, at most one also belongs to 88, giving a third private residue. A private point of 88 must lie in $R_0$ and gives a fourth globally. There must also be a private point of 22 in $R_0$. Otherwise 22 over $B$ and 66 over $A$ in $R_1$ would suffice with 88 absent.

The [finite exchange check](exchange.py) enumerates subsets of the possible gap positions by region and residue modulo 88. It treats shared points separately when $B=C$. A gap position means there exists an uncovered integer in that residue. No assumption of an entire uncovered progression is needed.

## A finite limitation of the whole-region method

The [reused weights](reuse.csv) give a first diagnostic. On the original 144-grid, with 162 and 486 allowed in either small region, reprice all 35 files above and the [72 earlier systems](../whole389/README.md#unsuccessful-probes). Restore any deleted label before charging it. In every one of the 21 words the largest of the 107 resulting margins is negative. An [adaptive search](probes.csv) also gives negative objectives in these 21 trials. These experiments alone say nothing about the feasibility of a covering.

For the two remaining agreement words there is a stronger statement. Take the untrimmed grid and the same individual pure prices, with **both 162 and 486 in region 5**. Allow fractions for the remaining unfixed placements, imposing one common distribution per label across all tests. Fix singleton 5 and target 7. In each region take all cap triples occurring there in the 35 files and add the Cartesian product of the following lists in thousandths.

| Prime | Choices |
|---|---|
| 5 | 0, 200, 248, 400, 449, 600 |
| 7 | 0, 143, 163, 286, 306 |
| 11 | 0, 91, 99, 182, 196, 273, 286 |

**No nonnegative combination of these tests, even with arbitrary mixed orders, can exclude either word in this relaxation.** The claim allows the high-cell and first and mixed shape inequalities above. It is specific to these locations, caps and prices. In particular it does not cover joint union costs, integral assignments or deletions before compression.

The two [rational points](points.json) use denominator $10^{11}$. Each low label or remainder group distributes a total weight one among the allowed destinations. A label prime to 3 contributes its parity weight in both regions of that parity. The conditional high charges $X_{zi}$ obey all the shape inequalities. At ternary rank zero the baseline is common across a parity. Write $b(i)$ for the cell obtained by replacing the ternary rank by zero and $\mu_i$ for the reference mass. For every cell the check verifies

```math
\mu_i\left(X_{0,b(i)}+X_{3,b(i)}+\sum_{z\in\{0,1,3,5\}}(X_{zi}-X_{z,b(i)})\right)\le K_i/10^{16}.
```

Here $K_i$ is the integer table entry. The common error can be taken zero. Give regions 2 and 4 their parity baseline in every ternary rank. This respects the shapes and adds zero excess.

Fix a region and caps. Let $L$ be the [real supermodular mixed loss](../barrier389/README.md#all-mixed-orders). For two adjacent labels $a,b$ with local weights $p\ge q$ after a prefix set $A$, the weighted cost in order $b,a$ minus the cost in order $a,b$ is

```math
(p-q)\bigl(L(A\cup\{a,b\})-L(A\cup\{a\})-L(A\cup\{b\})+L(A)\bigr)\ge0 .
```

Sorting by decreasing local weight therefore minimizes the real cost. For a nonnegative marginal with upward-rounded integer price $f$ at scale $10^{16}$, use $\max(0,f-1)/10^{16}$ as a lower bound. This avoids any assumption of supermodularity after rounding. The [exact check](obstruction.txt) compares the resulting total price, including pure, remainder and high terms, to demand. There are 349, 427, 409 and 400 tests in regions 0, 1, 3 and 5. All 1,585 inequalities per word hold strictly, with the following minimum price surpluses rounded down at scale $10^{15}$.

| Word | Labels with split weights | Minimum surplus |
|---|---:|---:|
| `0000100` | 61 | 8,630,530,722 |
| `0001100` | 74 | 50,707,799,285 |

An [independent calculation](confirm_points.txt) on the original coordinates uses unrounded individual pure costs and recovers both scaled minima. A nonnegative linear combination of valid test inequalities cannot yield a contradiction at a feasible point. The split placements are essential to the scope of this argument. Neither point supplies a cover.

## Reproduction

Set `NOTE25` and `UPDATE` using the [input instructions](../choice389/README.md#replay). Use Python with assertions enabled in this directory. The first replay and both price diagnostics accept the optional `--fast` flag when the integer accelerator is available.

~~~sh
python3 -B audit.py
python3 -B frontier.py
python3 -B exchange.py
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu rounding.py "$NOTE25" "$UPDATE"
python3 -Bu reuse.py "$NOTE25" "$UPDATE"
python3 -Bu obstruction.py "$NOTE25" "$UPDATE"
python3 -Bu confirm_points.py "$NOTE25" "$UPDATE" 4
~~~

The optional [search](search.py) uses the [numerical dependencies](../priorities/README.md#replay) and the compiled `quick.so` there. It takes the saved caps and orders as a starting set and recomputes all prices and multipliers. The first command restarts the difficult `013.503` branch with 162 removed in region 1. The next two run the 21 probes and reconstruct candidate fractional points. Floating-point trajectories can differ across versions. Only the exact checks enter the results above.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" 1 013.503:8
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" SS probe
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" SS points
~~~
