# Four excluded geometries for F1

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Use the [transformed regions](../routes389/README.md#proof). The large regions 0 and 1 correspond to $R_0,R_1$, the progressions of 30 and 42 modulo 6 respectively. The two small regions are 3 and 5.

**The [geometries](../loss0100/README.md#geometry) `331B`, `335B`, `551B` and `553B` are impossible.** Equivalently, if 108 and 162 both lie in a small region $x$ and 486 lies either in region 1 or in the opposite small region $t=8-x$, then **96 must lie in $t$ and have a private point**. In the converse direction, if 108 and 162 both lie in $x$ and 96 is absent or lies outside $t$, then 486 must lie in region 0 or $x$ and have a private point.

An absent label may be assigned any nominal destination in this argument. For a row deletion one can always discard the prescribed rows even in the absence of the corresponding label. A label retained in a price sum can receive its full nonnegative charge. Consequently removing a redundant 96 or 486 gives the respective private-point assertions.

For example, **if both 108 and 162 are absent, 486 must have a private point and cannot be in region 1**. Otherwise assign the missing pair first to region 3 and then to region 5, using region 1 for 486 if absent. This forces 96 into both small regions. If 486 lies in a small region, assign the pair to the opposite one to force 96 into the region of 486.

## An additional discount off the common digit

The [word reduction](../quarters1103/README.md#conditional-theorem) and [location results](../close210/README.md#conditional-theorem) leave case `F1`. Use the [common digit](../more210/README.md) $G$ of 70 and 210 modulo 5. We need the following restrictions.

* The digits of 10 and 30 are distinct from each other and from $G$.
* The digit of 40 is distinct from $G$ and from the digits of 10 and 30. The [comparison at 40](../more40/README.md) excludes $G$ and gives a private point of 40 in region 0. Agreement with 10 or 30 would cover that point.
* If 60 is in the half of 28, the digit of 60 is distinct from $G$ by the [private point of 70 in this half](../more70/README.md). It differs from the digits of 10 and 30 since 60 has a [private point](../routes389/README.md).

Normalize the half of 28 to the even half of $q$, where the transformed integer on the large parity is $2q$. Write $s$ for the quarter of 40 and $h$ for the half of 60. Thus $s=0$ or 1 after normalization. In a physical cell in region $z=0,1$ use the [compulsory lengths](../digit210/README.md#the-physical-lengths) $a,b,c$ at 5, 7 and 11. Define

```math
d=\max\big(1,\ 2+z-[q\equiv s\pmod4]-[z=0,\ h=0,\ q\equiv0\pmod2]\big).
```

Outside $G$ the singleton measure at 5 has mass at most $d\gamma_5/5$. Indeed 10 excludes one of the four other digits, and 30 excludes another in region 0. In the indicated cells 40 or 60 excludes an additional digit. If both apply the maximum with 1 requires just one extra exclusion. Thus this argument makes no assumption on the digit of 60 when $h=1$.

At $G$ there is a compulsory individual length $(1+z)/7$ at 7 from 70 and, in region 1, 210. In the [split-measure comparison](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds) the extra discount for high and pure terms is therefore

```math
 B=\left(H_7\big(b+(1+z)/7\big)-H_7(b)\right)
      \left(1-H_5(a)-d\gamma_5/5\right)_+.
```

The off-digit width used here is $\min(1-H_5(a),d\gamma_5/5)\ge\gamma_5/5$, so the positive ranks of 5 keep their ordinary widths. Apply this correction **before** sorting the cells in each binary and ternary band. The [width audit](audit.py) computes the two layers separately and checks the result against the direct discount.

## Exhaustion and verification

Use the [14 cases](../more70/README.md#comparison) on each grid, with 180 and 240 unrestricted. In `331B` and `551B` region 1 retains 80 rows. All other large regions of these four grids retain 81. Use the same rule for deleted rows as in [the earlier comparison](../more70/README.md#comparison). Each grid accounts for 24 assignments of the six defining labels, since 96 has three allowed destinations, 192 has four and 256 has two parities. The four grids account for 96 of 2,048 tuples.

Use the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) in region 1 when the cap permits, with the old mixed discounts. Keep the **entire** price of 70 in region 0. This computation omits no part of a low label and places no restriction on the location of 420. The [verifier](check.py) calls the [weighted comparison](../join210/check.py) with `keep70=True` and `boost=True`. A cover requires a nonpositive normalized margin. All 56 margins are positive. Each minimum is in the case `1010Y`, in units of $10^{-15}$ rounded down.

| Geometry | Tests | Double-event tests | Sets of widths | Minimum |
|---|---:|---:|---:|---:|
| [331B](331B/replay.txt) | 1,401 | 486 | [728](331B/audit.txt) | 8,485,911,228 |
| [335B](335B/replay.txt) | 1,387 | 485 | [729](335B/audit.txt) | 210,201,750 |
| [551B](551B/replay.txt) | 1,095 | 421 | [636](551B/audit.txt) | 14,587,153,568 |
| [553B](553B/replay.txt) | 1,173 | 444 | [664](553B/audit.txt) | 2,581,759,909 |

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast --paired` after the grid for the [optional integer accelerators](../digit210/README.md#exact-checks).

~~~sh
for grid in 331B 335B 551B 553B
do
  python3 -Bu check.py "$NOTE25" "$UPDATE" "$grid"
  python3 -Bu audit.py "$grid"
done
~~~
