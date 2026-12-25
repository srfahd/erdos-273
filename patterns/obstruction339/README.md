# A finite obstruction with adaptive caps and binary halves

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

We use the [mode 0 assignment](../priorities/README.md#a-finite-obstruction-at-339). It prescribes the residues 11 and 35 at 36 and 72. Its whole-region assignments are integral, with even 22. In particular 30, 42 and 66 use regions 0, 1 and 2. The high charges are those of the original mode 0 point. We retain all 96 cell inequalities, nonnegativity, the first and mixed shape inequalities, the common terms, the error budget and the 160 assignment masks with their permitted permutations. Both checkers use the exact rational point from [barrier.py](../priorities/barrier.py).

We add the [joint pure price](../adaptive339/README.md#joint-price-for-six-pure-moduli) and the [binary split](../binary339/README.md) with **fractional** choices of half. The check below finds a feasible point for this finite relaxation with 90,270 tests. No nonnegative combination of these tests and the indicated constraints can exclude this point. It gives no covering system. Integral choices of half, different tests or prescribing more actual residues may rule out this assignment. In particular the [exclusion with additional fixed residues](../binary339/README.md) does not follow from these tests on the larger domain.

## Multiple increments at a prime

In one fixed region the classes at 42, 66 and 22 have no variable binary or ternary requirement. Each such compatible class is active everywhere in the region. Varying caps with those three indicators alone would give constant caps. Instead we use the following markers.

| Prime | Marker | Compressed rank at which it becomes active | Regions used |
|---|---:|---|---|
| 7 | 28 | Binary at least 2 | 0, 1, 2 |
| 7 | 112 | Binary at least 4 | 0, 1, 2 |
| 7 | 126 | Ternary at least 2 | 1 |
| 11 | 88 | Binary at least 3 | 0, 1, 2 |
| 11 | 198 | Ternary at least 2 | 2 |

Choose an increment from $(0,71,142)/1000$ for each marker of 7 and from $(0,45,90)/1000$ for each marker of 11. From a terminal triple of caps subtract each increment whose marker is inactive, omitting schedules that permit a negative cap. For nonconstant schedules use singleton 5 and either target. Its own cap is constant.

Here is why simultaneous increments at the same prime preserve the argument in the [adaptive proof](../adaptive339/README.md). In the notation there the input $r$ gains $1/7-h$ for activation of a marker with increment $h$. The gain in $g=1/(1-\delta_7)$ is nonnegative and increases with the already active markers by convexity. The corresponding statements hold for $s,k$ at 11. In the separated representation the pair charge is affine in $g$ with $r,s,k,N$ fixed and likewise in $k$. It has increasing differences between distinct inputs and is separately convex in each input. A nonnegative increment of its input vector therefore has nondecreasing benefit as the starting vector increases. This proves the needed property for the low charge even when two indicators affect the same multiplier.

For a high stage first condition on whether each of ranks 7 and 11 is positive. Its conditional distribution given positivity is independent of the cap. The respective probabilities of positivity are $g/7$ and $k/11$. The averaged high charge is affine and increasing in each such probability. It has increasing differences in the probabilities and the remaining activity indicators by coupling each positive rank against zero and using the increasing convex charge of Note 7. The same increment argument applies. This averaging step avoids assuming that an indicator of a threshold on the sum of several cap increments is itself supermodular.

## Whole-region tests

The terminal triples are the 324 grid entries of the [priorities check](../priorities/README.md), the entries in the mode 0 file, and $(456,310,364)$, $(248,310,364)$ and $(248,309,291)$ in thousandths, removing repetitions. For zero increments allow every singleton and target. The odd region 5 uses only zero increments. Each test includes the loss from the four binary and two ternary pure labels of the adaptive proof on the even regions. As in that proof, in each rank the active prefix of the low order telescopes to the joint cost of the assigned labels.

[whole.py](whole.py) checks 86,376 tests using all 346 terminal triples. The [whole-region output](whole.txt) lists the region, number of tests, lower bound on the least slack at scale $10^{16}$ and the minimizing parameters in order of terminal caps, singleton, target and increments of 28, 112, 126, 88, 198. The minimum exceeds 0.0013207514656.

## Additional half tests

The [point](halfdata.json) contains the weights of half 0 at scale $10^{10}$ for labels divisible by 4, with complementary weights for half 1. Parity and region assignments are unchanged. Compatible labels of binary valuation one have weight one in both halves. The file also has the 72 entries of $D_0$ at positive binary ranks above 1 in each even region, at the same scale $10^{14}$ as the whole conditional charges. At binary rank 1 take $D_0=0$. The checker recovers $D_1$ by subtraction and verifies both sets of monotonicity inequalities, their nonnegativity and the common terms at ternary rank zero.

The constant menus in the file give 19, 17 and 15 tests in regions 0, 1 and 2, respectively, in each half. For each of these terminal triples also test the schedules above with singleton 5, both targets and zero increment for 28. In a half test the marker 28 has no variable binary or ternary condition. For the high price of a half, use the cap computed as if both 112 and 88 were assigned to it, retaining their rank thresholds. This is an upper estimate by monotonicity of the half charges and avoids conditioning the common high constraints on a half assignment.

For the low terms, sort the relevant weights $w_m$ in decreasing order. Equivalently, integrate the cost of the active set $`\{m:w_m>t\}`$ over $0\le t\le1$. This gives the smallest possible sum of ordered marginal prices times the weights. Indeed every order dominates the charge of every subset by supermodularity. For the sorted order all the indicated subsets are prefixes and give equality by telescoping. In this calculation each marker of 88 or 112 must itself belong to the subset to increase its cap. Thus we split the integral at their two weights. In each piece the caps are known and the usual constant-cap marginal vectors evaluate the integral. The six pure labels use the same product deduction as before within each half. The two ternary labels have binary valuation one, so the resulting deduction is linear in the half weights of the binary labels.

[half.py](half.py) checks 102 constant and 3,792 additional comparisons. Some schedules coincide with constant tests. The [half output](half.txt) gives lower bounds at scale $10^{15}$. The final tuple in each additional row gives the terminal triple, the increments of 112 and 88, the applicable ternary increment and the target. The least slack exceeds 0.000001552307062.

In both programs subtract one unit from each rounded-up low price at scale $10^{16}$ before using it as a lower bound. Omit the unlisted low remainder entirely, strengthening the tests. The outputs certify feasibility only for the specified menus and the stated treatment of the high price.

## Replay

Set NOTE25 and prepare the integer accelerator as in the [375 calculation](../case375/README.md#replay). From this directory use Python 3.10 or later.

~~~sh
python3 -Bu whole.py "$NOTE25" --fast
python3 -Bu half.py "$NOTE25" --fast
~~~

Omitting the flag uses the slower pure Python low prices. No optimizer is required.

## The half at 28 must be fractional at this point

Keep the mode 0 high vector and its region assignments. If the class at 28 must choose a single half, **neither choice is feasible**. This already follows from the constant menus. We may include the unlisted low remainder of Note 8 and use the individual pure prices without the product deduction. The conclusion concerns this fixed vector of high charges. It leaves open a change in those charges.

The [certificate](branch.json.gz) has one list for each forced choice at 28, first half 1 then half 0. Each record specifies a region, a half, a menu entry, an order and a positive integer multiplier. Sum the weighted marginal prices for each label in each half, counting only compatible regions. For binary valuation one use both totals. For every other label except 28 use the larger total, which also dominates any fractional choice. For 28 take the prescribed total. Use the [binary split](../binary339/README.md) for the unlisted remainder and for the high charges. In particular collect the coefficients of $D_0$ across the even regions at ternary rank zero. For each resulting term maximize over the interval from zero to $X_{z,i}-X_{z,i_*}$, taking the upper endpoint for positive coefficients and zero otherwise.

Run `python3 -Bu branch.py "$NOTE25" --fast` and compare the [output](branch.txt). The normalized margins with the remainder included exceed $0.000024918389055$ from 7 tests for half 1 and $0.000143874919643$ from 15 tests for half 0.
