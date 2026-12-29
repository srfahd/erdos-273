# Locating 810 when 540 lies in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6. Write $G$ for the common digit modulo 5 of 70 and 210. Assume [280 has the common digit](../child280T/README.md).

**If 540 lies in region 1, the progression of 42, then 540 is in the half opposite 28 and 810 has a private point in region 0.** The conclusion is conditional on the location of 540.

## Cases and physical addresses

Use the [positions of 240](../last240T/README.md), [420](../locate420T/README.md) and [280](../locate280T/README.md). In $x=2q$ take even $q$ at 28, octant zero at 112 and quarter 1 at 40. In region 0 take 240 at octant 3 and 750 throughout. Use the [same relabeling of octants 3 and 7](../locate420T/README.md#locations-and-lengths). Leave 400 unrestricted. Use the G comparison at 280, shortening 70 and 280 together over the ninth of 270 and, in tests contained in the odd half, over the third of 180. Here 280 has even $q$ and contributes no charge to the odd-half tests. The mixture weights at ternary depth two are $1/6$ and $4/6$ respectively. No overlap credit is taken.

The three cases below suffice. A half $h$ refers to $q\bmod2$ at 540. The summed charges are restricted at a single residue modulo $\gcd(540,24)=12$, namely $4+6h$, and at 810 modulo $\gcd(810,24)=6$.

| Case | $h$ | Placement of 810 | Residues allowed at 810 |
|---|---:|---|---|
| EX | 0 | All | All |
| OS | 1 | Small or absent | 3, 5 |
| O1 | 1 | Region 1 | 4 |

In OS the nominal choice also covers a class meeting no free points. Excluding these cases leaves only odd $q$ with 810 in region 0. If that class were redundant, removing it would preserve the hypotheses and give OS.

## Twenty-seven bands in region 1

The class of $540=4\cdot27\cdot5$ uses half $h$ and one ninth in this region. In O1 the class of $810=2\cdot81\cdot5$ uses one twenty-seventh. Number these twenty-sevenths by $j=0,\ldots,26$, with the third of 126 at $j=0\bmod3$. Write $y$ for the ninth of 540 and $r$ for the twenty-seventh of 810. The nominal sum at 5 in thousandths is

```math
 a=208+40[q\text{ odd}]+200[q=1\bmod4]
      +200[q=h\bmod2][j=y\bmod9]+200[j=r].
```

Omit the last term except in O1. Here $a\le848$. For the [mixed discount](../oct240/README.md#changes-to-the-comparison) use $(\min(a,800)-i)_+/(1000-i)$ at cap $i/1000$. No other ternary locations in this region enter this discount. Thus put $y=0$. In O1 take $r=0$ when the twenty-seventh is in that ninth, and $r=1$ otherwise. Both are evaluated separately.

In a test of binary depth $l$ and each band of depth $b\ge l$, sort the discounts in each row in increasing order and put $w=2^{4-b}$. Use the mean over indices $\lfloor w/2\rfloor,\ldots,w-1$ starting at zero. Each of the 27 means occurs on three of the 81 rows. The inner bound is the smallest mean. The outer 54 rows use the average of the 18 largest means.

For the high and pure bounds retain the physical sum $a$ and use the [two-layer estimate](../pure576/companions.md#the-second-comparison). With $v$ an even octant of 336 and $t$ a ninth of 378 the singleton sums at 7 and 11 are

```math
 \frac{1+[q\text{ even}]+[q=0]+[q=v]+[j=0\bmod3]+[j=t\bmod9]}7,
 \qquad \frac2{11}.
```

Here $q$ denotes an octant. Retain the bound on mass outside $G$ from 10, 40 and 100. Use all nine choices each of $t,y$ and, for O1, all nine possibilities for $r\bmod9$. The three lifts of each latter choice give identical sorted coefficients, since the other marks distinguish only ninths. This gives $4\cdot9^3$ possibilities in O1. Maximize each coefficient independently after sorting, including over the four even octants at 336. Use the maximum of the compatible low charges at 336.

The [verifier](verify.py) identifies equal rows up to a binary permutation and equal matrices up to a permutation of rows. For each coefficient use descending binary order. With $w=2^{4-\max(l,b)}$, use the first $w$ entries for pure terms and indices $\lfloor w/2\rfloor,\ldots,w-1$ for high terms. Use the maximum of the row means for nonaveraged bounds. The averaged bounds use all 27 means for pure terms and the 18 smallest for high terms.

## Exact verification

The [replay](replay.txt) lists each tuple, case, parity string at 112, 352 and 448, test count, double-event count and normalized margins multiplied by $10^{15}$ and rounded down. In O1 the two margins refer to $r=0,1$ for the mixed discount. Both use the full set of matrices for the high and pure bounds. The 24 vectors give **32 positive comparisons**, 2,621 tests and 1,003 double events. The minimum is **9,687,958,201**.

Run from this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check each virtual-price computation against the direct Python calculation.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
