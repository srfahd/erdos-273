# Simultaneous binary and ternary tests at (10,6)

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional scope

Can a finite set of single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime, cover the integers? We derive additional necessary conditions. Retain the [combined high estimates](../high389/README.md) with the external hypotheses there, including the tables and stage comparisons of Sergio Pérez. Consider case 389 with

```math
 (a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Use the twelve pairs $(a_{36},a_{72})$ in the [transfer audit](transfer.txt). Use the transformed coordinates of [the preceding theorem](../trim162/README.md#transformed-coordinates-and-uniform-selection). Thus translate by one, permute the first ternary digit separately on each parity, and use the simultaneous binary normalizations there. A region is indexed by $z=3(x\bmod2)+(x\bmod3)$. Regions 0 and 1 are full. Regions 3 and 5 are smaller.

**Additional hypotheses.** The following are the same two templates as in [the preceding theorem](../trim162/README.md#conditional-theorem), now without the restriction at 162. For $s=0,1$ use the following residues modulo $\gcd(48,m)$ in the transformed coordinates.

| $m$ | 10 | 22 | 28 | 30 | 40 | 42 | 60 | 66 | 88 | 100 | 112 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $s=0$ | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 4 | 4 | 0 | 4 |
| $s=1$ | 0 | 0 | 0 | 0 | 2 | 4 | 0 | 4 | 0 | 2 | 0 |

Require 96 in region $3+2s$, both 108 and 192 in region $5-2s$, and 256 on the transformed odd parity. As before, a missing class or one missing all four initial regions can be given a nominal placement. The finer digits are free. The earlier theorem requires 162 to occur in region 5 for $s=0$, or region 3 or 5 for $s=1$.

**Conclusion.** Under these assumptions neither template admits a cover, for any placement of 162. Together with [the earlier comparisons](../trim162/README.md) this removes the restriction on 162 for both templates on all 50 exceptions. The table of eleven residues and the four requirements at 96, 108, 192, 256 remain hypotheses for this argument. They have not been deduced from the two required odd parities at 28 and 40. The entire pair $(10,6)$ and Erdős problem 273 remain open.

There is an equivalent relative description of the first table. All eleven classes have transformed even addresses. Require 30 and 60 in one large region, 42 and 66 in the other. The binary conditions are

```math
 a_{28}\equiv a_{88}\pmod4,\quad a_{88}\equiv a_{112}\pmod8,\quad
 a_{40}\not\equiv a_{88}\pmod8,\quad a_{40}\equiv a_{100}\not\equiv a_{60}\pmod4.
