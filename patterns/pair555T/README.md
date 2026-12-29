# Removing the hypothesis on 112 in the second private point test

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), [geometry `555T`](../loss0100/README.md#geometry) and word `0101100`. Write $a_m$ for the original residue at modulus $m$ and $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume

* 150 and 270 lie in $R_0$, and 126, 198, 210 and 330 in $R_1$,
* 250 is odd, and 40, 60 and 100 agree modulo 4 and differ from 28 modulo 4.

Then **100 has a private point congruent to $a_{40}$ modulo 8, so $a_{100}\not\equiv a_{40}\pmod5$**. There is no assumption on 112. In this word [100 is necessarily odd](../odd100L/README.md).

## Cases

Suppose the specified private point is absent. Use the [thinning proof](../clip555T/README.md#thinning-a-class) for the second word, retaining the half at 200 on $q\equiv3\bmod4$. In particular 40 is on $q\equiv1\bmod4$ and 28 has even $q$. As before 126 is placed in third zero of region 1, and 270 in ninth zero of region 0. Number thirds by $j\bmod3$.

If 112 is odd with odd $q$, both quarters were [already excluded](../clip555T/README.md#comparison). If 112 is absent or even, put it on the small parity and use `s`. Otherwise it occupies a single eighth with even $q$. Permuting the two even quarters and their respective eighths puts it at $q=0$ without moving any required position. Split on the quarter of 88. In quarter 2 split further according as 198 is in third zero of region 1 or in a different third, which we can normalize to third one.

| File | 112 | Quarter of 88 | Third of 198 | Tests | Note 25 | Signed kernel |
|---|---|---|---|---:|---:|---:|
| `s` | Small parity | Any | Any | 21 | 209059468061 | 209059468062 |
| `0` | Eighth 0 | 0 | Any | 177 | 2720959214 | 2720959215 |
| `1` | Eighth 0 | 1 | Any | 112 | 62171337265 | 62171337265 |
| `20` | Eighth 0 | 2 | 0 | 155 | 10221880219 | 10221880220 |
| `21` | Eighth 0 | 2 | 1 | 165 | 226985844 | 226985845 |
| `3` | Eighth 0 | 3 | Any | 117 | 33983622692 | 33983622692 |

## Prices

Use the [previous widths](../clip555T/README.md#comparison) with $s=1$. At 11 add $1/11$ in the quarter of 88 when specified, and in the third of 198 in region 1 when specified. These are additions to the high and pure bounds only. In each large region all ninths have equal size. In computing the [high factors](../strong250/README.md#three-discounts-at-once) take the maximum of the nine binary band values for the inner ternary ranks, and the mean of the six smallest for ternary rank one. The three largest values coincide. In region 1 the values depend only on the third, and in region 0 only the ninth of 270 can change the values, by decreasing them. This needs no assumption that the largest physical lengths at 7 and 11 occur in the same third. Keep the two small regions unchanged.

For the mixed prices use the [intersection lemma](product.md) at every physical pair of coordinates in the two large regions. Take $L$ equal to the displayed length at 5 from the thinning proof. Take $b_0$ equal to its length at 7, augmented by $1/7$ on the eighth of 112 when specified. Take $c_0$ equal to the length at 11 from the preceding paragraph, **always including 198** in its third. With unspecified third use the minimum total saving over thirds zero and one for each test. Third two is equivalent to third one. Use $n=1+z$ targets from 70 and, in region 1, 210. Use $m=z$ restrictions from 330 on the 11 side. The ordinary saving in one test is the sum of the lemma's bounds on its eligible pairs $(q,j)$, each of mass $1/432$.

### A further term at 352

In `0` and `21` apply an additional correction. In a physical cell containing 352, increase $c_0$ by $1/11$. All lengths here remain below the truncation thresholds for $U,V$. Write $V'$ for the new value of $V$. The term $C$ in the lemma cannot decrease by convexity. Thus an additional saving of at least

```math
 ((1-H)U+A)(V'-V)
```

is available where 352 is active. The original prices count 352 on its actual support, so only this incremental saving is used. If 352 was absent, first insert it at any address, after thinning 100.

Since $352=32\cdot11$, its binary support intersects each large progression in mass $1/96$ when 352 lies on their parity. That support is either contained in or disjoint from each test in the progression. For an eligible test take the mean of the displayed saving over the nine rows, minimized over the two eighths of the relevant quarter and any unspecified third of 198. Multiply by $1/96$. This is a lower bound at either possible finer binary digit. At every common address modulo 16 subtract the weighted sum of these savings from the sum of the old prices of 352. Compare the maximum before adjustment with the maximum after, including the small parity at unchanged cost. This charges one address throughout.

## Verification

The [checker](check.py) uses the [same high elimination](../more198Z/check.py) and no overlap or extra rank-one credit. It rounds down separately the ordinary margin, the intersection term and the change in the maximum for 352, all in units of $10^{-15}$ after normalization by total test weight. The [first](fast.txt) and [second](signed.txt) calculations give strictly positive sums throughout. The two kernels calculate mixed prices separately and share the correction code and high comparison. The basic margin alone is negative in `0`, `20` and `21`. In `0` and `21` the first intersection term alone would still leave these particular weights short of a contradiction.

The [direct check](direct.py) integrates the two shortened intervals separately and enumerates all 32 addresses of 352. The [direct values](direct.txt) match all ordinary credits and both credits used at 352. For `s` an available improvement is discarded.

With the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), run here, in addition to the [two previous cases](../clip555T/README.md#reproduction).

~~~sh
python3 -B direct.py --signed | diff -u direct.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
