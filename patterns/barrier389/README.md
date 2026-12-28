# A finite obstruction with both residues odd at (10,6)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

[The parity result](../trim108/README.md) leaves the case with 28 and 40 both odd at $(a_{36},a_{72})=(10,6)$ in case 389. Here we give two **feasible points with integral choices of regions and binary parts** for a specified family of necessary inequalities. Even allowing every ordering of the 517 mixed labels, no nonnegative combination of these tests and the indicated auxiliary inequalities can exclude the corresponding point. Neither point gives a covering system. The model uses only a projection of each mixed residue, the finite sets of caps below and upper bounds on the later charges. The obstruction holds even if the pure price is the exact mass of a union on the starting domain.

This is a finite statement about the inequalities and input tables. Applying those inequalities to arbitrary covers still needs the estimates of Pérez described in [the combined high comparison](../high389/README.md). Nothing in this calculation asserts feasibility of any of the other branches.

## Two choices to test

Use the frame and transformed coordinates of [the quarter argument](../quarter389/README.md). First remove 4, 6, 12, 16, 18, 36 and 72 using $(10,6)$ for the last two. The region sizes modulo 144 are $(24,24,0,4,0,6)$. Write $s=0,1$ for the half of 40 relative to 28 and $q=2(1-s)$. We choose the following further restrictions to test how far the method can go. The initial even-28 reduction does not give these restrictions for odd 28.

* Transformed residues at 10, 22 and 70 are even. Those at 30 and 60 belong to region 0, and those at 42 and 66 to region 1.
* The residue at 28 is 0 modulo 4 and that at 40 is $2s$ modulo 8. At 60 use $2(1-s)$ modulo 4, at 88 use $2q$ modulo 8, at 100 use $2s$ modulo 4 and at 112 use $2q$ modulo 16.
* On the 6912-grid remove five more classes with the following concrete transformed residues.

| $s$ | 96 | 108 | 192 | 256 | 768 |
|---|---:|---:|---:|---:|---:|
| 0 | 27 | 23 | 11 | 43 | 23 |
| 1 | 11 | 3 | 27 | 59 | 23 |