```

Here all addresses are transformed. Set $s=0$ if 28 and 40 agree modulo 4 and $s=1$ otherwise. Indeed we can exchange the large regions and flip the second binary digit, the third digit within either half and the fourth within any quarter. These operations apply to the entire transformed even parity and all classes on it. They give the displayed representatives and preserve the relative conditions. The [orbit check](symmetry.py) enumerates [16 and 32 tuples](symmetry.txt) respectively.

## Geometry with one common address for 256

After the first seven deletions, each small region has two surviving rows modulo 9. In region 3 one has columns 7, 11 and 15 modulo 16 and the other only 11. In region 5 both have 7, 11 and 15. Work modulo $256\cdot81$. Write $A$ for the columns 3 modulo 8, $B$ for those 7 modulo 8. A broad row has 16 and 32 columns in these two parts. A narrow row has 16 and zero. Each row has nine lifts.

Discard the three rows modulo 81 potentially hit by 108 in its region and one row hit by 162 in its region. If fewer rows were hit, extra rows can be discarded. For a uniform bound take the following numbers of broad and narrow rows.

| $s$ | Region of 162 | Broad in 3 | Narrow in 3 | Broad in 5 |
|---|---:|---:|---:|---:|
| 0 | 5 | 9 | 9 | 14 |
| 1 | 5 | 6 | 9 | 17 |
| 1 | 3 | 5 | 9 | 18 |

Indeed any broad row can be trimmed to a narrow one by keeping just $A$. The [audit](transfer.py) checks all 243 ternary address pairs in each case.

On each of these rows the class at 96 can cost eight columns in its region, and 192 can cost four in its region. A class at 256 can cost one column in both regions, in the **same part**. Each of the three costs belongs entirely to one part. Charge any missing cost to a nominal part, trimming unused columns. Let $\alpha,\beta$ be the resulting widths in $A$ in regions 3 and 5 respectively. They are the same on the narrow and broad rows of a region. The total broad widths are $39+4s$ and $43-4s$. The two widths in $A$ have the same parity. Directly enumerating the choices for 96, 192 and 256 gives the following possibilities.

| $s$ | $(\alpha,\beta)$ |
|---|---|
| 0 | (7,11), (7,15), (8,12), (8,16), (15,11), (15,15), (16,12), (16,16) |
| 1 | (11,7), (11,15), (12,8), (12,16), (15,7), (15,15), (16,8), (16,16) |

These are guaranteed subdomains. Overlapping classes only leave more points. When 486 has a residue in region 0 or 1 we can instead use rows modulo 243. Repeat every width in the table three times and remove a single row in the indicated large region. That region has 80 rows instead of 81. Where 486 is charged directly it can be restricted to the small regions after dealing with both large ones. Missing classes and classes missing the selected domain can always be treated by deleting arbitrary additional points. Use a single choice of domain throughout each comparison.

## Prices in the small regions

Retain the [binary tests and conventions](../quarter389/README.md#tests-and-low-prices), with [the two eighths at depth four](../trim162/README.md#prices-and-binary-increments) in regions 0 and 1. In regions 3 and 5 we may use the whole domain and its two disjoint parts $A,B$ at $(l,u)=(3,1),(3,3)$, where $\lfloor x/2\rfloor\equiv u\bmod 2^{l-1}$. A listed label pays on each test compatible on the shared digits. In particular a label with binary valuation at most two may pay on both parts. Classes prime to 3 use the same binary address in both regions. The unlisted bound uses uniform completion of the binary digits as in the quarter argument. For pure labels use the [upper bound by decreasing widths](../trim162/README.md#prices-and-binary-increments). For mixed labels the [flow and singleton calculation](../rederive339/README.md#3-derivation-of-the-low-prices) uses singleton 5 and target 7 throughout.

For high charges in a small region, telescope the same increasing supermodular upper comparison as in [the binary tree](../quarter389/README.md#high-charges-on-a-binary-tree). Use all contributions up to binary rank two as the baseline. At depth three split the labels of binary valuation three by part. At depth four split the labels of valuation at least four the same way, at their actual activation thresholds. Assign labels missing both parts to either one, consistently across the parity. The two increments at each depth sum to the difference of the whole charges. Their values increase weakly in each nonbinary rank. At ternary rank zero use the same increments in both regions. The larger base used in the telescoping comparison only increases a retained increment.

There is a subtlety in using the [two-axis refinement](../trim162/README.md#improving-the-high-cost-on-partial-rows) on these parts. **First bound the charge pointwise.** At exact ranks $T\ge3,U$ and fixed other ranks, the bound for part $g$ is

```math
 Y_g(T,U)=G(2,U)+D_{3,g}(U)+D_{4,g}(T,U),
 \qquad D_{4,g}(3,U)=0,
```

where $G$ is the whole charge and the increments have the order just specified. Then apply the refinement to $Y_g$ itself. The binary increment from 3 to $T$ is nonnegative. The ternary increment of $Y_g(3,U)$ from rank one is nonnegative. The mixed difference based at $(3,1)$ is $D_{4,g}(T,U)-D_{4,g}(T,1)$, nonnegative by monotonicity of this increment in $U$. These signs suffice for both terminal ranks, and the same argument gives the one-rank versions. This allows signed coefficients after refinement. Substituting pointwise upper bounds into an expression with negative coefficients would be unjustified.

## Splitting a binary test again modulo 9

This step is used in the two large regions. In region 0 select the row of 180 modulo 9 if this class belongs there, and any row otherwise. In region 1 do the same with 126. Under the first ternary digit on the transformed even parity, permute the second ternary digits independently to give the selected rows residues 0 and 1 modulo 9 respectively. Apply each permutation to all classes at once. All partitions modulo even integers are preserved, and all 11 entries of the first table use at most one ternary digit. These normalizations place no extra condition on a cover.

Inside any binary test $V$ in one of these regions we may use the selected row as test 0, and the two other rows together as test 1. Both use the same parent and the same two choices of rows throughout the proof. Before any deletion at 486, let $F_i$ be the high comparison on the active labels compatible with $V$ at ternary rank $i$, fixing all the other ranks. Temporarily take the terminal rank $i\ge2$ exactly. Define $F_{i,h}$ by retaining from that set just the labels compatible with test $h$, $h=0,1$. The two retained label sets have union the parent set, and intersection the rank-one set. Thus

```math
 F_{i,0}+F_{i,1}\le F_i+F_1.
```

Write $G_i$ for the charge obtained by the binary increments for $V$ at rank $i$. We have $G_i\ge F_i$, $G_1\ge F_1$ and $G_i\ge G_1$. The last inequality follows by monotonicity of the individual binary increments in the ternary rank. There exist nonnegative numbers $T_0,T_1$ with

```math
 T_0+T_1=G_i-G_1,\qquad F_{i,h}\le G_1+T_h.
