# Removing full ternary rows before binary subdivision

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the combined high comparison](../high389/README.md) with its stated external estimates of Sergio Pérez. Consider a finite cover of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Take case 389 with

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$ in standard ranges, with zero for a missing modulus. Suppose both entries are even or 1 modulo 6, and $a$ differs from 6 and 30. These are 1,056 pairs. The [quarter argument](../quarter389/README.md) has already excluded 1,006 of them under weaker assumptions. The other 50 include $(10,6)$. Here we exclude **two particular families of further placements**, with both 28 and 40 originally odd. The earlier [parity theorem](../trim108/README.md) applies, but the additional restrictions in the next two tables are hypotheses.

Use the coordinates below. No cover can satisfy the following two tables for either $s=0$ or $s=1$. The first table gives the required transformed residue modulo $\gcd(48,m)$.

| $m$ | 10 | 22 | 28 | 30 | 40 | 42 | 60 | 66 | 88 | 100 | 112 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $s=0$ | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 4 | 4 | 0 | 4 |
| $s=1$ | 0 | 0 | 0 | 0 | 2 | 4 | 0 | 4 | 0 | 2 | 0 |

The second table gives transformed regions $z=3(x\bmod2)+(x\bmod3)$, or a parity when indicated. Finer digits in this table are free.

| Side | 96 | 108 | 192 | 256 | 162 |
|---|---:|---:|---:|---|---:|
| 0 | 3 | 5 | 5 | odd | 0, 1 or 3 |
| 1 | 5 | 3 | 3 | odd | 0 or 1 |

A label in either table can be absent, or it can miss all four regions retained after the initial seven deletions, before any trimming. For 38 of the 50 exceptions we can also drop the restriction at 162 altogether, as proved below. The restrictions on the seven starting classes are unchanged. In particular **70, 486 and 768 are free**. For 112 it is enough to use the indicated value modulo 8, since flipping the fourth binary digit on the entire transformed even parity preserves all other restrictions. All other labels can change their residues simultaneously under this permutation. Every allowed modulus is even, so its congruence partition is preserved.

## Transformed coordinates and uniform selection

