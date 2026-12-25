# An integral assignment survives the finite menu at (11, 0)

**Fahd AfwAllah** · 26 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Finite obstruction.** The [point](point.json) satisfies 130 tests of the binary comparison, all 160 assignment masks under the permitted permutations, the 96 cell budgets and the shape and increment constraints below. All 549 listed assignments are integral at the tested level. Thus even exhaustive branching on those assignments, using only these inequalities, cannot exclude this point. It gives no covering system. A further cap choice already rules out the point with its supplied high charges. The question of feasibility with different high charges remains separate.

This statement concerns a finite system of inequalities, using the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) as numerical input. Its relevance to coverings assumes the comparisons and estimates in [the binary proof](../binary339/README.md) and [the weighted comparison](../case375/README.md#verifying-a-weighted-test). We have not independently derived all of those estimates.

## The point

Use translated coordinates in configuration 339. Remove the classes of residues 1, 1, 3, 2, 5, 11, 0, 35 at 4, 6, 12, 16, 18, 36, 72, 108 respectively. Work modulo 432. A region $z$ specifies parity $s$ and residue $j$ modulo 3 by $z=3s+j$. For even regions half 0 specifies residue 0 modulo 4 and half 1 specifies residue 2 modulo 4.

| Domain | Region 0 | Region 1 | Region 2 | Region 5 |
|---|---:|---:|---:|---:|
| Whole | 57 | 63 | 63 | 8 |
| Half 0 | 30 | 36 | 36 | |
| Half 1 | 27 | 27 | 27 | |

In `placements` the triple for a label gives its unit weight at scale $10^{10}$, its region or parity block, and its half code. A label prime to 3 specifies only a block, recorded as 0 or 3. Code 2 means no choice of half. A label of binary valuation one contributes to both compatible halves. Among the even labels 30 and 60 serve region 1, while 42 and 66 serve region 2. Labels 28 and 60 use half 0, and 40 and 88 use half 1.

The conditional high charges `x` and the increment $D_0$ in `dv` have scale $10^{14}$. Errors `e` have scale $10^{16}$. The [checker](check.py) uses the tables and exact support calculations of [the priorities check](../priorities/barrier.py). It checks the common terms, cell bounds, error budget, nonnegativity, first and mixed shape inequalities, and every allowed permutation of each mask. For $i=(a,b,c,d,e)$ put $i_*=(1,b,c,d,e)$. Set

```math
 D_{1,z,i}=X_{z,i}-X_{z,i_*}-D_{0,z,i}.
```

Both increments are nonnegative, nondecreasing in every rank and common across the three even regions at $b=0$. Each test charges $X$ on the whole region, $X_{i_*}+D_0$ on half 0 or $X-D_0$ on half 1, with its own occupied profile and cap multipliers.

## Low prices and the finite menu

Apply each of the 13 constant choices in `caps` to each of the ten nonempty domains in the table. These are the distinct tuples of three cap numerators, singleton and target in the [starting list](../enclosed339/seeds.json.gz), with cap denominator 1000. No adaptive schedules are used. Order the assigned labels first. Their ordered marginals telescope to the joint low charge. By supermodularity every other order prices this sublist at least as highly. For a lower bound subtract one unit at scale $10^{16}$ from each rounded-up marginal in that prefix. Omit the unlisted low remainder entirely.

Use the individual pure maxima on each domain, with the [six-label deduction](../even339/README.md#keeping-the-six-label-deduction-after-changing-the-domain). Here the deduction occurs only in region 0. The classes at 96, 256 and 768 use half 1 and 192 uses half 0. Both 162 and 486 use region 0. Enlarge only the domain for this union to the rectangle before removing 72. Within each half or the whole region the binary and ternary coordinates in that rectangle are independent. For a compatible binary label $m$ the individual price is $1/m$, or $1/(3m)$ for 256. A compatible ternary label $n$ has price $k/(8n)$, with $k=4,3,7$ for half 0, half 1 and the whole region respectively. The checker verifies these are also the maxima in the reduced domain. The ternary class occupies the fraction $6/n$ of the rows. Subtract the product of this fraction with each compatible binary price. This gives the same product deduction as in the even-even comparison, including the factor $2/(mn)$ for 256.

The minimum lower bound for price less demand, rounded down at scale $10^{15}$, is **25306895428**.

## A test beyond this menu

In region 1, half 0 take caps $(600,163,182)/1000$, singleton 5 and target 0. This time use the rounded-up prices directly, and include the full unlisted upper bound. For each group in `low.remainders()` with radical $r$ multiply its bound by the product of $(1-\delta_p)^{-1}$ over $p$ dividing $r$. Even granting all these terms to this test gives an upper bound on price less demand of **−1339703159079** at scale $10^{15}$ rounded up. This rejects the specified point. A new search can redistribute the high charges.

## Replay

Set NOTE25 to the extracted absolute path as for the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

Compare [the output](replay.txt). Omit `--fast` for the slower pure Python low prices. The certificate consists of the point itself and needs no optimization software.
## The fixed point fails on a smaller domain

The point above is feasible for the specified list of tests. One more test already excludes its particular assignment of charges. It uses the same caps $(449,306,273)$ in thousandths, singleton 5 and target bit 0, after removing five more classes first.

Consider region 0, half 1. Its binary residue is 2 modulo 4 and its ternary residue is 0 modulo 3. In the Chinese remainder coordinates modulo $256\cdot243=62208$ the class at 16 leaves 48 columns. All 81 rows are available since the class at 72 is in the other half. In the proposed assignment the classes at 96, 256, 768 remove at most 8, 1, 1 columns respectively. Their ternary conditions, if any, are already fixed in this region. Those at 162 and 486 remove at most 3 and 1 rows across all these columns. Hence a remaining rectangle with 38 columns and 77 rows can be selected. This argument allows overlap within each group.

A covering must cover the selected rectangle after omitting these five classes. Apply the [binary comparison](../binary339/README.md#sharing-the-high-charges) and [domain transfer lemma](../case375/README.md#domain-transfer-lemma) on it. In [the program](crop.py), $A$ is a canonical rectangle with the same sorted widths, used only for the demand, the low profiles and the upper profile on the 96 high cells. Its digit addresses need not be the actual ones. For every other pure class retain its individual maximum on the original larger domain $U$. This gives an upper bound valid for the actual rectangle. Use the fixed high charges $X-D_0$ in this half. Round the listed low prices up and charge the full unlisted low remainder to this one test.

In units of $10^{-15}$ the upper price without this remainder falls short of demand by at least 2142898429890. The whole remainder costs at most 454600054842 in the same units. The [exact check](crop.txt) gives a deficit of at least $0.001688298375049$. The additional test rules out this particular point. Other distributions of high charges would require their own bounds.

~~~sh
python3 -B crop.py "$NOTE25" --fast
~~~

## Redistributing the charges after the extra test

Keep all 549 assignments, the domain and the 13 original choices. Replace only `x`, `dv` and `e` with [a second set of rational charges](charges.json). The checker requires exactly these three keys, so no change of a low assignment or cap is possible. It verifies all the same shape, cell, mask, increment and budget inequalities.

For the additional test in region 1, half 0 at $(600,163,182)/1000$, use the lower estimate of the listed price as in the original 130 tests. Omit the unlisted low remainder. The [replay](redistribute.txt) gives lower bounds of $936088351$ on the minimum slack in the first 130 tests and $950371242$ on the extra slack, at scale $10^{15}$ rounded down. Thus **the same assignments survive all 131 tests after the high charges change**.

The smaller rectangle in region 0, half 1 still rules out these particular charges. Its [new deficit](recrop.txt) is at least $0.001282741167735$ even after allowing the full unlisted remainder. Excluding every possible redistribution requires a further argument.

~~~sh
python3 -Bu check.py "$NOTE25" --fast --redistribute
python3 -Bu crop.py "$NOTE25" --fast --redistribute
~~~

The [reduced-domain calculation](../domain110/README.md) now gives that further argument. It excludes the family containing both examples for arbitrary admissible high charges and leaves the placement at 66 free as well.
