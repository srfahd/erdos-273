# Disjoint classes at 10, 30 and 40 in a branch of case 389

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

## Conditional theorem

Use the external comparison and numerical assumptions of [the odd gap result](../odd389/README.md), including the ordinary ridge-four bounds from [Sergio Pérez's 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). No exclusion of a residue pair or restriction on 30 from that release is assumed.

Suppose a finite cover by classes at distinct moduli $m=p-1$ with $p\ge5$ prime satisfies

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Assume 28 is absent or has an even residue. Assume 36 is even if present. Let $a=a_{36}$ and $b=a_{72}$ in standard ranges, assigning residue zero to either missing class. Exclude from this statement the eight pairs for which

```math
a\in\{6,30\},\qquad b\equiv22\pmod{24}\ \text{or}\ a+b=36,
```

where the condition on $a$ applies to both alternatives.

Then **the classes at 10, 30 and 40 all occur and are pairwise disjoint**. Each has a private point in the full cover. Moreover, **if 30 is odd, 40 has a private point congruent to $a_{30}$ modulo 6**. Here a private point belongs to the indicated class and to no other class of the cover. The theorem concerns 1,288 of 1,296 pairs with even 36. It does not exclude a whole pair.

## Proof

Insert any missing 36 or 72 as specified above. A private point in the enlarged cover for an original class is private in the original one. By [the odd gap result](../odd389/README.md), 40 is present with odd residue and has an odd private point, since 28 has no odd point. We first prove the following local claim.

**Claim.** Suppose 30 is present and odd, $a_{30}\not\equiv1\pmod 6$. There must be a private point of 40 in the region $x\equiv a_{30}\pmod 6$.

If the claim fails, all integers of that region are covered by the other classes. We may omit 40 from this region's coverage test, keeping it unchanged elsewhere. In particular failure is automatic if 30 and 40 meet. Indeed their residues would agree modulo 10, and every position of 40 in the region would satisfy both congruences modulo 10 and 6 for 30.

### The regional comparison

Use the translation and digit permutation of [the eight-pair calculation](../choice389/README.md#statement-and-domain). The parities at 10 and 40 become even. Insert an even 28 if absent before translation, so the transformed 28 is odd. The designated region now has index $t=0$ or $1$ in the indexing $z=3(x\bmod2)+(x\bmod3)$. Place 30 there. Use the same [weighted comparisons](../choice389/README.md#weighted-proof), with the ordinary ridge-four bounds in every leaf.

The sole change to the price calculation is to put the price of 40 equal to zero in tests at $z=t$. The other prices in the same marginal order are still upper bounds. The [telescoping argument](../rederive339/README.md#compression-and-one-hand-calculation) applies to any sublist of the active mixed labels. In that region apply it to the sublist with 40 deleted. This omission is legitimate because the remaining classes cover the region by the failure of the claim. The 96 high charges are computed before applying test profiles and are unaffected by this omission of a low label. In every other region the original list is used.

For each pair the [checker](check.py) reads one or two trees. Where $b$ is even the two transformed even regions have equal data and interchanging them permits $t=0$. Otherwise both values are tested. Branch paths are prefixes of assignments at 22, 42 and 66. The first takes parity codes 0 and 3. Each other label takes one of the four live regions 0, 1, 3 and 5. Absent auxiliary labels may be added. Labels serving no retained point may be assigned any permitted live destination for the upper estimate. Each of the 32 triples has exactly one certified prefix in its tree.

| Pair | $t$ | Leaves | Tests | Shape terms | Least margin, floored at scale $10^{15}$ |
|---|---:|---:|---:|---:|---:|
| (6,10) | 0 | 2 | 100 | 184 | 2583918648 |
| (6,66) | 0 | 2 | 103 | 170 | 16742040054 |
| (10,34) | 0 | 2 | 100 | 184 | 68640655437 |
| (10,6) | 0 | 1 | 55 | 93 | 370656677083 |
| (10,3) | 0 | 1 | 46 | 132 | 1491104551961 |
| (10,3) | 1 | 1 | 52 | 121 | 2297329429178 |
| (6,3) | 0 | 11 | 711 | 1362 | 958753524 |
| (6,3) | 1 | 5 | 256 | 492 | 12182605849 |

Each positive margin contradicts coverage under failure of the claim.

### Extension

Use the [subset comparison](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) for all 1,296 pairs. Select subsets and a single permutation within each parity matching the six region widths and bounding all pure maxima. Both the actual and template domains have exactly two nonempty odd regions before translation, since the only removed odd class besides 6 can be 72. Therefore the designated region maps to a nonempty template region. Carry the assignment at 30 and the suppression of 40 together by the same permutation. Every allowed image is covered by the checks above, including the exchange when $b$ is even on the template. The same mapping works for all assignments and the common high charges. The checker verifies that a match exists outside precisely the stated eight exceptions. This proves the claim.

### Consequences

If 30 were absent, insert a class at 30 agreeing with 40 modulo 10 and congruent to 3 modulo 6. These specifications are compatible by odd parity. This violates the claim. Thus 30 must occur, and it has a private point since otherwise deleting it gives the same contradiction. It cannot be 1 modulo 6 by containment in the prescribed class at 6. If 30 is odd, its disjointness from 40 follows from the claim. If it is even, disjointness holds by parity.

As 10 divides both 30 and 40, either class meeting 10 would have no private point. Finally, if 10 had no private point, we could reassign its residue to agree with 40 modulo 10, retaining odd parity. The resulting cover would violate the already proved disjointness. This proves every assertion.

## Replay

Set NOTE25 and UPDATE as in [the earlier replay](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
~~~

Compare [replay.txt](replay.txt). Omit `--fast` for pure Python. The [certificate](cert.json.gz) has 25 leaves, 1,423 tests and 2,738 shape terms.

The first five fields of each summary row identify the two residues, the transformed region of 30, the number of leaves and the number of tests. The last two give the shape count and least normalized margin floored at scale $10^{15}$. The [second calculation](confirm.py) uses the rank kernel and rational high coefficients from [the independent reconstruction](../rederive339/README.md). It assigns 40 only to the other live region of the parity of 10 and uses both live regions of that parity for 10. Run

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
~~~

Compare [confirm.txt](confirm.txt). The margins can differ in the last unit because of directed rounding. Both calculations give the same minimum.

The optional [search](search.py) uses the [priorities dependencies](../priorities/README.md#replay) and the floating-point accelerator. It generates proposals using the same families of tests. New proposals may differ, may need additional branching and require a new exact check.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/new-meet389.json.gz "$UPDATE"
~~~

## A private point in each odd region

The theorem also applies to $a\equiv1\pmod6$. The class at 36 is then already contained in 6 and can be deleted. In restoring it we lose no private point of the indicated classes, since such a point cannot belong to 6.

Still suppose 28 is absent or even. For the following 941 pairs, including $(6,10)$, **40 has a private point in each of the regions 3 and 5 modulo 6**, whatever the placement of 30.

```math
a\bmod 6,\ b\bmod 6\in\{0,1,2,4\},\qquad
a\not\equiv10\pmod{12},\quad b\not\equiv22\pmod{24}.
```

In addition, require

```math
a\in\{6,30\}\implies a+b\not\equiv0\pmod{36}.
```

All these pairs admit the subset comparison with $(6,10)$, retaining the full odd regions. This is checked in [each.py](each.py). In transformed coordinates we can designate region 0 as the one that has no private point of 40, by exchanging the two transformed even regions if necessary. Charge 40 only in region 1. The preceding test for $(6,10)$ already covers 30 in region 0. For the other three destinations of 30 use [four additional certificates](each.json.gz), splitting on the parity of 22 if 30 is in region 1. Thus the paths for 30 and, where needed, 22 are `00, 03, 10, 13, 3, 5`. As before, each path contradicts coverage. The six paths use 376 tests and 558 shape terms in total.

~~~sh
python3 -Bu each.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm_each.py "$NOTE25" "$UPDATE" 2
~~~

Compare [each.txt](each.txt) for all six paths and [confirm_each.txt](confirm_each.txt) for the four additional ones. The first two paths are also covered by [confirm.txt](confirm.txt).
