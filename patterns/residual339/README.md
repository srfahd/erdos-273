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
| (0,11) | 36 | [An odd pure class](../mandatory339/README.md) and [residue 0 modulo 4 at 60](../cut60/README.md) |
| (11,0) | 54 | [40 disjoint from 16](../meet339/README.md) |
| (11,2) | 18 | [Excluded by splitting into halves](../halves339/README.md) after forcing [66 and 96 even](../parity339/README.md), [108 odd](../odd108/README.md), [both 28 and 60 have residue zero modulo 4](../cut339/README.md) |
| (11,35) | 4 | [The mode 0 family](../mode0/README.md) and [the mode 3 family](../binary339/README.md) are excluded |

The first four exclusions leave 112 pairs, all of which require [40 disjoint from 16](../meet339/README.md). The fifth exclusion removes 18 more.


## A necessary condition for every surviving placement

**At least one of 36 and 72 has parity opposite to 10. Each of the three classes at 36, 40 and 72 is disjoint from the class at 16.** This statement is independent of the translation.

To see the last assertion for 36 and 72, write $a=a_{36}$, $b=a_{72}$ and use representatives in the standard ranges. The [enumeration](count.py) gives precisely the following 94 pairs after the five exclusions. A pair in this table means these tests leave it undecided. The table gives no construction of a cover.

| Signature | Conditions on $a$ | Conditions on $b$ | Pairs |
|---|---|---|---:|
| (0,11) | $a\equiv0\pmod4$ | $b\bmod36$ is 11 or 35 | 36 |
| (11,0) | 11 or 35 | even, $b\not\equiv2\pmod8$ | 54 |
| (11,35) | 11 or 35 | $b\bmod36$ is the other of 11 and 35 | 4 |

An intersection with 16 would require $a\equiv2\pmod4$ or $b\equiv2\pmod8$, since the starting residue at 16 is 2. Neither occurs. This proves the claim.

The restriction at 40 and the fifth exclusion have independent proofs. The latter uses both possible halves of 40. In particular it does not rely on disjointness of 40 from 16.

## How to verify

Prepare `NOTE25` according to the [archive instructions](../case375/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

This runs the initial restrictions, the previous pair tests, the new exclusions and their intermediate lemmas, plus the 96 masks for the mode 0 family. It uses [count.py](count.py) for the [arithmetic check](count.txt). The optional earlier mode 3 result is documented [separately](../binary339/README.md#replay). Omit `--fast` to compute the low prices in Python. The multipliers are proposed in floating point. The replay uses integer and rational arithmetic. In particular the remaining high charges can be redistributed subject to the supplied inequalities, separately in each branch. The other starting configurations are outside this calculation.
