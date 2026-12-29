# Excluding 1011 in all nine tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. If 40 and 100 differ from 28 modulo 4, then **60 also differs from 28 modulo 4**. Moreover [198 lies in the progression of 42 modulo 6 and has a private point](../zero1111/README.md).

In particular, if 60 agrees with 28 modulo 4, then 40 differs by [the orientation theorem](../allT/README.md#conditional-theorem), so **100 agrees with 28 modulo 4**.

## Reduction

Assume for contradiction that 60 agrees with 28 and both 40 and 100 differ. By [the exclusion of 1010Y](../common180T/conclusion.md), 270 lies in region 1, the progression of 42. The [other positions of 198](../zero1011/README.md) are excluded, placing 198 in region 1 as well. The [comparisons on seven tuples](../one1011/README.md) leave only `333T` and `555T`.

By [the comparison on the third of 180](../third1011/README.md), 330 is in region 1 and 180 is in region 0, the progression of 30, at odd $q$ in transformed coordinates $x=2q$. The common digit $G$ of 70 and 210 modulo 5 is also that of 180. The first digits of 10, 30, 40 and 70 are distinct and the remaining digit contains two disjoint children modulo 25 at 100 and 150. Use the same domains and price restrictions as in `010` of that comparison. In particular 198, 270 and 330 all use region 1, and 112 occupies octant zero. There is no restriction on the location of 240, 336 or 420.

## Keeping the third of 198

The [physical sums at 5](../third1011/README.md#the-physical-addresses) use 180 on the first third at odd $q$ in region 0. Take the third of 126 to be zero in region 1. In that region let $X$ be the ninth of 270 and $t$ the third of 198. Consider all 27 pairs. With $y$ indexing ninths, the high and pure bounds use the following compulsory lengths $b,c$ at 7 and 11.

```math
\begin{aligned}
7b&=[q\text{ even}]+[q=0]+z(1+[y\equiv0\pmod3]),\\
11c&=1+z+[z=1,\ y\equiv t\pmod3].
\end{aligned}
```

Here $q$ ranges from 0 to 7. The term from 198 is available because $198=2\cdot9\cdot11$ and the class is necessary in region 1. It is a single cylinder at 11 throughout one third of that region. In particular it differs from 22 and 66 modulo 11. The ordinary mixed charge of 198 is retained.

## Two children outside G

At least $k$ of the 20 residues modulo 25 outside $G$ are forbidden at the singleton stage, where

```math
k=5\big(2-z+[q\equiv1\pmod4]+[z=0,\ q\text{ even}]\big)+(2-z)[q\text{ odd}].
```

The first term counts the digits of 10, of 30 in region 0, of 40 on quarter 1 and of 60 in the even half of region 0. These contributions do not overlap in a cell. In particular 40 and 60 occur on opposite halves. For odd $q$, 100 forbids another child in both regions, and 150 forbids a second child in region 0. For even $q$ ignore 150 since it might lie inside 60. No constraint on 250 is needed for this count.

With $v=\gamma_5/5$, the mass outside $G$ is at most $(20-k)\gamma_5/25$. Use the [two-layer estimate](../case000/README.md#a-sharper-upper-bound-off-the-common-digit) with width

```math
\min\left(1-H_5(a),\ \max\left(v,\frac{(20-k)\gamma_5}{25}\right)\right)
```

outside $G$, where $a$ is the physical singleton sum at 5. On $G$ there is an additional compulsory individual length $(1+z)/7$ at 7. Apply the resulting bounds before sorting. On the third of 180 in region 0 at odd $q$, the measure of $G$ is zero, so the use of this conditional length requires no positive mass on $G$ there.

For each choice of physical marks take the [usual sorted bands](../double1111/README.md#widths-for-the-two-ternary-marks). In a test of binary depth $l$ and at binary rank $r$, sort each row in decreasing order, with $w=2^{4-\max(l,r)}$. For pure terms take the mean of the first $w$ entries. For high terms with $r\ge l$ take entries from index $\lfloor w/2\rfloor$ to $w-1$, starting at zero. Use the largest resulting row mean for the unaveraged coefficient. For the averaged coefficient use all nine row means for pure terms and the six smallest for high terms. Each ninth represents nine rows. Maximize each coefficient over the 27 pairs **after** sorting.

In region 0 tests contained in the odd half omit 70 on the third covered by 180. As in [the G180 calculation](../third1011/README.md#the-marked-third-in-region-0), mix equal parts of the ordinary kernel and the kernel with 70 at ternary depth two. The rank-zero correction involves only labels prime to 5. This omission changes only mixed prices. The count outside $G$ is used only for high and pure bounds. There is no overlap credit in this comparison.

## Verification

The [verifier](verify.py) checks all four parities at 352 and 448 on each tuple. The [eight comparisons](replay.txt) use 946 tests including 335 double events. The smallest normalized margin, multiplied by $10^{15}$ and rounded down, is **246,068,887** in `333T-ESS`. Every margin is positive, which contradicts the assumed cover.

An [independent calculation](audit.py) uses integer numerators for the two layers and expands all placements without grouping equal matrices. Its [252 checks](audit.txt) cover every distinct set of large-region widths used by the eight vectors.

Run from this directory with [the external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional accelerators. Use `--cross` with these flags to check each virtual price in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -B audit.py
~~~
