# Excluding the signature (0, 11) in configuration 339

**Fahd AfwAllah** · 26 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** We assume the rank comparisons, 96 cell bounds, assignment bounds and low remainders used in the [binary half proof](../halves339/README.md) from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all the external estimates.

Consider a covering by distinct moduli $m=p-1$, $p\ge5$ prime, in configuration 339. In translated coordinates the initial residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 and the residue at 10 is even. **The classes at 36 and 72 cannot have the signature of $(0,11)$.** This excludes 36 pairs with no bound on the largest modulus.

## Domain

The [initial tests](../case339/README.md) and [extension at 22](../adaptive339/README.md) require even residues at 22, 28, 30, 40, 42, 60 in addition to 10. For the proposed signature, [60 has residue 0 modulo 4](../cut60/README.md). These are the only extra restrictions we need.

Remove the first five classes, then the classes at 36 and 72. At 36 take any residue divisible by four. The odd positions before removing 72 have residue 11 or 35 modulo 36. Accordingly the odd class at 72, which must meet them, has residue 11, 35, 47 or 71. The resulting $9\cdot4$ pairs give the signature in [the earlier count](../mandatory339/README.md). We will compare the half profiles as well.

Use regions $z=3s+j$ of parity $s$ and residue $j$ modulo 3. In the even regions use half 0 for residues 0 modulo 4 and half 1 for residues 2 modulo 4. In the representative the remaining sizes modulo 144 are

| Region | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Whole | 17 | 21 | 21 | 0 | 0 | 6 |
| Half 0 in even regions | 8 | 12 | 12 | | | |
| Half 1 in even regions | 9 | 9 | 9 | | | |

For each of the 36 pairs, the [checker](check.py) matches the compressed profiles and all individual pure prices to this representative by the same permutation of the three even regions in both halves and in the whole. The odd records agree without permutation. This transports all weighted tests by permuting the region assignments. In particular either choice of half for 28 or 40 is preserved.

## Proof by weighted comparisons

Use the [combined whole and half tests](../halves339/README.md#combining-the-tests) on the domain just described. This application removes no class at 108. The remaining pure moduli, including 96 and 108, receive individual prices on each actual domain of the test. The tests allow all distributions of high charges satisfying the same inequalities. In particular an assignment mask is used on the whole charges after eliminating the binary increments. Every mask comes from the original comparisons at [375](../case375/README.md#verifying-a-weighted-test).

First specify the two halves for 28 and 40. Index a tree by twice the half at 28 plus the half at 40. Each tree allows all three even regions for 30, 42 and 60, with the half at 60 fixed to 0. For 66 and 96 allow the three even regions and region 5. Missing classes at 66 or 96 can be inserted, and classes serving only empty regions may be moved since those regions are already covered by the removed classes. At a branching node the checker requires a child for every available choice, apart from the interchange of regions 1 and 2 while neither has previously been distinguished. At a leaf the summed prices are maximized over all remaining assignments. No restriction is imposed by the [earlier requirement on one of four pure classes](../mandatory339/README.md).

The table gives the least positive normalized margin multiplied by $10^{15}$ and rounded down.

| Half at 28 | Half at 40 | Leaves | Region tests | Assignment bounds | Minimum |
|---|---|---:|---:|---:|---:|
| 0 | 0 | 4 | 424 | 4 | 25896204939 |
| 0 | 1 | 11 | 1068 | 15 | 4125219934 |
| 1 | 0 | 6 | 731 | 11 | 6025983631 |
| 1 | 1 | 6 | 686 | 9 | 3006604491 |

The strict inequalities exclude the proposed signature.

## Replay

Set NOTE25 and prepare the integer accelerator as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
python3 -B geometry.py "$NOTE25" --fast
python3 -B audit.py "$NOTE25" --fast
~~~

Compare [the verifier output](replay.txt), [the explicit geometry counts](geometry.txt) and [the second calculation](audit.txt). The latter shares the low price routine, enumerates assignments modulo 12 and re-evaluates the charge with $D_1$ as independent increment. Omitting the flag selects the slower pure Python low prices.

The optional [search](search.py) uses the [priorities dependencies](../priorities/README.md#replay). For example, to search both halves equal to 1, run

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/tree11.json.gz 3
~~~

Use indices 0, 1 and 2 for the other three trees. The supplied tree at index 1 was assembled from four runs with additional arguments `30=0`, `30=1 42=0`, `30=1 42=1` and `30=1 42=2` respectively. The [starting list](seeds.json.gz) contains candidate masks and ordered tests. Search outcomes may depend on the solver and iteration limits. The proof uses the supplied certificate and integer and rational checks only.
