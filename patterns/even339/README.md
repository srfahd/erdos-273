# The even-even pairs in configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** In any cover in [configuration 339](../case339/README.md), at least one of the classes at 36 and 72 has parity **opposite** to that of 10. This removes all 225 even-even pairs remaining after the earlier tests in translated coordinates. The result uses the same rank comparisons, 96-cell estimates, assignment inequalities and remainder bounds as the [adaptive proof](../adaptive339/README.md), from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all the external estimates. There is no upper bound on the moduli and no prescribed vector of high charges.

## Setup and reduction

Work after translation by one unit, so that 10 is even and the residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 respectively. By the [seven root tests](../case339/README.md#seven-tests-before-splitting-the-placements) and the [adaptive test for 22](../adaptive339/README.md), classes at 22, 28, 30, 40, 42, 60 must be present and even. The classes at 36 and 72 are essential. Suppose both are even, with residues $a$ and $b$. By the [previous pair exclusion](../case339/README.md#a-restriction-for-36-and-72-together) both avoid the class at 16. The following conditions therefore hold.

```math
a\not\equiv2\pmod4,\qquad b\not\equiv2\pmod8,\qquad b\not\equiv a\pmod{36}.
```

The last condition follows since otherwise the class at 72 would lie inside that at 36.

Remove these two classes from the free domain modulo 144 and from the list of pure moduli. For each region $z=3s+j$ of parity $s$ and residue $j$ modulo 3 compute the compressed profile and all remaining individual pure prices. Sort the three resulting records within each parity. The [checker](check.py) enumerates the pairs and obtains exactly three signatures.

| Representative | Pairs | Even region sizes | Odd region sizes |
|---|---:|---|---|
| (0, 4) | 162 | 17, 19, 21 | 0, 0, 8 |
| (0, 6) | 54 | 15, 21, 21 | 0, 0, 8 |
| (0, 54) | 9 | 15, 21, 21 | 0, 0, 8 |

The last two rows have different profiles. In region 0 the sorted widths in the three rows modulo 9 are $7,5,3$ for the second row and $7,7,1$ for the third. Matching signatures suffice for the necessary inequalities. Within each parity, relabel the region-specific assignments and the entries of all tests by the matching permutation. The parity-wide assignments are preserved. In particular the markers at 28 and 88 that affect the caps have only binary requirements before the primes 5, 7 and 11. Their compressed activation depends on the binary rank alone in an even region. The [domain transfer lemma](../case375/README.md#domain-transfer-lemma) applies with the original precision modulo 144.

## Keeping the six-label deduction after changing the domain

The reduced region need not be a rectangle. To bound **only** the union of the pure classes from $`P=\{96,192,768,256\}`$ and $`Q=\{162,486\}`$, enlarge the even region back to the one before removing 36 and 72. Its mass is $M=7/48$, and its binary and ternary coordinates are independent. In this larger region let $X$ be the sum of the individual prices $1/m$ for compatible labels in $P$, using $1/(3m)$ for 256. Put $Y=\sum_{n\in Q}6/n$ over the compatible labels. In the rectangle the binary union covers mass at most $X$, and the ternary union covers a fraction at most $Y$ of the rows. Hence in the reduced region their union covers mass at most

```math
X+MY-XY.
```

This is a monotone enlargement of the set on which we charge that union. Independence is used only on the enlarged rectangle. The checker verifies in each representative and each even region that the individual pure prices in the reduced calculation are precisely the rounded-up values of $1/m$, $1/(3m)$ or $7/(8n)$ used here. Thus subtracting the exact product $XY$ from the sum of these rounded prices is safe. These individual prices are part of the signature, so the same comparison holds for every pair it represents. The other costs and the demand continue to use the reduced domain. The odd region needs no adjustment.

## Assignment trees

Insert 88 arbitrarily if absent, and split on its parity. Region 5 is inadmissible for 30, 42 and 60, whose prices there are set to zero. At each subsequent split the checker requires a child for every available region up to relabeling of unused, identical regions in the same parity. The repeated estimates use the [adaptive comparison](../adaptive339/README.md), including the exact maximization over assignments of the six pure labels. Each weighted test bounds all high charges allowed by the inequalities via the [two maxima and assignment bounds](../case375/README.md#verifying-a-weighted-test). In particular different branches may use completely different high charges.

| Pair | Parity of 88 | Leaves | Region tests | Adaptive tests | Minimum margin times $10^{15}$ rounded down |
|---|---|---:|---:|---:|---:|
| (0, 4) | even | 3 | 149 | 22 | 7382632343 |
| (0, 4) | odd | 3 | 187 | 22 | 5173933406 |
| (0, 6) | even | 10 | 413 | 121 | 211584652 |
| (0, 6) | odd | 13 | 596 | 113 | 2084518737 |
| (0, 54) | even | 1 | 69 | 19 | 831031774 |
| (0, 54) | odd | 1 | 57 | 7 | 5528592770 |

Every leaf has positive normalized demand less the upper prices. This excludes all three signatures under the stated inputs.

## Replay

Set `NOTE25` to the absolute path of the extracted `expanded/note-25` directory as in the [375 calculation](../case375/README.md#replay). Use Python 3.10 or later. Run here and compare with [replay.txt](replay.txt).

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

Omit `--fast` to use pure Python. The [certificate](cert.json.gz) has one tree per representative and parity in the format of the adaptive proof. Verification is separate from the optional [search](search.py), which uses floating point, the accelerator and the [priorities dependencies](../priorities/README.md#replay). To generate candidates in a new file, run

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-even339.json.gz
~~~

Solver choices may vary by platform. To check a new candidate place it under the name `cert.json.gz` beside a copy of the checker in a sibling directory.
