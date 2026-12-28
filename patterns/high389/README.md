# Combining unrestricted targets with two binary halves

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

The comparisons of [the independent derivation](../rederive339/README.md) with records `p`, `H`, `d0` and `d1` admit the pooled allowances [assembled here](prices.py). Their sum including the remaining common error is **0.1054126331777381**. The allowances are cellwise. A particular weighted comparison uses its own coefficients and need not gain a fixed fraction. The statement applies to whole regions and to the two binary halves. No old assignment discounts, `W` records or mixed high payments are included.

We assume the numerical upper and lower bounds and the high-stage rules in the following packages by Sergio Pérez. These inputs remain subject to external review.

* [Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1), in particular the Note 8 schedule and Note 25 early table.
* The 26 December base in [the 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27), `06-comparisons`, specifically `adaptive-high/LEMMA.md` and the `adaptive-slices` estimate `big211.txt`.
* The 27 December update in that release, `packages/1-prices`, specifically the ordinary `terrace-plus` estimate including its localization, `nested-targets/LEMMA.md` and the lower bounds of `nested-targets/README.md`. These names abbreviate the corresponding component archives.

## A single choice of law

Fix a finite pool containing the given family and all additional labels required by the finite lower bounds. Choose a **single** schedule for every region, half and test before considering any assignments.

1. Through 61 use the unrestricted rules of `whole61.txt` in `nested-targets`. A target need not be divisible by 3. Use the ordinary rule at 61.
2. At 67 through 211 use the load-dependent comparison of `adaptive-high`, with deletion restricted to future labels divisible by the donor and by 3. Use ordinary stages thereafter.

For any subset of the high labels active after the five low coordinates, let $F$ be the high loss comparison with this schedule. By Sections 1–2 of the adaptive lemma and Sections 1–5 of the nested lemma, $F$ vanishes at the empty set, is increasing and is supermodular in the active set. In particular these facts apply after labels are removed to make a half test. At the junction the later functional depends only on labels ending after 61. The nested argument allows such an increasing supermodular terminal cost. A targeted label at an earlier prime ends by 61 and ceases to affect the later functional. These are set-function properties of the upper comparison. The actual choice of a measure to certify that upper bound can depend on the input set.

After conditioning on the ordinary high ranks through 61, the labels ending later have exactly their ordinary activations. None were targets. Thus the savings at endpoints through 61 and the savings on the later functional add. This uses the argument of Section 4 of `nested-targets/README.md`, which only needs the endpoint restriction for the junction. Dropping the divisibility-by-3 condition on the **early** targets preserves it. In the later donor lower bounds the factors for earlier donors through 61 are now one. Keeping the old factors in $[0,1]$ is conservative. The later donor terms therefore remain valid. No donor through 61 is charged again.

## Two low coordinates

