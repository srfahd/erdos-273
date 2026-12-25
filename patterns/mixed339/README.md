# The mixed signature (2, 11) in configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Assume the comparisons, cell bounds and assignment inequalities used in the [adaptive proof](../adaptive339/README.md), from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We use the [root restrictions](../case339/README.md) and their adaptive extension to modulus 22. In translated coordinates, suppose

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5)
```

and the seven moduli 10, 22, 28, 30, 40, 42, 60 have even residues. For a covering with distinct moduli $m=p-1$, $p\ge5$ prime, the pair of residues at 36 and 72 **cannot have the signature of (2, 11)**. This excludes 36 pairs, with no restriction on the largest modulus. The result uses the external estimates as hypotheses. It leaves the general question open.

## Domain and symmetry

Remove the displayed classes and the pair (2, 11) from the domain modulo 144, and omit them from future prices. Use the [domain transfer lemma](../case375/README.md#domain-transfer-lemma). The free region sizes are $(21,21,18,0,0,6)$, indexed by $z=3s+j$ where $s$ is parity and $j$ the residue modulo 3.

As in the [pair calculation](../case339/README.md#a-restriction-for-36-and-72-together), record for each region the compressed profile and every remaining pure price. Sort the three records within each parity. The checker recomputes this signature at all $36\cdot72$ pairs and finds 36 with the specified signature. Equal signatures transport the weighted tests by permuting regions in one parity. Adaptive markers 28 and 88 depend on binary conditions only, so the same permutation transports their tests. The proof uses only individual pure prices. It uses no subtractions for pure intersections, so these signatures suffice.

## Assignment tests

Insert 88 arbitrarily if absent. For each of its two parities split on the region of 30. Regions 0 and 1 have identical records, leaving branches 0 and 2. At 0, further split on the three even regions for 42. Every other assignment is left free subject to the given parities. The checked test sums permit the remaining high charges to vary under the 96 cell inequalities, shape restrictions and assignment bounds.

Each leaf uses [the weighted comparison](../case375/README.md#verifying-a-weighted-test) with the variable caps for 7 and 11 of the [adaptive proof](../adaptive339/README.md#varying-the-caps-with-active-low-labels). Only 28 and 88 can cause a change, and 88 changes a cap only when it is even. Each certificate has the same format as in that proof. The checker drops the joint pure deduction, sets prices in region 5 to zero for the even labels 30, 42, 60, and verifies all children of the two trees.

| Parity of 88 | Leaves | Region tests | Variable caps | Least normalized margin, floor at $10^{15}$ |
|---|---:|---:|---:|---:|
| Even | 4 | 154 | 22 | 42130130303 |
| Odd | 4 | 177 | 17 | 43860619857 |

All margins are positive. See the [replay](replay.txt).

## Verification

Prepare NOTE25 as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
~~~

Omitting the flag selects the slower pure Python low prices. The optional floating-point search uses the [priorities dependencies](../priorities/README.md#replay). During the search a possible increment on the first prime, 5, was explored. Its value is reset to zero in all exported records, and the integer checker prices all records from scratch. The proof does not depend on validity of that heuristic or on solver convergence. A regenerated file must be checked separately.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-mixed339.json.gz
~~~
