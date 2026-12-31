# Locating the third of 486 by two nested discounts

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the quarter theorem](../quarter352X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 and 210 in the progression of 42 modulo 6. Suppose 270 has even residue and 180 lies in transformed region 5.

**In region 5 the three pure labels at 108, 162 and 486 occupy the third opposite 180 and 270.** In particular

```math
a_{486}\equiv a_{108}\equiv a_{162}\not\equiv a_{180}\equiv a_{270}\pmod 9.
```

## The available rows

Use [the placement of 270](../outsideX/README.md), [the common third of 180 and 270](../meet5X/README.md) and [the disjoint row sets](../row486X/README.md). Select 47 free columns modulo 256 avoiding the class at 256. Initially each column has two thirds of 27 rows each modulo 243. All five labels in the statement have binary depth at most two and are active on all 47 columns on their indicated rows.

Suppose 486 lies in the third of 180. On removing the thirteen rows covered by 108, 162 and 486, the 41 surviving rows in each column have the following description.

| Rows | Marked labels at 5 |
|---:|---|
| 15 | Neither |
| 17 | 180 only |
| 9 | 180 and 270 |

Indeed 108 and 162 occupy nine and three rows in the other third, and 486 lies outside the ninth of 270. Thus the supports at 180 and 270 have exact heights 26 and nine. Each contributes one digit at 5. Their digits are distinct.

## The two discounts

For a cap $d/1000$ at 5 write

```math
v=\frac{200}{1000-d},\qquad \alpha=1-v,\qquad
h_1=\frac{(200-d)_+}{1000-d},\qquad
h_2=\frac{(400-d)_+}{1000-d}-h_1 .
```

We have $0\le h_1+h_2\le\alpha$. Use the [singleton loss at rank zero](../loss0100/README.md#constant-term-at-rank-zero). The discount can be taken as $h_1$ on the support of 180 plus $h_2$ on the support of 270.

For any mixed prefix let $G$ denote the ordinary upper loss functional, and $C$ its constant contribution at 5, evaluated on the sublist prime to 5. Use on the full domain the increasing supermodular functional

```math
G-(h_1+h_2)C.
```

This changes the coefficient of $C$ from $\alpha$ to $\alpha-h_1-h_2$. Add $h_1C$ on the 15 rows outside 180 and $h_2C$ on the 32 rows outside 270. This gives exactly the desired discount on the full physical list. The [compression argument](../loss0100/README.md#sorting-the-discount) applies separately to the three nonnegative terms, each with a rectangular domain. The full term uses the actual reduced height of 180. In each complementary term only labels prime to 5 enter and the usual height bound at ternary depth $b$ is truncated at the corresponding rectangle height. The three terms use a common price order restricted to the appropriate sublists.

### Mixed prices

Write $P_{27},P_9$ for the ordinary price lists at heights 27 and nine for 180, keeping 270 at nine throughout. The ordinary height-26 list is

```math
P_{26}=\frac{17P_{27}+P_9}{18}.
```

This holds on every prefix integral before differencing, because the other compressed supports at a fixed horizontal coordinate are constant on the eighteen rows beyond nine through 27. Use ternary exponents two and three for the two endpoint lists.

For $H=41,15,32$ let $C_H$ be the price list on the rectangle of width 47 and height $H$ using the suborder prime to 5. Extend it by zero on the remaining labels. The resulting prices are

```math
P_{26}-h_1(C_{41}-C_{15})-h_2(C_{41}-C_{32}).
```

For each label the two differences are nonnegative by restriction of the same compressed integrand to a shorter rectangle. Compute the $C_H$ by moving the labels prime to 5 first, preserving their relative order. In these increments all rank intervals at 5 give the same cost. For the first term round the endpoint prices and their weighted mean upwards. For a difference subtract one extra price unit from the difference of the two rounded ceilings, clipping the saving at zero. Keep the two multipliers rational.

### Pure and high charges

For a pure modulus $m$ let

```math
p_H(m)=\frac{\min(47,256/\gcd(256,m))\min(H,243/\gcd(243,m))}
{\operatorname{lcm}(256\cdot243,m)}.
```

The selected mass is at most one minus the discount. Splitting it over the three rectangles as above gives the upper price

```math
(1-h_1-h_2)p_{41}(m)+h_1p_{15}(m)+h_2p_{32}(m).
```

Use the three upward-rounded prices with nonnegative weights. Retain the previous unlisted upper bounds.

Apply the same decomposition to the [conditional high comparison](../loss0100/README.md#constant-term-at-rank-zero), with the same schedule and common reference law on all three rectangles. At positive ranks of 5 the original comparison on all 41 rows is unchanged. For rank zero at 5 write $F_H$ for the [refined high profile](../trim162/README.md#improving-the-high-cost-on-partial-rows) of the corresponding rectangle. When $d<400$ replace the original profile by

```math
\frac{(\alpha-h_1-h_2)F_{41}+h_1 F_{15}+h_2 F_{32}}{\alpha}.
```

This divides by the ordinary rank-zero width already included in the density factor. For $d\ge400$ use the original profile, also when $\alpha=0$. Each rectangle enters with a nonnegative multiplier. The signed coefficients within a refined profile must be carried through to the common elimination. In region 5 each test is a whole-region test, so the profile change is additive before this elimination.

## The six comparisons

Keep the [normalization of the two pairs in different thirds](../place180X/README.md#proof) with 180 in region 5. Use the three pairs $(q,i)=(0,0),(0,2),(3,0)$ for the quarter of 88 and eighth of 112 and both halves $h$ of 396. The tags are `qXLih`. In all six cases impose [the common quarter of 88 and 352](../quarter352X/README.md). Only for `3XL01` put 352 on sixteenth 3 and mark it on that sixteenth in both large regions as in [the earlier split](../outsideX/README.md#the-first-exclusion). Keep the prescribed support of 336 in the progression of 42 and the half of 28, without marking its eighth. No extra assumption is made on the locations of 240, 280 or 420.

All six comparisons give strictly positive margins. Thus 486 cannot be on the third of 180. Only the third of 108 and 162 remains.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) and 760 regional tests. The minimum normalized floors in units of $10^{-15}$ are 2617019036 in [fast mode](fast.txt) and 2617019037 in [signed mode](signed.txt), both at `3XL01`. The [audit](audit.py) checks [188,832 address projections, 15,246 physical cells, the pure prices and 6,192 high coefficients](audit.txt) with multiplicity. The [independent integration](price.py) checks [23,265 mixed prices using 45 orders and 90 explicit strip integrals](price.txt). The [clipping check](review.py) recomputes [9,823 prices](review.txt) on quarter 1 of region 0.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B price.py "$NOTE25" --signed | diff -u price.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
