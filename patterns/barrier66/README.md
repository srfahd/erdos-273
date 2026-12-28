# Integral destinations and an obstruction for real caps

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## What the comparison can prove

Consider the [555T relaxation](../barrier0100/README.md) with the [combined high constraints](../high389/README.md), singleton 5 and target 7. Use the same pure cylinder bounds, unlisted groups and whole-region comparisons. Impose **one destination for each of the 517 mixed labels, 27 remaining pure labels and 16 tail groups**. Fix 150 in region 0, 100 and 250 on the large parity, and 40, 60 and 100 in the same binary half. Use the region of 60 specified by the word. Include the discount at five from 10, 30, 40, 60, 100, 150 and 250. No quarter tests or extra discounts for other moduli are used.

For **each of the [six remaining words](../force66/audit.txt)**, no nonnegative combination of the [919 regional tests](../barrier0100/menu.py) with these discounts can give a contradiction, even allowing **every order** of the 517 mixed labels. For **five words** this remains true for **all real caps simultaneously**, with

```math
0\le\delta_p\le1-1/p,\qquad p=5,7,11 .
```

| Word | Integral destinations and high point for 919 tests | Minimum surplus in units of $10^{-15}$, rounded down | Point for all real caps |
|---|---|---:|---|
| `0100000` | [Finite](0100000.json) | 79292374834 | [Real](real/0100000.json) |
| `0100100` | [Finite](0100100.json) | 1155064573668 | [Real](real/0100100.json) |
| `0100103` | [Finite](0100103.json) | 486701127682 | [Real](real/0100103.json) |
| `0101000` | [Finite](0101000.json) | 7328961254 | [Real](real/0101000.json) |
| `0101100` | [Finite](0101100.json) | 507386911914 | [Real](real/0101100.json) |
| `0101103` | [Finite](0101103.json) | 4188628540 | Open |

An integral destination gives a region or parity. It leaves finer residues unspecified. The high charges are variables of the relaxation. **None of these points is a covering system.** The obstruction concerns exactly the upper bounds specified here. In particular, even an exhaustive search over destinations and caps using those bounds would need some further ingredient to refute the five examples. [Keeping the rows of 270 and testing quarters](../row270/README.md) changes the inequalities.

## Loss at five and orders

At a point on the first two axes the [joint saving](../joint0003/README.md#the-binary-calculation) uses $H(n)=(\min(800,n)-1000\delta_5)_+/(1000-1000\delta_5)$, with $n$ measured in thousandths. Both quarters opposite 40 have length sum at least $b$, equal to 448 in region 0 and 208 in region 1. Put $c=b+40+200[z=\text{region of }60]$. The two quarters in the half of 40 have lower bounds $c,c+200$. After sorting, use $H(b)$ on binary ranks at least two and $(H(c)+H(c+200))/2$ on rank one. The two outer quarters have the same compressed rank. The full mean applies on pure cylinders of binary valuation one. For the other pure cylinders and unlisted groups prime to 5 use the minimum. On the small parity all discounts are zero.

The first component of each point lists integer weights with denominator $10^{11}$. Every label has one allowed destination with full weight. The second component provides the high variables at the same scale. The checkers verify the shape constraints, shared baseline and pooled budgets with no extra error. At a fixed destination the active mixed labels form a subset. Its supermodular upper cost is exactly the sum of its increments when these labels are first in the order. Every other order charges at least as much by increasing differences. Thus verifying the active prefix suffices for all orders, before rounding. A surplus is the sum of charges minus demand.

For the finite menu the [first verification](replay.txt) subtracts explicit rounding allowances as in the [earlier replay](../barrier0100/README.md#why-an-order-suffices). The [second verification](confirm.txt) uses exact prefix prices and checks the minimizing cap triple in each region again by signed rank events. Both give strictly positive margins in all $6\cdot919$ tests.

## A finite proof for the continuum

Fix a point in `real/` and a region. Subtract $10^{-10}$ from the surplus and multiply by the positive product $(1-\delta_5)(1-\delta_7)(1-\delta_{11})$. The code also clears fixed integer denominators. We show that this expression is positive everywhere.

### Sections in the first cap

In each activity set let $a$ be the sum of singleton lengths and $t$ the number of rank-one targets. With $\lambda=4/25$, the surviving target count for interpolation is

```math
\max(0,t-(\delta_5-a)_+/\lambda).
```

Use as section endpoints 0, $4/5$ and all $a+k\lambda$ in this range with $0\le k\le t$ integral, from all activity sets. For fixed caps at 7 and 11, between consecutive endpoints the rescaled singleton loss and the interpolated term are affine in $\delta_5$. All other ordinary rank widths after rescaling are affine or constant. The pure and unlisted costs and the high factors also have this property except for the discount.

Each discount after multiplication by $1-\delta_5$ is a nonnegative linear combination of convex functions $(\min(800,n)/1000-\delta_5)_+$. These functions enter with a **minus sign** times nonnegative costs. For high charges the two large regions use a nonnegative profile and the small regions have no discount. Hence the rescaled expression is concave on the interval. Its minimum is bounded below by the smaller endpoint value. The [alternative verification](audit.py) also inserts every discount breakpoint, leaving only affine pieces.

### Rectangles in the other two caps

At each endpoint in 5 the remaining terms, apart from the pair maxima, are bilinear in the two caps, allowing constant and linear terms. This follows by clearing each density factor with its own denominator. In the [pair formula](../rederive339/README.md#pair-loss), after rescaling, each breakpoint on the 7 axis is zero, a fixed cylinder length, or the moving endpoint $1-\delta_7$. The same holds for 11. The moving endpoint is always at least the largest positive-depth length. Thus for any fixed selection of breakpoints each mixed product of minima is constant, and the two linear terms of the objective become bilinear.

The coefficients of the pair maxima are nonnegative, including at rank zero after the discount. In each closed box choose one admissible pair of breakpoints per maximum by evaluating near the box centre. Use **the same choice throughout the box**. This gives a bilinear lower bound on the rescaled surplus. Its minimum on the box occurs at a corner. If the bound is insufficient, bisect the box and choose again on each part. This is a covering of the real parameter rectangle by closed boxes with exact rational endpoints. The centre evaluations only guide the choice of bounds.

The [first proof](real.txt) uses 529 sections and 1,953 terminal rectangles. The [second proof](audit.txt) reconstructs the ranks from the eligible labels, computes interpolation by triangular weights, uses breakpoints from the active pairs and evaluates their objectives directly at all four corners. It uses 551 sections and 2,199 rectangles. Both share the point validation, high inputs and regional profiles. All corner lower bounds are positive. Therefore the original surplus exceeds $10^{-10}$ for every cap triple on each of the five points.

## Reproduction

Use the [two external directories](../choice389/README.md#replay) and run here. The first command accepts `--fast` after the worker count. The other three checks use Python integers and fractions. The last two commands illustrate the optional [numerical search](../priorities/README.md#replay). It starts from the largest destination shares of the earlier points, makes the specified changes and reoptimizes the high variables.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 6
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu continuous.py "$NOTE25" "$UPDATE" 4
python3 -Bu audit.py "$NOTE25" "$UPDATE"
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-finite 0101103
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-real 0100100 --continuous
~~~
