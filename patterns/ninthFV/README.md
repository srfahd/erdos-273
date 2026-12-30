# Removing a ninth from a common digit

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../finish1100/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../even210/README.md#physical-lengths). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$, 210 lies in $R_1$, and both 70 and 210 agree with 150 modulo 5. Call their common digit $F$.

**If 270 lies in $R_1$, its digit modulo 5 differs from $F$.** No condition on the witness sets or on the positions of 112, 198, 240, 250, 280, 330, 336, 352, 378, 396, 420, 462 or 600 is required.

## Cases and positions

Suppose 270 is in $R_1$ with digit $F$. By [the first witness in quarter 1](../locate270T/quarter.md), 100 and 150 occupy two distinct lifts of $F$ modulo 25. The [simultaneous private points](../liftR1/README.md#conditional-theorem) at 70 and 210 force distinct columns at 7.

Use the [positions of cases B and C](../grouped40V/README.md#cases) with [126 in region 1](../force126T/README.md#conditional-theorem), on third 0. Take the quarter of 88 to be 0, 1 or 3 by permuting the two even quarters together with all finer positions. This quarter is the initial character of each tag. The other character is B for 270 on ninth 0 in region 1 or C for 270 on ninth 1 in region 1. These cover coincidence or disagreement with the third of 126 after permuting thirds and ninths within each third. Forget those finer positions when maximizing mixed prices.

Start with [the same compulsory lengths](../grouped40V/README.md#physical-comparison) on the physical fibres. In region 1 on the prescribed ninth of 270, denoted by $Y$, two changes apply.

* Remove 70 and 210 there. The class of 270 covers their entire trace on $Y$. Both remain active throughout the other eight ninths of region 1, and 70 remains active throughout region 0.
* On the half of 100 delete its lift where 270 covers it. Let $s=40$ there in thousandths and $s=0$ elsewhere. Write $a$ for the remaining length at 5 in thousandths. At cap $d/1000$ take [the duplicate credit](../place240V/README.md#overlaps-on-the-ninth-of-270)

```math
\frac{(a+s-d)_+-(a-d)_+}{1000-d}
```

per cell of measure $1/864$. Retain the nominal position and length of 100 on mixed prefixes. No further credit is used.

On $Y$ the remaining length is 400 or 600. Use the ordinary separate factors with no mark at 7. Off $Y$ mark one condition at 7 in region 0 and the two conditions of the pair at 7 in region 1. All tests in region 1 satisfy $2\gamma_7/7\le1$ for $\gamma_p=1/(1-\delta_p)$ at caps $\delta_p$.

## Lift restrictions on a whole test

Every large-region test lies in one half. In the table choose $r$ as indicated if $d$ is at most the stated threshold, and take $r=0$ otherwise. Here H is the half of 28 and K that of 100.

| Region and half | Threshold | $r$ |
|---|---:|---:|
| 0, H | 440 | 1 |
| 0, K | 680 | 2 |
| 1, H | 200 | 0 |
| 1, K | 240 | 1 |

When $r>0$ the excluded lifts are those of 150 in region 0 and 100 on K. On every physical fibre of the test the compulsory length is at least the cap. Consequently no suppression is required on a complete physical list. In particular the pair of 70 and 210, wherever active, is carried on **one** event at 5 of width at most $w=(5-r)\gamma_5/25$. This follows by adding the individual upper masses of the remaining lifts. As in [the lift comparison for a single mark](../n5V/README.md#a-fractional-charge-at-5), enlarge that event to mass $\min(m,w)$ for selected mass $m$.

For the mixed comparison take the original cost with weight $1-r/4$ and a second cost with weight $r/4$. In the second cost change the exponent at 5 on 70 in region 0 or **both** 70 and 210 in region 1 from one to two. Their true admissible addresses are unchanged. To see the equality on complete lists, all other positive comparison lengths at 5 are $\gamma_5/5^k$ for integers $k\ge1$. On the interval from $\gamma_5/25$ to $\gamma_5/5$ those other inputs are constant. The extra event occurs on fraction $1-r/4$ of the interval. Below that interval all its targets are present together and above it all are absent.

In the second list both changed labels in region 1 have low type $25\cdot7$, with identical support. They have no rank-one target at 5, and contribute together on ranks at least two. The [ordinary cost](../rederive339/README.md#singleton-loss-and-spare-capacity) applied to these two inputs therefore gives exactly the second endpoint. It has increasing differences on every sublist, including prefixes where the cap may exceed the current singleton length. The first list uses [the grouped cost](../group420/README.md#grouping-the-targets) whenever the pair is active. The equality between integrals is only needed on complete physical lists. Compression and pricing can then be applied to each cost separately.

For high and pure terms off $Y$ use [the physical bounds for one group](../halves02/README.md#one-pair-and-additional-marks), with the ordinary width if $r=0$ and $w$ if $r>0$. The jump at 7 is $H_7(b+(1+z)/7)-H_7(b)$, where $b$ is the individual length at 7 and $z$ is the region. The ordinary upper mass $U=1-H_5(a/1000)$ suffices. At $a=880$ the [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) is at most $120\gamma_5/1000$, no larger than the width of the event. The enlarged event fills the selected measure. Use $U$ for the width in the joint subtraction and multiply the resulting pure coefficient by $120/200$.

## Increasing differences with the indicator of the pair

The original cost in region 1 must allow the pair to be absent on $Y$. Regard the two targets as one block. Let $C$ count other targets of type $5\cdot7$, $A$ be the sum of singleton lengths at 5 on the list under consideration, and $t=(\delta_5-A)_+/(4/25)$. Write $f$ for the increasing convex interpolation of the loss in the ordinary target count at rank one, with all other pair inputs fixed. Extend $f$ to negative arguments by $f(x)=f(0)$ there.

With the block absent, the rank-one integral divided by its width is $f(C-t)$. With the block present it is the grouped loss of [the two-target calculation](../group420/README.md#grouping-the-targets). Subtracting gives the increment

```math
\begin{cases}
 f(C+1-t)-f(C-t), & t\ge 1,\\[2pt]
 (1-t)\,[f(C+2)-f(C)]+t\,[f(C)-f(C-1)],&0\le t\le1 .
\end{cases}
```

The formulas agree at one. Both increase weakly with $C$ and with $A$ by convexity. For the other inputs on this rank use increasing differences with respect to the target count. The other ranks contribute either the ordinary simultaneous increment for two identical types, or zero. The charge at rank zero of 5 is unaffected by the pair. For a fixed value of the indicator, increasing differences in the optional labels follow from [the grouped proof](../group420/README.md#increasing-differences-in-the-optional-labels) and its ordinary counterpart. This proves monotonicity and supermodularity in the enlarged list including the block indicator.

## Ternary compression and prices

Apply [interval compression](../rederive339/README.md#compression-and-one-hand-calculation) to the block with its true support. In either list it is present on every binary position in eight of the nine ternary rows modulo 27 in region 1. Its compressed ternary interval thus has length $8/27$. It occupies all ranks at least two and fraction $5/6$ of the strip of exact ternary rank one, from $1/9$ to $1/3$. For fixed binary rank, every other label is constant on this strip.

Use ternary depth 1 with weight $5/6$ and depth 2 with weight $1/6$ on both labels. The varying discount at rank zero of 5 multiplies only costs on labels coprime to 5. They do not distinguish these two depths. Hence [sorting that discount](../loss0100/README.md#sorting-the-discount) commutes with the interpolation. Use identical orders for the two costs at 5 and the two depths at 3, with 70 and 210 first in region 1. Use the rounded upper prices for each choice, then take their weighted mean and round upwards again. For the grouped list, [the implementation](block.py) applies the grouped kernel only to ranks where the block is present, and the ordinary kernel with both targets absent on the remaining ranks. It combines unrounded numerators first. Keep [the weighted test in region 3](../fifth180V/weighted3.md).

## Verification

The [verifier](check.py) uses three integer lists for six comparisons, reusing the B lists with recomputed prices in C. There are 860 tests with multiplicity. On 214 tests of region 1 the block has shortened ternary support, and 92 of these also use the second cost at 5. The smallest normalized floors, in units of $10^{-15}$, both occur in `3B`. They are 9528176121 in [fast mode](fast.txt) and 9528176122 in [signed mode](signed.txt).

The [physical audit](audit.py) checks [188,832 projected residues](audit.txt) and 17,856 physical cells with multiplicity. The [independent calculation](review.py) integrates across both shortened intervals without intermediate rounding. Of [180,950 prices](review.txt), 179,044 agree exactly and 1,906 have one unit of excess in the safe direction.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