The positive-part proof in [Section 4](../rederive339/README.md#why-independent-ranks-suffice-for-later-stages) for the ordinary high sum needs a generalization to $F$. Here is the rectangle argument, following the insertion method of Section 2 of the nested lemma.

Condition on the first of the primes 5, 7 and 11. Call the remaining two axes $q,r$. Each eligible label $j$ requires a rectangle $C_j\times D_j$ of prime-power cylinders with full axes allowed. The low flow measure is a subprobability satisfying

```math
 \mu(C_j\times D_l)\le u_j v_l
```

for every pair $j,l$. The bounds are one on a whole axis and $\gamma_q/q^a$ or $\gamma_r/r^b$ at a positive depth. This uses both the joint and marginal density bounds, including when $j$ and $l$ differ. On each axis cylinders are disjoint or nested.

For a set $A$ of labels let $c_l(A)$ be the increment for $l$ in $A$ in decreasing order of $v_l$ with fixed ties, and zero when absent. Increments are nonnegative and nondecreasing under inclusion by supermodularity. Their weighted sum

```math
 G(A)=\sum_l v_l c_l(A)
     =\mathbb E_V F(\{l\in A:V\le v_l\})
```

for a uniform $V$ is increasing and supermodular, being an average of restrictions.

Insert the $C_j$ in increasing depth order with fixed ties. On $C_j$ the previously present label set $A$ is constant, since earlier cylinders contain it or miss it. Write $`A'=A\cup\{j\}`$. At any fixed first-axis point the increments $c_l(A')-c_l(A)$ telescope over the insertions containing it. At a second-axis point keep just the increments for $l$ whose $D_l$ contains that point. At the end their sum dominates $F$ of the actual active set by increasing differences, since the telescoped marginal for each retained label used a superset of its actual predecessors.

All increments are nonnegative. Integration bounds the cost of insertion $j$ by $u_j[G(A')-G(A)]$. Replace $A$ in this difference by the full set of predecessors of $j$, using supermodularity of $G$. Summation in the first-axis order gives

```math
 \mathbb E_{U,V} F(\{l: U\le u_l,\ V\le v_l\}),
```

where $U,V$ are independent uniforms. This proves the required independent-rank bound. The single remaining low prime and the row compressions on 2 and 3 use the one-axis increasing-differences argument. All these restrictions and averages preserve increasing supermodularity.

## Whole and half charges

At fixed low ranks in a region use sets $A,B_0,B_1$ of active high labels. The first set consists of labels having binary valuation one. The other sets consist of labels having higher binary valuation in their respective halves. Define

```math
 X=F(A\cup B_0\cup B_1),\quad X_*=F(A),\quad
 D_0=F(A\cup B_0)-F(A),\quad D_1=X-F(A\cup B_0).
```

Each $D_h$ is nonnegative and increasing with the ranks. Increasing the underlying set while keeping a disjoint increment fixed can only increase the difference, and enlarging the increment can only help. Thus $`X_*+D_h`$ dominates $`F(A\cup B_h)`$ for each half, and $`D_0+D_1=X-X_*`$. Setting the binary rank to one gives exactly $X_*$. Also $X$ has nonnegative mixed differences in distinct rank axes. For two rank vectors the active set at their minimum is the intersection, while the active set at their maximum contains the union. Coupling unchanged ranks identically and raised ranks in increasing order gives the same inequalities after averaging in the 96 capped cells. This justifies the shape and half records.

At ternary rank zero only the common labels of each parity are active. Write their sets as $C_s$ and the additional sets in each region as $Y_z$. At fixed ranks supermodularity gives

```math
 \sum_{s=0}^1 F(C_s)
 +\sum_{z=0}^5 \left[F(C_{\lfloor z/3\rfloor}\cup Y_z)-F(C_{\lfloor z/3\rfloor})\right]
 \le F\left(\bigcup_s C_s\cup\bigcup_zY_z\right).
```

Indeed add the common sets, then the disjoint additional sets, each time enlarging the base in the corresponding increment. The right side is bounded by the pooled estimate after averaging. The common contribution may differ from its ordinary value because unrestricted targets are used. The inequality only needs the same $F$ in all terms. Thus the two maximizations and common error calculation of [Section 5](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them) still apply.

## Numerical check

All entries use scale $10^{16}$. The first calculation takes the Note 25 early table and the ordinary `terrace-plus` outer table with its localized error. In each of the 96 cells it subtracts the recipient rows of `whole61.out` and the donor rows strictly above 61 of `merged61.txt`. The latter rows come from `big211.txt`. The common error remains 64 units and is paid once.

| Quantity | Units |
|---|---:|
| Ordinary, with common error | 1063494334823794 |
| Early saving through 61 | 8533141564904 |
| Later saving | 834861481509 |
| Combined upper bound, with common error | 1054126331777381 |

The [second calculation](confirm.py) reads `localized.txt` directly and reconstructs the later deduction as the total row of `nested-payments/merged.txt` minus the total row of `nested-targets/specific61.out`. It checks that the replaced rows coincide. The comparison checks the assembly of the supplied tables. It does not regenerate their underlying prime and rank computations.

Use the directories of [the earlier replay](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B compare.py "$NOTE25" "$UPDATE"
~~~

Compare [the output](compare.txt). The callable interfaces are `prices.table(update, core)` and `confirm.revised(note, update)`.