Delete the seven classes at 4, 6, 12, 16, 18, 36 and 72. The two original odd regions 3 and 5 modulo 6 remain full. Translate by one and permute the first ternary digit on this parity to send the two regions in either order to 0 and 1. The binary normalizations in [the quarter proof](../quarter389/README.md#reduction-to-two-positions) are permitted. Test the first table with all choices made simultaneously.

Among original even positions modulo 144 take the lexicographically first ordered pair of distinct ternary digits $(j,k)$ with two rows modulo 9 above $j$ having at least 3 and 1 columns respectively and two rows above $k$ having at least 3 columns each. The [transfer audit](transfer.py) finds $(0,1)$ for 1,044 pairs and $(1,0)$ for 12. Among the 50 exceptions the counts are 44 and 6. Send these regions to 3 and 5 by one permutation of the first ternary digit on the translated odd parity. Retain the indicated numbers of columns and discard other points. A cover would still cover everything retained.

On lifting to columns modulo 256 and rows modulo 27 the respective widths are $(48,48,48,16,16,16)$ and six copies of 48. A class at 108 can hit at most one row in its region. Remove that entire row or, if none is hit, any row there. The remaining widths in decreasing order dominate those obtained by deleting a largest row. Each class at 96 or 192 can hit at most 8 or 4 columns per row respectively, in its region only. At 256 remove at most one column per row in both regions. Trim any excess. These choices give the following widths.

| Side | Region 3 | Region 5 |
|---|---|---|
| 0 | $39,39,39,7,7,7$ | $43,43,43,43,43$ |
| 1 | $43,43,11,11,11$ | $39,39,39,39,39,39$ |

Use a grid of period $M=256\cdot3^J$. On lifting to rows modulo $3^J$ each width above occurs $3^{J-3}$ times as often. Regions 3 and 5 are tested only whole. At 162 remove one row modulo 81 from the region of that class. In fr0 through fr3 this is region 1. In fr4 and fr5 it is region 0. In fr6 and in the additional case fr7 for the 38 pairs it is region 3. Use the following cases, with row counts in the two large regions.

| File | $s$ | Treatment of 486 | $J$ | Region 0 | Region 1 |
|---|---:|---|---:|---:|---:|
| [fr0](fr0.gz) | 0 | Charge at its best placement | 4 | 27 | 26 |
| [fr1](fr1.gz) | 1 | Remove in region 1 | 5 | 81 | 77 |
| [fr2](fr2.gz) | 1 | Remove in region 0 | 5 | 80 | 78 |
| [fr3](fr3.gz) | 1 | Charge at the better of regions 3 and 5 | 4 | 27 | 26 |
| [fr4](fr4.gz) | 0 | Charge at its best placement | 4 | 26 | 27 |
| [fr5](fr5.gz) | 1 | Charge at its best placement | 4 | 26 | 27 |
| [fr6](fr6.gz) | 0 | Charge at its best placement | 4 | 27 | 27 |
| [fr7](fr7.gz) | 1 | Charge at its best placement | 4 | 27 | 27 |

In fr6 the initial list of nine rows of width 39 and nine rows of width 7 above region 3 loses a row. If 162 hits a width-7 row, drop that row and trim one width-39 row to seven columns. If it misses, drop any widest row. This leaves eight rows of width 39 and nine of width 7. Both large regions are untouched.

Use fr7 only for the 38 exceptional pairs with three rows of width 3 in the region sent to 5. This time keep **all three** rows there. The cuts at 96 and 256 leave a guaranteed width of 39 in each of the resulting 27 rows modulo 81. In region 3 apply the same procedure as in fr6, deleting a row for 162 from the list of six rows of width 43 and nine of width 11. The resulting list has five rows of width 43 and nine of width 11. This comparison uses the grid for $(0,6)$ as a representative of those widths.

In fr1 and fr2 the class at 162 deletes three rows modulo 243 and 486 deletes at most one more. Trim to the displayed counts if a label misses, is absent or hits only a previously deleted row. In fr3 the class at 486 has a transformed odd residue. A missing class or a class missing the selected regions is harmless. These cases exhaust all possible placements. Fix the selected rows once for all tests. The [row check](directions.py) enumerates all $27\cdot81$ choices when both cuts are in region 1, including 81 nested pairs.

## Prices and binary increments

Use the [20 locations and the five groups at depth four](../barrier389/README.md#two-choices-to-test), with the caps and orders stored in the certificates. In transformed regions 0 and 1, depth $l$ leaves width $256/2^l$ in each retained row. Their compressed profiles have no binary ranks below $l$. At binary ranks reaching $l$ the ternary rank-one fractions in regions 0 and 1 are $1,17/18$ in fr0 and fr3, $17/18,1$ in fr4 and fr5, $1,50/54$ in fr1, $53/54,51/54$ in fr2 and $1,1$ in fr6 and fr7. Every higher ternary rank has fraction one there. Recompute the [mixed losses](../rederive339/README.md#3-derivation-of-the-low-prices) on these shorter regions. Use singleton 5 and target 7 throughout.

For a decreasing list of widths $W$ at a location, a pure label $m$ costs at most

```math
 \frac{1}{\operatorname{lcm}(m,M)}
 \sum_{i=1}^{\min(|W|,3^J/\gcd(m,3^J))}
 \min\left(W_i,\frac{256}{\gcd(m,256)}\right).
```

Indeed a ternary residue meets at most $3^J/\gcd(m,3^J)$ rows. In each, its binary condition admits at most $256/\gcd(m,256)$ columns. Each admissible point gives a class modulo the displayed least common multiple. This bound holds independently of which columns were selected. Round up at scale $10^{16}$. The grids in [the checker](check.py) represent the widths. Their specific addresses beyond the tables above have no role in the bound.

For each listed label sum its weighted prices on all compatible locations, maximizing over a single residue modulo $\gcd(m,48)$ subject to the first table and the case at 486. For each of the 16 unlisted groups take the maximum over one binary address modulo 16, and one ternary digit if specific, by [uniform completion](../quarter389/README.md#tests-and-low-prices). For regions 0 and 1 apply [the increment comparison](../quarter389/README.md#high-charges-on-a-binary-tree) with two halves, four quarters and the two eighths of quarter $2(1-s)$ in place of that quarter at depth four. All ternary thresholds still depend only on ranks. The argument for monotone increments applies with [the same supermodular upper bound](../even28/README.md#ruling-out-01011-by-quarters). Use all signed `eq` records as in [exact elimination](../quarter389/README.md#exact-elimination).


## Improving the high cost on partial rows

The fraction occupied inside a terminal rank cell can vary across its refinements. A single maximum for the whole charge overestimates contributions already present at lower ranks. Here is a refinement using two axes at once. Apply it only to the whole tests in regions 3 and 5.

Fix the three low-prime rank indicators. Average over those conditional ranks with the common reference law of [the weighted inequality](../rederive339/README.md#reference-cells). Write $G(t,u)$ for the resulting conditional high cost at exact binary and ternary ranks $t,u$. This includes the same sum over later stages as in the definition of $X$. The active sets are increasing. Each activation requires two coordinatewise thresholds at fixed other ranks. Hence the active set at the meet is exactly the intersection of the two active sets. The active set at the join contains their union. Monotonicity and supermodularity of the upper comparison give nonnegative mixed differences of $G$. This uses the same schedule for every choice of ranks.

In a cell terminal on both axes let $T,U$ have the independent conditional rank laws given $T\ge4$ and $U\ge2$. The occupied fraction $f(T,U)$ is computed by counting the points of the compressed row diagram in each rank rectangle divided by the rectangle size. It is constant after truncating these two ranks at 8 and $J$. The charge $G$ may still vary beyond those truncations. Decompose $G(T,U)$ into the four nonnegative terms

```math
 G(3,1),\quad G(T,1)-G(3,1),\quad G(3,U)-G(3,1),\quad G(T,U)-G(T,1)-G(3,U)+G(3,1).
```

Write $X_{ab}$ for its conditional averages at the indicated coarse ranks with the other indicators fixed. By independence and nonnegativity, the mean of $fG$ is at most the sum of the following four entries.

| Occupancy factor | Charge multiplied by this factor |
|---|---|
| $\mathbb E f$ | $X_{31}$ |
| $\max_t\mathbb E_U f(t,U)$ | $X_{41}-X_{31}$ |
| $\max_u\mathbb E_T f(T,u)$ | $X_{32}-X_{31}$ |
| $\max_{t,u}f(t,u)$ | $X_{42}-X_{41}-X_{32}+X_{31}$ |

For example the second term depends only on $T$ before multiplication by the fraction. Integrating out $U$ bounds the multiplier by the largest conditional average in that row. When only one rank is terminal, keep the other rank fixed and use its ordinary value throughout. There are then just two terms, the baseline times the average and the increment times the maximum. With neither rank terminal use the fraction directly.

Multiply this comparison by the original cell mass and density factors before collecting coefficients. The coefficient on an earlier cell may become **negative**, including on cells with zero direct occupancy. Retain its sign through the exact elimination. [One implementation](refine.py) enumerates refined cells. [The other](confirm.py) computes rectangle areas directly, using that for the decreasing row diagram the mean over one coordinate is largest at the innermost strip of the other.

## What changes in the obstruction

The two [feasible projections](../barrier389/README.md) meet the restrictions here. Their feasibility argument bounds the union of the pure classes on the original test domain while retaining the other prices. Here the initial cuts at 162 and, in fr1 and fr2, 486 reduce the domain **before** calculating any subsequent mixed or high price. The adaptive search also changes the low caps. A contradiction after these changes applies to every admissible allocation of high charges, including allocations different from those in the two examples.

## Exact comparisons

Use the sum of the `p` multipliers for normalization. The final column is the floor of $10^{15}$ times weighted demand minus all weighted upper costs, divided by this normalizing sum.

| File | Regional tests | Total records | Floor |
|---|---:|---:|---:|
| fr0 | 113 | 509 | 1,937,167,941 |
| fr1 | 99 | 517 | 733,278,678 |
| fr2 | 85 | 475 | 50,260,295,347 |
| fr3 | 210 | 582 | 203,434,927 |
| fr4 | 89 | 540 | 95,103,613,385 |
| fr5 | 131 | 502 | 14,062,070,240 |
| fr6 | 199 | 637 | 279,706,869 |
| fr7 | 87 | 493 | 1,510,466,912,540 |

Strict positivity contradicts the required mass inequality in each case. This excludes the two families. **No argument here forces the two tables when 28 and 40 are both odd.** In particular other placements at 162 or 192 remain possible in the analysis of $(10,6)$.

## Consequence for the position of 162

Keep all the assumptions except the restriction at 162. In any putative cover **162 must occur with an originally even residue**. In fact for each allowed selection of columns and rows in the two smaller regions, after the cuts at 96, 108, 192 and 256, that selection must contain a private point of the class at 162. Otherwise, since 162 misses the two large regions, discard it and use fr4 or fr5, deleting an arbitrary row in region 0. Every retained point would still be covered, which is impossible by the same comparisons. Here a private point belongs only to the indicated class in the original covering.

The same argument forces **at least 10 private points distinct modulo 256 on side 0, and at least two on side 1**, for each such selection. Let $k$ count the columns modulo 256 containing private points of 162 in the selection. There is only one possible row modulo 81, since $162=2\cdot81$. Within the selected domain, removing 162 leaves holes in at most $k$ residue classes modulo 20,736, all in a single region $z$ equal to 3 or 5. Charge those holes directly by their starting mass. This is valid because the measure after all later stages has marginal on the first two coordinates bounded by its initial marginal. The holes cost at most $k/20736$ in each test of region $z$ and zero in every other test.

If $W$ is the total test weight, $W_z$ the weight at $z$ and $L$ the floor in the table for fr4 or fr5, coverage would require

```math
 k W_z 10^{15} \ge 20736 W L.
```

The [integer check](columns.py) shows this fails for $k=9$ on side 0 or $k=1$ on side 1 in either region. The binary relabelings preserve distinctness modulo 256.

In particular, when 162 is in the same region as 108 their rows modulo 27 must differ, since the entire row of 108 can be discarded. Among the 50 exceptions, the [row audit](transfer.txt) finds 38 with three width-3 rows modulo 9 in the region sent to 5. Any one of those rows can be bypassed by selecting the other two. Thus 162 must be in region 3 for these 38 pairs. On side 0 this contradicts fr6. On side 1, now that 162 is in region 3, return to the original cover and use the larger selection with all three rows above the digit sent to 5. This contradicts fr7. Hence **both sides are excluded on these 38 pairs without any restriction at 162**, still under the other hypotheses. For the other 12 pairs, including $(10,6)$, that choice is unavailable. In particular on side 0 of $(10,6)$ the only remaining possibility for 162 is region 5.

## Replay

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B transfer.py
python3 -B directions.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -B columns.py
~~~

The [selection audit](transfer.txt) checks all 1,056 initial pairs and 54,432 pure multiplicity maxima on the large regions with one ternary row removed at 162. The [directions audit](directions.txt) checks the eleven compatibility sets and the row choices at 486. The [primary replay](replay.txt) and [independent calculation](confirm.txt) check the final widths and uniform upper prices with 768 free. Omit `--fast` to use pure Python low prices in the primary replay.

### Optional proposal search

Use [the numerical dependencies](../priorities/README.md#replay). The search begins from finite lists of orders. Only the exact checks above certify contradictions. The [adaptive routine](adaptive.py) interpolates the part of the trial cost outside the mixed list as a multiaffine function of the three density factors. It searches locally with integer steps in the caps, reevaluating mixed prices. Floating point proposals need not reproduce the same simplex basis on every installation.

First, the following commands reproduce [side0](side0.json.gz) and [side1](side1.json.gz), with 768 reserved in region 5. They do not use the refined profiles. The second uses a [saved list of initial orders and caps](seed1.json.gz). For the earlier two comparisons see [the first calculation](reserved.txt) and [the second](reserved-independent.txt).

~~~sh
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/a0.gz 0 adaptive 27_23 162 0 0 0
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/a1.gz 1 adaptive 11_3 486 1 0 0
~~~

Starting with the two stored `side` files, free 768 and refine the two terminal ranks. The eight outputs correspond to the eight rows of the comparison table.

~~~sh
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr0.gz 0 adaptive 27_23 162 1 0 1 --free768
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr1.gz 1 adaptive 11_3 486 1 0 1 --free768
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr2.gz 1 adaptive 11_3 486 1 0 1 --free768 --opposite
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr3.gz 1 adaptive 11_3 162 1 0 1 --free768 --small486
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr4.gz 0 adaptive 27_23 162 1 0 1 --free768 --at162 0
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr5.gz 1 adaptive 11_3 162 1 0 1 --free768 --at162 0
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr6.gz 0 adaptive 27_23 162 1 0 1 --free768 --at162 3
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/fr7.gz 1 adaptive 11_3 162 1 0 1 --free768 --at162 3 --wide38
~~~

The last four commands additionally use the orders in fr0 through fr3. The four integers after the pair of addresses set the largest ternary reservation, the heuristic for scoring trial orders, a cutoff for additional fixed addresses (zero here) and the option to sharpen the high profile. The search also starts with a restriction at 70. All the exact comparisons maximize over its placements.

### Remaining numerical experiments

[These probes](probes.csv) are for the smaller geometry of $(10,6)$, with the same other restrictions used by the search. Use the fr6 command above on side 0, or the fr7 command without `--wide38` on side 1, replacing `--at162 3` by `--at162 5` for the other region. The `small` runs instead use `0 1 0 1 --free768 --at162 small` after the pair of addresses. They charge 162 in either smaller region without deleting its row first. The column of objectives gives the printed value in thousandths. A negative value at the stated iteration count is inconclusive. The two entries for side 0 and region 3 illustrate this distinction, with a negative trial at iteration 24 followed by a positive proposal at iteration 28 and a separate exact certificate.
