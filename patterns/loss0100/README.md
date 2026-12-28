# Retaining the loss at five

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and the [preceding reductions](../columns1100/README.md) for Erdős problem 273. Every such cover **contains a class modulo 22 with an odd residue and a private point**. A private point belongs only to its own class in the full cover.

Indeed, the only remaining word allowing an even or missing 22 is `0130100`. We exclude that word below and in the [quarter comparisons](../quarters0100/README.md). Deleting a redundant 22 would preserve the frame and give an excluded cover. This proves the private point assertion too.

As a consequence, **if 66 is absent or even, 22 has a private point in each of the two progressions 3 and 5 modulo 6**. Work in the original coordinates and suppose all private points of 22 lie in one of these progressions. They cannot lie in the third odd progression because 6 covers it. Put 66 over the old 22 in that one progression. This is possible by the Chinese remainder theorem. If the old 66 was even, put 22 over it. If 66 was absent, omit 22. In either case all integers remain covered and the seven fixed moduli are untouched, contradicting the theorem. For a redundant 66 the same argument applies after deletion to the points left uncovered by removing 22 and 66 together.

## Geometry

Use the [transformed regions](../routes389/README.md#proof). The large regions 0 and 1 are the images of the two odd progressions, 0 being the one containing 30. The small regions are 3 and 5. Their sizes in order 0, 1, 3, 5 are 24, 24, 4, 6 modulo 144. In `0130100` charge 10, 28, 40, 70 and 88 on both large regions, 22 on both small regions, 30 and 60 on 0, and 42 and 66 on 1. Absent classes can be assigned nominally. The proof uses the earlier necessity of 10, 30, 40 and 60.

Start with the [17 row cases](../rows103/README.md#the-remaining-word). Keep `00`, `01`, `0S`, `10`, `11`, `1S`, `LSX`, `35X`, `53X`, `330` and `550` unchanged. For each of `331`, `333`, `335`, `551`, `553` and `555` let $z$ be its first digit and $t=8-z$. Subdivide according to the following table.

| Suffix | Placement | Extra columns deleted |
|---|---|---|
| `B` | 96 outside $t$ | None |
| `O` | 96 in $t$, 192 outside $t$ | 96 |
| `D` | 96 and 192 in $t$, 256 on the large parity | 96 and 192 |
| `T` | 96 and 192 in $t$, 256 on the small parity | 96, 192 and 256 |

Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) with the specified rows and columns. Removing rows from either or both small regions commutes with the column bound, which holds in every surviving row. In `B` price 96 at the maximum over $0,1,z$. Do the same for 192 in `O`. In `D` price 256 on both large regions. The four combinations `333D`, `333T`, `555D` and `555T` are deferred to the [quarter calculation](../quarters0100/README.md). In every test here the large regions retain **all columns in each selected row**.

## A sharper comparison

Use the [singleton and pair construction](../rederive339/README.md#3-derivation-of-the-low-prices), with singleton 5 and target 7. At a physical point on the binary and ternary axes let $t$ count the active conditions from 10, 30, 40 and 60. This counts labels, including any repeated residues modulo 5. Let $a$ be the sum of the lengths of the active singleton restrictions at 5. With cap $d/1000$ put

```math
\gamma=\frac{1000}{1000-d},\qquad H_t=\frac{(200t-d)_+}{1000-d},\qquad \alpha_0=1-\frac{\gamma}{5}.
```

Since $a\ge t/5$, the usual upper bound $h_5(a)$ on the singleton loss is at least $H_t$, and $H_t\le H_4=\alpha_0$. We may take the singleton measure to have mass **at most** $1-H_t$. If necessary scale it down to this mass. The resulting loss is still at most $h_5(a)$ and all upper bounds on densities persist. Suppression of targets using spare capacity only occurs for $a<d/1000$, when $H_t=0$. No assertion that the forbidden cylinders are disjoint is needed.

### Constant term at rank zero

Let $G$ denote the usual upper bound on the listed low loss at this point, and let $C$ denote the pair loss bound using just the labels prime to 5. In the singleton integration start the telescope with this constant contribution. It integrates against mass at most $1-H_t$. The positive ranks keep their former bounds. Consequently $G-H_t C$ suffices. For **any constant** $0\le H\le\alpha_0$, the function $G-HC$ is increasing and supermodular on arbitrary sublists. In the rank formula only the coefficient of $C$ changes, from $\alpha_0$ to $\alpha_0-H$. The singleton term and the target correction at rank one are unchanged. This uses the [increasing differences argument](../rederive339/README.md#singleton-loss-and-spare-capacity) including prefixes where the compulsory labels have yet to enter.

For the [combined high comparison](../high389/README.md#whole-and-half-charges), first apply the joint rank bound on 7 and 11 conditional on 5, with the same upper functional throughout. Separate the term constant in 5 before applying the ordinary rank comparison at 5. Again its coefficient is at most $\alpha_0-H_t$. In this case $C$ is the high functional averaged at rank zero of 5, and is increasing, nonnegative and supermodular. At any constant discount $H$ in the same interval, nonnegative averaging gives the same properties for the modified upper function. In a reference cell with indicator zero at 5 the factor is now

```math
\frac{5-\gamma-5H}{4}.
```

All positive indicators retain the factor $\gamma$. This changes only the test coefficients. The common reference table, its shape inequalities and its error allowance remain those of the original comparison.

### Sorting the discount

To justify compression with a varying discount, use $H_*=H_4$ and write the cost for either comparison as

```math
(G-H_* C)+(H_*-H_t)C .
```

Compress the first term as usual. For the second, express $H_*-H_t$ as a nonnegative sum of multiples of indicators of its upper level sets. The product of such an indicator with $C$ is increasing and supermodular in the enlarged list of labels, with the indicator as an additional input. The [initial interval bound](../rederive339/README.md#compression-and-one-hand-calculation) uses only its length. Hence in each row sort $H_t$ increasingly from the innermost columns to the outermost. Every retained row has the same histogram. The discount at a given compressed binary position is therefore constant across those rows and ternary compression applies unchanged.

Write $s,h$ for the halves of 40 and 60 respectively. The class at 40 is active on a quarter and that at 60 on a half of region 0. With $a$ now the exact binary rank, the averages on the compressed strips are

| Region | $a=1$ | $a=2$ | $a\ge3$ |
|---|---:|---:|---:|
| 0, $s=h$ | $(H_4+H_3)/2$ | $H_2$ | $H_2$ |
| 0, $s\ne h$ | $H_3$ | $H_3$ | $H_2$ |
| 1 | $(H_2+H_1)/2$ | $H_1$ | $H_1$ |

For the whole comparisons use a single row for region 0 with $(3H_3-H_2)/2$ on rank one and $H_2$ elsewhere. For $s=h$ this underestimates the saving by convexity. For $s\ne h$ compare the **sums** at fixed remaining ranks. The mass of rank one is twice that of rank two. The actual saving minus the proposed saving is the mass of rank two times

```math
(H_3-H_2)(C_2-C_1)\ge0,
```

where $C_i$ is the rank-zero term at binary rank $i$. This holds before telescoping over mixed labels, by monotonicity in the binary rank. The proposed coefficients lie between zero and $\alpha_0$, so ordinary telescoping of the modified bound over arbitrary sublists is valid. The estimates on the small regions are unchanged.

### Pure and unlisted labels

For a pure label charge only the surviving singleton mass on its physical cylinder. For binary valuation one the whole binary direction is present, and the mean saving is at least $(H_2+3H_3)/4$ in region 0 by convexity, and $(3H_1+H_2)/4$ in region 1. At higher valuations use the minimum $H_2$ or $H_1$, respectively. Apply the same minimum to an unlisted group prime to 5 because the pair density bounds apply conditionally at every value of 5. For a group involving 5 keep the old price. The [finite audit](audit.txt) tests the rank sums and cylinder bounds for all 801 possible caps and all eight positions of 40 and 60.

## Reproduction

The [integer calculation](check.py) evaluates the ordinary mixed increments and separately those of $C$ on two disjoint binary strips. On each strip put labels prime to 5 first, preserving their relative order. Their prices then integrate $C$ with coefficient one. With $S=10^{16}$, an upward-rounded strip increment $u$ gives a lower bound $\max(0,u-1)$ in these units. Subtract the floor of its product with the discount. The [independent calculation](confirm.py) instead adds signed events for the rank-zero term before the final rounding. It uses exact fractions for the tail and high coefficients and pools allowed placements in each file.

Use the [external inputs and setup](../choice389/README.md#replay) and run here with assertions enabled. The first command accepts `--fast` after both paths when the optional integer accelerator is available.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -B audit.py
~~~

The [primary replay](replay.txt) covers 2,044 tuples by 60 explicit comparisons with 4,259 tests. Its minimum is 243873776 at scale $10^{15}$. The [independent replay](confirm.txt) gives 243873777. Both minima occur at `35X`. Together with [the four deferred tuples](../quarters0100/README.md) these positive margins prove the theorem.

The [optional solver](search.py) discards all the saved weights and recomputes them from the stored orders and caps using the [numerical dependencies](../priorities/README.md#replay).

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new-loss 35X
~~~
