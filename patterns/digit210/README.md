# A shared digit of 70 and 210 in 333T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. **In geometry `333T` the residues of 70 and 210 agree modulo 5 and differ modulo 7.** This only restricts this geometry. For additional constraints in the remaining case see [the exchanges](exchange.md).

By [the comparison at 210](../close210/README.md) both classes have private points in the progression of 42 modulo 6. Their residues differ modulo 70 and both differ from the residue of 10 modulo 10. Thus it suffices to rule out distinct residues modulo 5. Assume they are distinct throughout this calculation.

## Locations

Use [the transformed coordinates](../close210/README.md#exhaustion) with the progressions of 30 and 42 in regions 0 and 1. In [geometry `333T`](../loss0100/README.md#geometry) all 81 rows in each large region have their full binary width. The [placement of 150](../close150/README.md), [placement of 210](../close210/README.md) and [necessity of an odd 250](../strong250/README.md) leave case `F1`. The transformed large parity contains 10, 22, 28, 40, 70, 100 and 250. Region 0 contains 30, 60 and 150. Region 1 contains 42, 66, 126 and 210. Charge 88 on the small parity, even if absent.

Put $q=\lfloor x/2\rfloor\bmod4$ on the large parity. Normalize 28 to the even half of $q$ and 40 to quarter $s=0$ or $1$. Write $h,p$ for the halves of 60 and 100. In the filenames the first three digits are $s,h,p$. For `101` and `111` distinguish the two large placements of 270 by a fourth digit 0 or 1. Digit 3 allows either small region, including absence. In the other six orientations digit 2 allows every destination. Only `1010` splits by 198, with `Y` for region 1 and `N` for every other destination, including absence. The [manifest](manifest.py) assigns each of the 256 choices of the original quarter of 40 relative to 28, the two halves and the regions of 198 and 270 to one of 13 files.

## The physical lengths

A large-region test in region $z$ with binary depth $l$ and address $u$ uses the quarters $q\equiv u\bmod 2^{l-1}$. Write $y=0,\ldots,8$ for the ninths of the region in the ternary direction. Put the third of 126 at $y\equiv0\bmod3$. If the fourth digit $j$ specifies a large placement of 270, its ninth is $X$. Set $X=0$ in region 0. In region 1 maximize over $X=0,1$, representing membership in the third of 126 or either of the other thirds. Permuting these two thirds and permuting ninths within each third preserves the partitions. When $j=2,3$ use no compulsory length from 270.

The sums of compulsory singleton lengths at 5, 7 and 11 used in each cell are

```math
1000a=208+240[z=0]+200[q=s]+200[z=0,\ q\equiv h\bmod2]+40[q\equiv p\bmod2]+200[z=j,\ y=X],
```

```math
7b=[q\text{ even}]+z(1+[y\equiv0\bmod3]),\qquad 11c=1+z.
```

At 5 these count 10 and 250, then 30 and 150, 40, 60, 100 and possibly 270. At 7 they count 28, 42 and 126. At 11 they count 22 and 66. For caps $\delta_p$ put

```math
\gamma_p=(1-\delta_p)^{-1},\qquad \alpha_p=1-\gamma_p/p,\qquad
H_p(w)=\min(\alpha_p,\gamma_p(w-\delta_p)_+).
```

Abbreviate $H_5(a),H_7(b),H_{11}(c)$ to $H_5,H_7,H_{11}$. Use the [ordinary excess correction](../close210/README.md#prices-and-verification) of 88 thousandths in quarter 1 on the nine marked rows of region 0 in `1110`. There is no other excess.

## Using the digits in the high and pure bounds

Fix a physical cell in the two large regions. Let $G$ be the set of occupied digits modulo 5 of 70 in region 0, and of 70 and 210 in region 1. Thus $g=|G|=1+z$. At each digit in $G$ an additional individual requirement of length $1/7$ is active at 7. Both labels have binary valuation one, and their ternary conditions are automatic in the regions where we count them. Write

```math
\Delta=H_7(b+1/7)-H_7(b),\qquad
B=\Delta\left(1-H_5-(4-g)\gamma_5/5\right)_+ .
```

The [simultaneous pair bounds](../strong250/README.md#three-discounts-at-once) apply conditionally on the coordinate at 5. At rank zero of 7 the available width is at most $\alpha_7-H_7-\Delta$ on $G$ and $\alpha_7-H_7$ elsewhere. Split this upper bound into the first nonnegative width everywhere and an additional width $\Delta$ off $G$. On the whole axis of 5 the singleton measure has mass at most $1-H_5$. Off $G$ it has mass at most

```math
 M=\min(1-H_5,(4-g)\gamma_5/5).
```

Indeed 10 excludes one entire digit outside $G$ and the remaining $4-g$ digits each have mass at most $\gamma_5/5$. Both whole-axis bounds are at least $\gamma_5/5$. For the two parts apply the [initial interval bound](../rederive339/README.md#compression-and-one-hand-calculation) at 5 separately, with those whole-axis bounds and the same positive-depth bounds $\gamma_5/5^k$. Each part uses a nonnegative increasing supermodular functional at fixed other ranks. Only rank zero of 5 changes, by $1-H_5-M$ in the second part. Thus the product of the rank-zero widths at 5 and 7 decreases by $B$. The width at 11 is unaffected.

More explicitly, a positive indicator at prime $p$ has coefficient $\gamma_p$ and a zero indicator has coefficient $(\alpha_p-H_p)/(1-1/p)$. Multiply the factors at 5 and 7, subtract $B/((1-1/5)(1-1/7))$ if both indicators vanish, then multiply by the factor at 11. For pure labels the factor is

```math
 \big((1-H_5)(1-H_7)-B\big)(1-H_{11}).
```

All these coefficients are nonnegative by the splitting argument. Form each coefficient before sorting. Use the [same bands for high and pure prices](../strong250/README.md#sorting-on-retained-rows) with $n=81$. At eighth $r=0,\ldots,7$ use the physical quarter $q=r\bmod4$. Maximize the resulting bounds separately over $X$.

## The union event in mixed prices

Use the [ordinary mixed calculation](../rederive339/README.md#singleton-loss-and-spare-capacity) with singleton 5 and target 7. The discount on the mixed rank-zero term is $H_5$ in region 0 and $D=\gamma_5(\min(a,3/5)-\delta_5)_+$ in region 1. For unlisted groups prime to 5 use the least such discount in the test. For groups involving 5 keep the old price. Leave both small regions unchanged.

In region 1 use the following refinement only if

```math
1000\delta_5\le 208+200[l=3,\ u=s]+40[l\ge2,\ u\equiv p\bmod2].
```

This implies $\delta_5\le a$ on the entire test. Put $v=\gamma_5/5$. We have $0\le D\le1-2v$. At a fixed point of the 5-axis there is either one of the two requirements from 70 and 210 or neither. Both have the same pair price input, an individual length $1/7$. Its residue need not be the same on the two digits. The [pair loss](../rederive339/README.md#pair-loss) depends on individual lengths, so use one compulsory event on $G$, of upper mass $2v$. Keep both of these labels out of the remaining list.

Insert that event first in the interval comparison at 5. Every other positive-depth event has mass at most $v$. Write $C$ for the pair loss with just the labels prime to 5, and $C^+$ for the same loss with one extra target. The rank-zero term at 5 becomes

```math
 (1-D-2v)C+v C^+ .
```

Indeed the constant term integrates against mass at most $1-D$ and the increment $C^+-C$ against mass at most $2v$. All positive ranks, of total width $v$, include the extra target. The two coefficients above are nonnegative. At any prefix with spare capacity, suppress only the other targets. The construction spends no more than the available capacity and keeps the bound $2v$ on the compulsory event. At exact rank one the [usual interpolation](../rederive339/README.md#singleton-loss-and-spare-capacity) now uses $f(1+x)$ in place of $f(x)$ for the surviving count $x$ of other targets. The slope bound, convexity and increasing differences are unchanged. Thus for every constant discount between 0 and $1-2v$ we still have an increasing supermodular charge on arbitrary sublists of the remaining labels.

For a varying discount use the [sorting argument](../loss0100/README.md#sorting-the-discount) with maximum discount $1-2v$ on the refined tests. Elsewhere the usual maximum $\alpha_5$ suffices. Here the term multiplied by the variable discount is always $C$. Sort the discounts increasingly within each row and then on each ternary strip as in [the quarter calculation](../close150/README.md#prices). On each binary strip the inner 27 rows take the ordinary discount. The outer 54 rows contain nine marked rows if 270 contributes. Finally telescope the remaining labels in their stored relative order. Since $C(\varnothing)=0$, the constant contributed by the preinserted event is independent of the discount. Charge that constant to 70 and zero to 210 on these tests. Both are compulsory, so this allocation is valid independently of the order.

## Exact checks

The [replay](replay.txt) covers 1,372 tests, including 398 using the union event. Among the 595 distinct mixed price requests, 230 use the refinement. The minimum normalized margin is 1557233679 in units of $10^{-15}$ in `333T-1010Y`. The high increments, tail prices and maximization over a single physical residue per label are those of [the quarter comparison](../quarter66/README.md).

Set the [two external paths](../choice389/README.md#replay) and run in this directory with assertions enabled. The default [Python calculation](separate.py) uses unbounded integers and signed rank-zero events.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

An optional [second implementation](special.cpp) computes the same mixed price requests by updating 25 affine grid values per rank. It applies the extra target on positive ranks and evaluates rank zero twice with and without that target. The [integer size bounds](../loss0100/FAST.md#size-bounds) still apply since two labels have been removed before adding one target and the rank-zero term has nonnegative coefficients summing to its original width after discount. The command below uses the [ordinary accelerator](../loss0100/FAST.md) for all other requests. Both routes share the certificate summation.

~~~sh
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC ../loss0100/fast.cpp -o ../loss0100/prices5.so
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC special.cpp -o special.so
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
~~~

The [width audit](audit.txt) checks 621 sets of coefficients by splitting the measure at 5 directly. A further [cross-check](cross.py) recomputes these high and pure bounds using all nine possible positions of 270 when it is in region 1. It also compares all 118,910 refined prices against the unmodified rank kernel. For that comparison put a virtual target on every rank and remove 210. This gives $(1-v)C^+$ on rank zero. Add events supported on the labels prime to 5, with the virtual target at signed weight $-(1-2v)$ and without it at weight $1-D-2v$. Their values are constant across the ranks of 5. This recovers exactly the desired rank-zero formula.

~~~sh
python3 -Bu cross.py
~~~

Append `--fast` to compare the ordinary kernel with the compiled refinement.