```

Indeed if exactly one excess $F_{i,h}-G_1$ is positive, it is at most $G_i-G_1$. If both are positive their sum is at most $F_i+F_1-2G_1\le G_i-G_1$. If neither is positive the claim follows from nonnegativity. Distribute any surplus arbitrarily. In particular we need no comparison between the increments $F_i-F_1$ and $G_i-G_1$.

Average these choices over the terminal ternary rank and the other ranks in the reference cell. For each binary test they may be chosen separately. Rank one costs $G_1$ times its occupied fraction. At rank at least two, charge $T_h$ in full and $G_1$ times the **mean** occupied fraction. Indeed the baseline is independent of the exact ternary rank within the terminal cell, and the binary test fills its full width on every retained row. With 81 rows per large region on the lifted grid, the special row modulo 9 occupies 27 of them. If 486 deletes one of those 27, the mean for that special test is $26/27$. Otherwise both tests have full terminal occupancy. The fractions at rank one are given directly by the decreasing widths. For instance, 53 retained rows out of 81 give $26/54$ at rank one. No variation of the cap is permitted within a single test.

### Six subsets with the same three increments

In the last four comparisons, 486 is confined to the small regions. For region 1 we allow all six nonempty proper subsets of the three rows modulo 9. Index a row by the digit $d=\lfloor(x\bmod9)/3\rfloor$. Test $2d$ selects the singleton $d$ and test $2d+1$ selects its complement.

At the same fixed ranks as above, let $f(S)$ be the high comparison on all the rank-one labels compatible with the binary test, together with the additional active labels whose second ternary digit lies in $S$. This is an increasing supermodular function of $S$, since the three additional groups are disjoint and the underlying comparison has increasing differences. We have $f(\varnothing)\le G_1$ and $`f(\{0,1,2\})\le G_i`$. Put

```math
 g(S)=\max(0,f(S)-G_1).
```

This too has increasing differences. Indeed the positive-part function is convex and increasing, so its increment increases both with the starting value and with the nonnegative step. Both increase weakly when the base set is enlarged. Take the three successive increments of $g$ along the order $0,1,2$. On any subset their sum over that subset dominates $g(S)$ by telescoping in the same order with smaller bases, since $g(\varnothing)=0$. Their full sum is at most $G_i-G_1$. Increase the increments to exhaust the surplus. Thus simultaneously for **all** six subsets,

```math
 T_d\ge0,\qquad \sum_d T_d=G_i-G_1,\qquad
 f(S)\le G_1+\sum_{d\in S}T_d .
```

These bounds can again be averaged over the terminal cell. All six tests have full terminal occupancy since 486 deletes no large row here. This establishes the common choice of increments even for overlapping subsets. With just the singleton 0 and its complement one can split the complement's increment arbitrarily between its two digits.

### Elimination and low labels

For clarity take coefficients multiplying conditional charges before they are multiplied by cell mass. After weighting the tests let $t_d$ be the sum of coefficients on all subsets containing $d$ at one binary test and one cell. Pay for those terms by adding

```math
 \theta (G_2-G_1),\qquad \theta\ge\max_d t_d ,
