# Comparing the thirds of 180 and 270 in orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [orientation codes](../extend355/README.md#proof-of-the-comparison). **In both `550T` and `551D` the cases `1111-ELL` and `1111-ESL` are impossible.** The conclusion allows all positions of 240 and 420 and all assignments of the digits modulo 5 consistent with the earlier results.

In both tuples 108 and 162 occupy region 5 and 96 and 192 occupy region 3. Use the [same row and column deletions](../extend355/README.md#proof-of-the-comparison), with [192 also in region 3](../extend355/pairs.md). In `550T` discard a row in region 0 for 486 and a column in each small region for 256. In `551D` discard a row in region 1 for 486 and charge 256 on the large parity. Thus the numbers of retained rows in regions 0 and 1 are 80 and 81 for `550T`, 81 and 80 for `551D`.

Write $x=2q$ on the large parity and normalize [112](../t355/aligned/README.md#address-of-112) at $q=0\bmod8$. Then 28 has even $q$, 40 has $q=1\bmod4$, and 60 and 100 have odd $q$. The class of 270 lies in region 1. The last letter `L` puts 448 on the large parity. Both parities are allowed separately for 352. We use [the private point at 180](../thirds0103/status.md#restrictions-throughout-f1).

## Partition

There are eight cases per tuple and choice of parities.

* `000` and `010` place 180 in region 0 in the indicated half of $q$ (middle bit). All three ternary thirds in this region give the same histograms since 270 is in region 1.
* `100`, `101`, `110` and `111` place 180 in region 1 in the indicated half. The last bit is zero when 180 and 270 occupy the same third and one when they differ.
* `SN` and `SY` place 180 in either small region. The class at 198 is in region 1 in `SY`, elsewhere or absent in `SN`. As in the [previous comparison](../join210/README.md#omission-in-one-region), restrict its low price to the indicated destinations. The other six cases do not restrict 198.

## Widths for the two ternary marks

Use the [physical lengths](../digit210/README.md#the-physical-lengths) of `1111` with the additional length of 112 at 7. Let $z$ denote a large region and $y$ one of its nine ternary ninths. Place 126 in the third $y=0\bmod3$ of region 1. Let $X$ be the ninth of 270 and $T$ the third of 180. If 180 occupies a large region $r$ in half $h$, the singleton sum at 5 in thousandths is

```math
 208+240[z=0]+200[q\equiv1\bmod4]+200[z=0,\ q\text{ odd}]+40[q\text{ odd}]
 +200[z=1,\ y=X]+200[z=r,\ q\equiv h\bmod2,\ y\equiv T\bmod3].
```

Omit the last term in the small cases. Only the first digit of the ternary coordinate matters for the region and the next two digits distinguish these nine rows. The terms in the formula are individual lengths, so no additional disjointness of digits is required.

For the mixed discount and excess use the [physical sorting rule](../oct240/README.md#changes-to-the-comparison) on this sum. The aggregate depends only on whether $T=X\bmod3$ when 180 is also in region 1. Set $X=0$ and use the last bit for $T$. When 180 is in region 0 simply take $T=0$. In each large region at least five of the nine ninths omit both marks. The inner 27 retained rows can use the minimum discount and the outer rows use the lower bound on their mean after the possible one-row deletion. The positive excess in `010` occurs in quarter 1 on the third of 180, where the sum is 1088. The verifier retains the smallest row excesses before adding their contribution to demand.

For the [high and pure prices](../full331/README.md#an-additional-discount-off-the-common-digit) the third of 126 matters too. In region 1 compute the full products before sorting, using every $X=0,1,2$ and $T=X+t\bmod3$, where $t$ is the last bit for 180 in this region. This includes all possible patterns of equality among three thirds. If the thirds of 180 and 270 differ, 126 can coincide with either of them or lie in the remaining third. Permuting unmarked digits within each third moves the single ninth of 270 as needed. Maximize the bounds after sorting separately in each of these configurations. The [independent expansion](form.py) also checks all nine possible ninths of 270 and each compatible choice out of all three thirds of 180.

Keep the [ordinary mixed bound with the double event](../join210/README.md#suppressing-two-targets-with-a-common-digit). The [low price](../join210/check.py) of 180 uses one address modulo 12, after summing all tests meeting that address. The tests distinguish its region and half at this step. Only the physical lengths above require its third.

## Verification

The [replay](replay.txt) verifies all 32 comparisons using 24 weight vectors. When 180 is in region 1, each tuple, choice of parity at 352 and half at 180 uses the same weights for both values of the last bit. Counting each use gives 3,475 regional tests, including 1,398 double events. The minimum normalized margin, multiplied by $10^{15}$ and rounded down, is **4,986,915,376** in `550T-1111-ELL-000`.

Run the [checker](verify.py) in this directory with the [two external inputs](../choice389/README.md#replay). Append `--fast --paired` for the [optional integer accelerators](../digit210/README.md#exact-checks).

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
