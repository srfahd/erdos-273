# The eight residual profiles in configuration 339

**Fahd AfwAllah** · 26 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

[Problem 273](https://www.erdosproblems.com/273) asks whether a finite covering of the integers can use distinct moduli $m=p-1$ with $p\ge5$ prime. **This is a partial result.** It concerns the case numbered 30 with odd 10 in the enumeration of [Sergio Pérez](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1), with 339 positions covered exactly once by the first six classes modulo 720. The conclusions assume the comparison results of Notes 7, 8 and 16 and the supplied high estimates, assignment inequalities and remainder bounds as detailed in the linked proofs. These inputs are external hypotheses. We have not independently derived all of them.

## Counting the remaining pairs

Write $a_m$ for the residue at modulus $m$. Translate by one so that 10 is even and the residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 respectively. By [the first seven tests](../case339/README.md) and [the adaptive test](../adaptive339/README.md), 22, 28, 30, 40, 42, 60 must occur with even residues. Both 36 and 72 are required. If a necessary class were redundant, removing it would contradict necessity.

There are $36\cdot72=2592$ possible pairs $(a_{36},a_{72})$. Exactly 760 contribute two nonredundant classes relative to one another and the five specified starting classes. The [first pair tests](../case339/README.md#a-restriction-for-36-and-72-together) remove 387. There are then 373 pairs in eight signatures. A signature matches the sorted compressed profiles and the individual pure prices, with sorting inside each parity. Arguments using extra information about intersections or halves require additional checks, given in the individual proofs.

| Representative | Pairs | New result |
|---|---:|---|
| (0,4) | 162 | [Excluded](../even339/README.md) |
| (0,6) | 54 | [Excluded](../even339/README.md) |
| (0,54) | 9 | [Excluded](../even339/README.md) |
| (2,11) | 36 | [Excluded](../mixed339/README.md) |
| (0,11) | 36 | [Excluded in all four combinations of halves](../enclosed339/README.md) using [residue 0 modulo 4 at 60](../cut60/README.md) |
| (11,0) | 54 | [40 disjoint from 16](../meet339/README.md) |
| (11,2) | 18 | [Excluded by splitting into halves](../halves339/README.md) after forcing [66 and 96 even](../parity339/README.md), [108 odd](../odd108/README.md), [both 28 and 60 have residue zero modulo 4](../cut339/README.md) |
| (11,35) | 4 | [The mode 0 family](../mode0/README.md) and [the mode 3 family](../binary339/README.md) are excluded |

The first four exclusions leave 112 pairs, all of which require [40 disjoint from 16](../meet339/README.md). The [two-half argument](../halves339/README.md) removes 18 more. The [four combinations of halves](../enclosed339/README.md) remove another 36. Neither proof requires the other. The [earlier restriction on an odd pure class](../mandatory339/README.md) is also checked separately.

## A necessary condition for every surviving placement

**The class at 36 has parity opposite to 10. Each of the three classes at 36, 40 and 72 is disjoint from the class at 16.** This statement is independent of the translation.

To see the last assertion for 36 and 72, write $a=a_{36}$, $b=a_{72}$ and use representatives in the standard ranges. The [enumeration](count.py) gives precisely the following 58 pairs after the six exclusions. A pair in this table means these tests leave it undecided. The table gives no construction of a cover.

| Signature | Conditions on $a$ | Conditions on $b$ | Pairs |
|---|---|---|---:|
| (11,0) | 11 or 35 | even, $b\not\equiv2\pmod8$ | 54 |
| (11,35) | 11 or 35 | $b\bmod36$ is the other of 11 and 35 | 4 |

An intersection with 16 would require $a\equiv2\pmod4$ or $b\equiv2\pmod8$, since the starting residue at 16 is 2. Neither occurs. This proves the claim.

The two new half arguments allow both halves of 40. In particular neither relies on the separate disjointness calculation at 40.

## Reduction to three representatives

This step acts on actual residue classes and applies to arbitrary sizes of the moduli. It has no numerical hypotheses beyond the indicated restrictions on the starting classes. We may assume simultaneously

```math
a_{10}=a_{22}=0,\qquad
a_{28}\equiv0\pmod7,\qquad a_{40}\equiv1\pmod5,\qquad
(a_{36},a_{72})\in\{(11,0),(11,6),(11,35)\}.
```

Take the least common multiple of 720 and all moduli in a proposed cover, and work in its prime-power coordinates. A permutation in each coordinate preserving congruence modulo every lower power carries a class to a class of the same modulus. Indeed the image is contained in the prescribed class and has the same size. For an odd prime the permutation may even depend on parity, because each allowed modulus is even and hence specifies parity. We use only parity-preserving changes at 2. Bijections on the whole period preserve coverage. In particular these changes need not arise from a single affine map on the integers.

Write $a=a_{36}$, $b=a_{72}$. The following changes to the first few digits are lifted by keeping all higher digits fixed.

* For odd integers, if $a=35$, interchange the residues 2 and 8 modulo 9. They agree modulo 3. This preserves the classes at 4, 6, 12 and 18, since 18 has residue 5 modulo 9. It sends the residue at 36 to 11, and if $b$ is odd it now has residue 35 modulo 36.
* If $b$ is odd and $b\equiv 7\pmod8$, toggle the binary bit of weight 4 on numbers congruent to 3 modulo 4. In either odd case the residue at 72 is now 35.
* For even $b$ take $t=0$ if $4\mid b$ and $t=6$ otherwise. On even numbers add $t-b$ to the residue modulo 9. If $b\equiv4\pmod8$, toggle the bit of weight 4 on numbers congruent to 0 modulo 4. The other possibilities are 0 and 6 modulo 8. This sends $b$ to $t$ and preserves the class at 16, which has residue 2 modulo 4.

Each binary toggle acts uniformly on a whole residue modulo 4, preserving all shorter binary prefixes. The assigned residues at 10 and 40 must differ modulo 5. Otherwise the class at 40 would lie in the class at 10, contradicting necessity of 40. Use a permutation of the first base-5 digit sending those residues to 0 and 1 respectively. At 11 and 7 translate the first digit so that the residues for 22 and 28 respectively have digit zero. These last changes do not affect any specified binary or ternary address. This proves the reduction.

[relabel.py](relabel.py) checks the finite digit maps. The 58 pairs map in groups of 36, 18 and 4 to $(11,0)$, $(11,6)$ and $(11,35)$ respectively. In particular the first two representatives have the same whole-region signature. The different binary halves of 72 matter for finer comparisons.

## How to verify

Prepare `NOTE25` according to the [archive instructions](../case375/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

This runs the initial restrictions, the previous pair tests, the new exclusions and their intermediate lemmas, plus the 96 masks for the mode 0 family. It uses [count.py](count.py) for the [arithmetic check](count.txt). A [second enumeration](independent.py) computes the pure list and the signatures independently, using only the standard library. The optional earlier mode 3 result is documented [separately](../binary339/README.md#two-audit-paths). Omit `--fast` to compute the low prices in Python. The multipliers are proposed in floating point. The replay uses integer and rational arithmetic. In particular the remaining high charges can be redistributed subject to the supplied inequalities, separately in each branch. The other starting configurations are outside this calculation.

## A diagnostic on the remaining representatives

The optional [probe](probe.py) fixes the following additional **trial choices**, with $z=3s+j$ encoding parity and residue modulo 3. They are hypotheses for three experiments. The argument above does not force any of these choices.

| Run | Pair | Residue at 108 | Regions at 30, 42, 60, 66 | Initial objective | After rounding |
|---|---|---:|---|---:|---:|
| 1 | (11,0) | 35 | 1, 2, 1, 2 | -1.109295 | -0.326727 |
| 2 | (11,35) | 8 | 0, 1, 0, 1 | -0.810703 | -0.375503 |
| 3 | (11,6) | 35 | 1, 2, 1, 2 | -1.052895 | -0.470133 |

The halves at 28, 40 and 60 are 0, 1 and 0, respectively. We use 14 rounds of refinement, then fix one fractional placement at a time for 12 steps. In increasing order of modulus through 580, choose the first label with two or more positive options above the numerical tolerance, keep its largest component, and refine for up to six rounds. The objective uses units of a thousandth. These negative values are observations about a search. They do not prove feasibility or rule out a better test. The pilot did not enforce all of the joint pure corrections. [Output without timings](probe.txt) gives the runs on the original machine. Other solvers or platforms may choose different branches.

Use the optional [search dependencies](../even339/README.md#replay) and the external integer accelerator. In this directory run

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
for trial in 1 2 3
do
  python3 -Bu probe.py "$NOTE25" "$trial"
done
~~~

A [rational example in (11,0)](../point110/README.md) gives a separate, rigorous explanation of one difficulty with this search. Keeping all 549 listed low assignments integral, it can accommodate an additional test by changing only the charges. The [smaller-domain argument](../domain110/README.md) excludes the family containing that example for all admissible charges. Its hypotheses on the six pure labels are additional to the trial choices above. It does not exclude the entire first run.
