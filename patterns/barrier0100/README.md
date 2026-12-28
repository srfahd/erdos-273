# A finite obstruction on the 555T grid

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Claim and scope

Consider the [whole-region comparison with the loss at five](../loss0100/README.md) on the grid `555T`. Use the actual region of 60, singleton 5 and target 7. Charge every remaining pure label separately. Leave the destination of 150 unrestricted and take no extra discount from it. Impose the [combined high constraints](../high389/README.md) and their first and mixed shape inequalities. In each region take all triples from the [210-element Cartesian menu](../trim88/README.md#a-finite-limitation-of-the-whole-region-method) and the triples used there in the `555T` files of [even66](../even66/) and [even66b](../even66b/). The [menu generator](menu.py) gives 218, 224, 236 and 241 triples respectively in regions 0, 1, 3 and 5.

For each of the following eleven words, **no nonnegative combination of these 919 tests can prove a contradiction, even allowing every order of the 517 mixed labels**. The first two words are the agreement cases before separating 150. The other nine are the [remaining words](../agree/frontier.txt). Each point assigns a single destination to every remaining pure label and every tail group. Only mixed labels are split. These are rational points of a relaxation and give no covers.

| Word and point | Mixed labels split across destinations | Minimum surplus in units of $10^{-15}$, rounded down |
|---|---:|---:|
| [0000100](0000100.json) | 48 | 3265355008 |
| [0001100](0001100.json) | 44 | 1306355117 |
| [0100000](0100000.json) | 57 | 1232144694 |
| [0100003](0100003.json) | 406 | 1599757173 |
| [0100100](0100100.json) | 47 | 259453257726 |
| [0100103](0100103.json) | 41 | 18418668655 |
| [0100300](0100300.json) | 99 | 186877838 |
| [0100500](0100500.json) | 89 | 6049546546 |
| [0101000](0101000.json) | 59 | 10282139842 |
| [0101100](0101100.json) | 40 | 45552188033 |
| [0101103](0101103.json) | 51 | 12675656955 |

For instance the fractions of 150 assigned to region 0 in the first two files are $76697057905/10^{11}$ and $67550415376/10^{11}$. The rest goes to region 1. The [separate comparisons at 150](../agree/README.md) require a single destination for this mixed label, change the discount when it is in region 0 and allow new triples. This explains how the agreement cases can be excluded despite the obstruction.

## Why an order suffices

The three row deletions at 108, 162 and 486 are in region 5. The column deletions at 96 and 192 are in region 3 and 256 is removed on both small regions. There are 81 rows of 128 columns in each large region, 27 rows of 35 and 27 rows of 3 in region 3, and 41 rows of 47 in region 5. The resolution is 256 by 243. For each of the remaining 27 pure labels, 517 mixed labels and 16 tail groups the first part of the point gives integer masses with denominator $10^{11}$. Each distribution sums to one and has the prescribed support. For a label prime to 3 the same fraction pays throughout its parity. The second part gives high cell values at the same scale. The [high budget test](../trim88/README.md#a-finite-limitation-of-the-whole-region-method) holds with zero extra error. On empty regions use their parity baseline in every ternary rank.

Fix a point, region and triple. Let $G$ be the exact discounted mixed cost on sublists after compression. It is increasing and supermodular by the [constant term argument](../loss0100/README.md#constant-term-at-rank-zero). For adjacent labels with fractions $u<v$, putting the larger one first decreases the sum of fraction times marginal price by $(v-u)$ times the nonnegative mixed difference of $G$. Thus the minimum is attained in decreasing order of fractions, prior to any rounding. For this order the weighted total is the sum of each prefix cost times the difference between the last fraction in that prefix and the next fraction, using zero at the end.

The [independent computation](confirm.py) evaluates that sum with integer coefficients, grouping identical pair states. It uses exact fractions for the other prices, including the pure width bound before rounding. It checks the minimum in each of the 44 word and region pairs again with the signed events of [the independent kernel](../loss0100/occupancy.py), clearing the denominators before evaluating the marginal prices. The [independent margins](confirm.txt) are cost minus demand. Positivity is preserved by rounding the costs upwards. Every inequality thus holds simultaneously at the same point for its word. Linearity gives the claim.

The [second calculation](check.py) obtains lower bounds from the ordinary replay prices. At scale $10^{16}$ an ordinary mixed increment is rounded up by less than one unit. Each of the two strip deductions can lose less than two units in the saving. Subtract five units from each listed and tail coefficient, clipping at zero. Pure and tail coefficients alone need less than two. The high coefficients are rounded up twice at scale $10^{14}$ with an intervening factor in the unit interval, so subtract two units there without clipping. These more conservative [lower bounds](replay.txt) are again positive.

## Reproduction

Use the [two external directories](../choice389/README.md#replay) and run here. The first command accepts `--fast` after the worker count.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The [optional proposal run](propose.py) explores 13 words, reusing preceding cuts within each of the first two runs. Those runs use up to 42 solves. The last four commands allow up to 150 solves each from a fresh model. For `0100003` the search also imports orders from the indicated earlier families and takes a moving average, giving each new optimum weight $1/9$. The proposal code includes the final selections of integral pure and tail locations for `0101000` and `0100003`. Only the eleven independently checked points enter the claim. Use the [numerical dependencies](../priorities/README.md#replay).

~~~sh
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points --even66b
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points 0100300
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points 0100500
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points --even66b 0101000
python3 -Bu propose.py "$NOTE25" "$UPDATE" /tmp/new-points 0100003
~~~
