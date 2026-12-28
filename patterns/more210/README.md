# Extending the common digit and private point comparisons

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. In all 35 geometries, **70 and 210 agree modulo 5 and differ modulo 7, and 70 has a private point in each large region.** The common digit differs from those of 10 and 30.

For `333T` use the [first](../digit210/README.md) and [second](../join210/README.md) comparisons, and for `555T` use their [two](../digit210/555T/README.md) [extensions](../join210/555T/README.md). The calculations below cover the other 33 geometries. Seventeen retain all rows of both large regions and sixteen remove some such rows.

## Domain and partition

By the [preceding placements](../digit210/README.md#locations) we are in `F1`. In transformed coordinates use the large parity for 10, 22, 28, 40, 70, 100 and 250. Region 0 contains 30, 60 and 150. Region 1 contains 42, 66, 126 and 210. Charge 88 on the small parity even if absent. Use the [35 geometries](../loss0100/README.md#geometry) given by the destinations of 108, 162, 486, 96, 192 and 256. The [enumeration](../locate210/audit.py) covers all 2,048 tuples. Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) and [partial row refinement](../trim162/README.md#improving-the-high-cost-on-partial-rows) for each geometry. Charge no deleted label a second time.

Respect the destinations of all remaining labels. In `LSX` constrain 108 to a large region and 162 to a small one. In `0S` and `1S` constrain 486 to a small region. For suffix `B` or `O` exclude the small region opposite the first digit for 96 or 192 respectively. For suffix `D` keep 256 on the large parity. Use a single compatible residue modulo $\gcd(24,m)$ for each label $m$ after combining the tests.

Use the same [binary normalization](../quarter66/README.md) and write $s,h,p$ for the quarter of 40 and the halves of 60 and 100. In the first seven orientations the fourth digit 2 allows 270 anywhere. For `111` distinguish region 0, region 1 and either small region by a final 0, 1 or 3. Assign a missing 270 to a small region. Thus whenever a digit requires a large placement of 270 it is present there. For the second comparison only, split `1110` into `Y` when 198 is in region 1 and `N` otherwise, including absence. Leave 180 and 240 unrestricted. The [verifier](check.py) checks unique coverage of all 256 pre-normalization assignments of the quarter, two halves and destinations of 270 and 198 on each grid.

## Two comparisons

Both 70 and 210 already have [private points in region 1](../close210/README.md), so they differ modulo 70 and both differ from 10 modulo 10. First suppose that their digits modulo 5 differ. Apply the [union event](../digit210/README.md#the-union-event-in-mixed-prices) and [corresponding high and pure bounds](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds). The positive margins contradict this assumption. Hence 70 and 210 agree modulo 5 and differ modulo 7.

Next suppose 70 has no private point in region 0. [Omit its final charge there](../join210/README.md#omission-in-one-region), using the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) and [corresponding high and pure bounds](../join210/README.md#high-and-pure-bounds) in region 1. Again all margins are positive. Since 70 has a private point in region 0, the class of 30 cannot have its digit modulo 5. The [gap conclusions](../join210/README.md#consequences-for-the-gaps) and [two consequences of the half argument](../join210/README.md#two-consequences-of-the-half-argument) apply as well. The insertions and exchanges there concern only 210, 420 and 630 and preserve every destination used to define the geometry.

## Changes when a large region loses rows

The geometries `00`, `01`, `0S`, `10`, `11`, `1S`, `330`, `550` and those beginning with `331` or `551` remove some complete rows from at least one large region. Each large region originally has 81 rows modulo 243 of binary width 128. Only the labels 162 and 486 can remove rows from these regions in the domain construction. They cost at most three rows and one row respectively. After any overlaps or nominal deletions we may trim further and retain $77\le n\le81$ rows of full width.

Use the [same physical lengths](../digit210/README.md#the-physical-lengths) before deletion. In region 1 the [actual class at 126](../force126/README.md) occupies one third in the ternary direction, normalized to $y\equiv0\bmod3$ among the nine indices $y=0,\ldots,8$. If 270 is required in that region, consider its ninth $X$ both inside and outside this third. These two alternatives exhaust all multisets of pre-deletion coefficients. In region 0 all choices of $X$ are equivalent. This symmetry is used **before** allowing the arbitrary row deletions, so no independence of either placement from those deletions is needed.

For the mixed discounts use the [ordinary sorting rule](../close150/README.md#prices) with the appropriate cap in each comparison. When 270 is required, at least $n-72$ of its nine rows survive. Count the extra length of $1/5$ on exactly this many rows. On each binary strip write $a,b$ for the discounts on ordinary and marked rows. Then $a\le b$. Assign $a$ on the inner 27 rows and use the following average on the outer strip at ternary rank one, with 45 ordinary and $n-72$ marked rows.

```math
 \frac{45a+(n-72)b}{n-27}.
```

When there is no such mark put $b=a$. In `1110`, quarter 1 of region 0 has compulsory sum $1088/1000$ in the marked rows. Thus the [excess correction](../close210/README.md#prices-and-verification) with cap $d/1000$ in a test containing that quarter is

```math
 \frac{88(n-72)}{24\cdot81(1000-d)} .
```

All other excesses vanish. In particular neither an absent 270 nor a free destination of 270 produces any compulsory length or excess from it.

For the high and pure bounds first form the products in each physical cell, including the digit correction, then use the [sorting rule for retained rows](../strong250/README.md#sorting-on-retained-rows). For each binary band let $v_1\le\cdots\le v_9$ be the sorted values. Each occurs with multiplicity nine before deletion. Removing $81-n$ copies of the smallest value maximizes every remaining order statistic. Thus for the high bounds use $v_9$ on the inner 27 rows and the following upper bound on the outer mean.

```math
 \frac{9\sum_{i=1}^{6}v_i-(81-n)v_1}{n-27}.
```

For the pure bound use the largest value when $9\mid m$, and otherwise the mean over the largest $n$ entries with repetition. Maximize the bounds separately over the two positions of $X$ in region 1.

## Results

The margins below are lower bounds after normalization by total test weight, multiplication by $10^{15}$ and rounding down. The [width audit](widths.py) recomputes the mixed discounts and the high and pure coefficients directly from the individual labels, enumerating all nine positions of 270 in the specified region.

| Comparison | Certificates | Tests | Sets of widths | Minimum | Case |
|---|---:|---:|---:|---:|---|
| [Distinct digits](distinct/replay.txt) | 170 | 14,265 | [720](distinct/audit.txt) | 20042157651 | `333D-1012` |
| [Shared digit](shared/replay.txt) | 187 | 13,648 | [683](shared/audit.txt) | 5493188315 | `555D-1012` |
| [Distinct digits after deletions](trimdistinct/replay.txt) | 160 | 11,944 | [1,954](trimdistinct/audit.txt) | 617037196 | `550-1012` |
| [Shared digit after deletions](trimshared/replay.txt) | 176 | 11,924 | [2,064](trimshared/audit.txt) | 6297875623 | `1S-1012` |

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run from this directory. With the [optional accelerators](../digit210/README.md#exact-checks), append `--fast` for the two distinct-digit modes and `--fast --paired` for the two shared-digit modes.

~~~sh
for mode in distinct shared trimdistinct trimshared; do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "$mode" 2
    python3 -Bu widths.py "$mode"
done
~~~