```

where $G_2$ now denotes the average over the terminal rank. The signed `t` record of value $v$ gives $\theta=\max(-v,\max_d t_d)$ in these units. Use zero for a missing record. On conditional charges with the mass already included in the coefficient the extra candidate is $-v\mu_i$, where $\mu_i$ is the cell mass. Expand both binary charges with their signs, then apply [the usual elimination of the binary increments](../quarter389/README.md#exact-elimination), the whole high charges and the common error. The first implementation uses mass-weighted variables and the second uses conditional variables. In particular, when moving a coefficient from a terminal cell to the earlier one, the former multiplies by the ratio of their masses.

For each listed label maximize over a single address modulo $\gcd(144,m)$, with the two normalizations above. A label with ternary valuation at most one can pay on every subset, and a label with higher valuation only on subsets containing its own digit. The 16 unlisted groups are handled by uniform binary completion as before. In a group divisible by 3 complete a missing second ternary digit uniformly as well. If the exponent is one, the uniform starting class meets one third or two thirds of the ternary choices before the other cuts. This is precisely the probability that the completion is in the appropriate subset. A group prime to 3 can be charged on every subset. The maximum over completions bounds the resulting average. All tests reuse the same address for each label.

## Exhaustion

The [manifest](manifest.txt) specifies a file, $s$, the region of 162, $\alpha$, $\beta$, a code for 486, then optional codes for 352 and the ternary rows. A zero width in the $\beta$ field means that region 5 is only used whole. For `e15` region 3 is also used only whole. There we need a width of 15 on each narrow row and 43 in total on each broad row, which also handles $\alpha=16$.

* For 486, code $-1$ is unrestricted. Codes 0 and 1 delete one row in the corresponding large region. Codes 10 and 11 refine code 0 according as the deleted row lies in the special row modulo 9 or its complement. Codes 12 and 13 do the same for code 1. Code 2 charges 486 at its best placement among the small regions.
* For 352, zero allows any placement. The pair $12,-12$ splits on being 12 modulo 16. In the four-way split, 3 and 7 refer to the two odd residues modulo 8 that can meet a small region. A residue 1 modulo 4 misses both, so can be assigned nominally to 3. The other two cases are 8 modulo 16 and all remaining even residues, coded $8,-88$.
* For the last code, zero leaves the rows unrestricted after normalization. A negative code $-m$ puts label $m$ outside region 1. If all of 126, 198, 396 belong to region 1 then 126 and 198 can be on the same row modulo 9 (code 1), or on different rows (code 2). For code 1 the two normalized residues modulo 9 are both 1, with 396 free. For code 2 the residues can be taken to be 1 and 4 by a permutation of the second ternary digit in region 1. The row of 396 in region 1 remains arbitrary. These cases are only used when 486 is in a small region.

For $s=0$ there is one comparison for each of $\alpha=8,15,16$. At $\alpha=7$ use two large-region deletions and the two-way split of 352 for the remaining case. For $s=1$ and 162 in region 5 there are seven direct comparisons and, at $(11,7)$, two large-region deletions and four cases for 352. With 162 in region 3 the widths with $\alpha\ge15$ use `e15`. Two other widths use a single comparison each, and $(12,8)$ takes three choices for 486. At $(11,7)$ the two refinements of code 0 take one comparison each. Each refinement of code 1 takes the four-way split. Code 2 takes three comparisons for a label outside region 1, one for equal rows and four for distinct rows.

The [coverage audit](coverage.py) enumerates 65,536 joint binary addresses, 243 choices for the rows at 108 and 162, 18 residues for 486 after normalization, 16 residues for 352 and $4^3$ possibilities for the three labels in the last split, allowing an outside placement at each. It takes intersections of the sets of applicable comparisons, grouping equal sets with their multiplicities. This checks [293,534,171,136 reduced tuples per case](coverage.txt), including overlaps. Some comparisons can apply to the same tuple. Only one is needed.

## Contradictions and replay

In each comparison add the test demands with their certified weights and subtract the four upper prices for listed pure labels, mixed labels, high charges and the unlisted remainder. A cover requires the resulting gap to be nonpositive. Divide by the sum of test weights, multiply by $10^{15}$ and round down for the last column.

| $s$ | Region of 162 | Comparisons | Tests | All records | Minimum scaled margin |
|---|---:|---:|---:|---:|---:|
| 0 | 5 | 7 | 1,157 | 4,440 | 308,308,814 |
| 1 | 5 | 13 | 2,065 | 9,231 | 78,119,317 |
| 1 | 3 | 24 | 5,122 | 21,987 | 307,996,539 |

All 44 lower bounds are positive. The [first replay](replay.txt) and [independent calculation](confirm.txt) give identical rounded margins, using different implementations of the low prices, profiles and high elimination. Together with exhaustion this proves the conditional conclusion. Both computations rely on the same external estimates.

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run the following with assertions enabled.

~~~sh
python3 -B transfer.py
python3 -B symmetry.py
python3 -B coverage.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The integer accelerator for `--fast` is optional. To check a single comparison append its manifest line as separate arguments. The gzipped JSON stores the weighted records. A `p` record has the location, an optional ternary subset index, the three caps and the mixed order. The other records are `D` for ordered increments, `eq` for their total, `H` for whole-charge shape inequalities and `t` as above.

## What happens if an address is released

[This diagnostic](sensitivity.csv) keeps the 44 weighted comparisons fixed. For each of the eleven entries independently, recompute its price at every residue modulo $\gcd(48,m)$ and report the minimum scaled margin over both the residues and the comparisons within that case. The optimizing leaf and residue are included. Each of the 33 minima is negative. Thus a direct reuse of every comparison with that change fails. A new combination, additional branching or a different normalization might improve this. A negative margin gives no construction of a cover.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast --relax | python3 -B sensitivity.py
~~~

For optional numerical searches install [the numerical dependencies](../priorities/README.md#replay) and build `quick.so` there. Pass a case name from the manifest and optionally files whose orders and caps should be repriced on the new geometry. The first command restarts one difficult case. The remaining probes release 112, with a limit of twelve separation rounds. Search trajectories can vary with the LP solver. A proposed list of weights needs exact replay under its own assumptions.

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new.gz unified8 unified8.gz
for case in small6 d28 unified8
do
  python3 -Bu search.py "$NOTE25" "$UPDATE" "/tmp/free-$case.gz" "$case" "$case.gz" --free112
done
~~~

The last scaled objectives in the three twelve-round probes were approximately $-0.04892$, $-0.04203$ and $-0.03939$ in thousandths, respectively. All three are inconclusive.