Test the whole of each of regions 3 and 5. In each of 0 and 1 test the whole, both halves, all four quarters and both eighths of quarter $q$. As in [the tree construction](../quarter389/README.md#high-charges-on-a-binary-tree), location $(z,l,u)$ imposes $\lfloor x/2\rfloor\equiv u\bmod 2^{l-1}$. The eighths have $l=4$ and $u=q,q+4$. Use the 39 triples of caps in `caps[True]` of [check.py](check.py) at the 18 locations in the two full regions, and the 80 triples in `caps[False]` at the two remaining locations. These are integers in thousandths. Always use singleton 5 and target 7. There are $18\cdot39+2\cdot80=862$ choices of location and caps on each side.

## Feasible points

[The two records](points.json.gz) give placements and arrays $X,D$ at scale $10^{11}$. For each of 545 listed labels $m$ choose one residue modulo $\gcd(48,m)$. For each of the 16 unlisted groups choose one residue modulo $16\cdot3^j$ with $j$ the divisibility indicator at 3, using the [completion rule](../quarter389/README.md#tests-and-low-prices) with four binary digits. A group's address is a choice in the price calculation. No realization by every member of that group is assumed. The indicator $w_m$ is one if the chosen residue and the location are compatible on the shared digits, zero otherwise. The same choices apply across all tests. Initially use the individual maximum prices on each compatible test for the 28 pure labels. Below we replace these prices by a union. The mixed and tail prices are those of [the weighted derivation](../rederive339/README.md#3-derivation-of-the-low-prices).

The checker tests nonnegativity and all first and mixed shape inequalities on the conditional high charges. The baseline at ternary rank zero is common across a parity. Empty regions 2 and 4 may use that baseline at every ternary rank, adding zero excess. For each of the 96 cells require [the common and specific bound (5)](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them) with the combined cell table and **no** common error needed.

Use the sum and monotonicity conditions of [the binary tree](../quarter389/README.md#exact-elimination). At depth 2 the groups are both halves, at depth 3 the four quarters, and at depth 4 the five terminal sets in order $0,1,2,3,q+4$. At this last depth the index $q$ means only the first eighth of its quarter. The checker verifies the exact sums, nonnegativity, monotonicity in all nonbinary ranks within a depth, and common increments at ternary rank zero. Each location uses its ancestor and descendant groups. Whole tests use $X$ directly. At the two smaller regions the occupied fraction uses a maximum over the terminal rank refinements through binary depth 8 and ternary depth 3.

### All mixed orders

Fix the location and caps. Let $L(A)$ be the real compressed loss for a subset $A$ of the mixed labels. It is increasing and supermodular by [the singleton and pair argument](../rederive339/README.md#singleton-loss-and-spare-capacity), integrated over the ranks. Write the marginal of each label along an order with the previous labels as its base. The sum of marginals weighted by $w_m$ is minimized in **decreasing** order of $w_m$.

Indeed, let $A$ be the set of compatible labels. Placing these first gives exactly $L(A)$ by telescoping. Interleaving other labels only increases each marginal on $A$ by increasing differences. For the sorted order let $p_m$ be the upward rounded marginal in units of $10^{-16}$. Then

```math
 10^{-16}\sum_m w_m\max(0,p_m-1)
```

is a lower bound for the unrounded mixed cost in **every** order, and hence for each upward rounded cost. The primary check uses the same conservative subtraction for the pure labels. No supermodularity after rounding is needed.

### Why feasibility obstructs the entire test family

The [replay](replay.txt) compares the sum of this lower bound, pure prices, unlisted costs and high charges to the required mass at each location. The minimum surpluses, multiplied by $10^{15}$ and rounded down, are 134,015,443,688 and 443,147,189,929. In any nonnegative combination of these tests the maximum over the allowed placements of each label dominates its cost at the chosen placement. The high elimination bounds the contribution of the displayed feasible $X,D$ from above. Auxiliary shape and increment terms can only increase the right side. Thus the resulting upper cost cannot be smaller than the weighted demand.

The [independent calculation](confirm.py) works on the original integer grid with the rational kernel, using unrounded pure maxima. It omits the zero-weight suffix in each sorted mixed order and merges rank events with the same active prefix labels. Its [two minima](confirm.txt) have the same floors.

### A simultaneous union of the pure classes

[Use these full residues](union.txt) for the 28 remaining pure labels. They **replace** the pure entries of the archive and preserve their entire vectors of 20 compatibility indicators. They need not reduce to the same representatives modulo $\gcd(m,48)$. There are no additional restrictions on these pure residues. No mixed address changes.

For a starting domain $V$ on the 6912-grid, the mass hit by $b$ modulo $m$ equals the number of points of $V$ congruent to $b$ modulo $\gcd(6912,m)$, divided by $\operatorname{lcm}(6912,m)$. The [union check](union.py) verifies that this price is maximal at every compatible location and zero at all others, with one residue per label. It checks all pairs of classes by divisibility of the difference by the gcd. The only intersecting pair has moduli 2916 and 65536. The union therefore costs at least the sum of the individual prices less

```math
 1/\operatorname{lcm}(2916,65536)=1/47775744.
```

This single deduction in every test leaves respective surpluses at least $133994512564/10^{15}$ and $443126258805/10^{15}$. Hence the obstruction persists with the exact union on each starting domain. It also persists when the maximum over pure classes is taken jointly across the tests, since this same assignment is available.

The conclusion leaves the mixed and high prices unchanged. In particular it says nothing about first removing some pure classes from the domain and **then** recomputing the other prices. It also leaves open new caps, other singleton choices, assignment discounts and further correlations between mixed classes.

## Reproduction

Set `NOTE25` and `UPDATE` as in [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -B union.py
~~~

Omit `--fast` to use the pure Python price routine. The proof uses the supplied rational points. For the optional [search](../quarter389/search.py), use [the priorities dependencies](../priorities/README.md#replay) and run

~~~sh
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/point0.json 0 integral 27_23
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/point1.json 1 integral 11_3
~~~

Each output is a single record, under key `"0"` or `"1"` respectively in the archive. The mode `integral` fixes the largest entry per label from the [fractional seed](fractional.json.gz) and optimizes the charges again. To reconstruct that seed use `witness` in place of `integral`. [Extraction](extract.py) rounds the projected assignments, leaves slack in the cell bounds, raises rounded increments to dominate their predecessors, and recomputes the telescoping sums with a small quadratic correction. This is a proposal procedure. The two exact checks verify all constraints from scratch.
