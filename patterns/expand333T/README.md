# Enlarging the event at 5 in 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `333T`](../loss0100/README.md#geometry). Use [the binary orientations and the split of 111](../unionR1L/README.md#locations). The following restrictions hold.

1. **Orientation 110 is impossible.**
2. In `111`, if 250 is on the large parity and 126 in region 1, **198 must be in region 1 and 270 cannot be in region 1**.
3. Under the hypotheses of item 2, if 270 is in region 0 then **112 must be present on the large parity**.

These implications leave the geometry open.

## Comparison

By [agreement at 5](../unionPortfolio/README.md), 70 and 210 give two compulsory conditions at 7 on the same digit in region 1. In region 0 only 70 is used on that digit. Both large regions are full. Use the actual `333T` [row and column deletions](../columns1100/README.md#simultaneous-rows-and-columns) in the small regions. The labels 108, 162 and 486 together cost thirteen of the widest rows in region 3. The labels 96 and 192 remove twelve columns in region 5. The label 256 removes a further column in both small regions. The respective diagrams have 14 rows of width 47 and 27 of width 15 in region 3, and 54 of width 35 in region 5.

Use the [original joint bound](../common555D/README.md#joint-bound) for a first evaluation. For a second, apply the [enlargement lemma](../q0180/enlargement.md) throughout region 0 and in the grouped tests of region 1. The lemma uses the gap between the actual mass at the common digit and its upper bound in the mixed comparison. We impose additional conditions at 7 on an enlarged event of no more than this upper mass. The upper mixed cost is unchanged. The high and pure bounds improve because the complementary event now carries less mass.

With the notation of the lemma the correction in the eligible tests becomes

```math
J=\max\big(0,U-(2+z)v,\min(U-v,w(a))\big)(V-V').
```

Here $z$ is the large region and $g=1+z$. The first two arguments give the old correction. Use the same weights, address restrictions and mixed requests for both evaluations.

## Cases and exact signs

The prefix `a` denotes the [orientation and location comparisons](../common555D/README.md#proof). The prefix `b` denotes the [split at 112 and 88](../finish555D/README.md#the-last-seven-comparisons) with 270 in region 0. No geometrical conclusion proved for `555D` is assumed.

| Case | First fast floor | Enlarged fast floor |
|---|---:|---:|
| `a110` | −184427154367 | 5235248859 |
| `a111C` | −82846147325 | 2903167666 |
| `aL`, minimum over six positions | −14946963294 | 11393881750 |
| `bS` | −113757362707 | 36136596027 |
| `bQ0` | −143526860978 | −63107197151 |
| `bQ3` | −111838179620 | −52401756994 |

These are floors in units of $10^{-15}$. A cover requires a nonpositive comparison. The first row excludes `110`. The next row excludes 198 outside region 1, including absence, under the assumptions of item 2. Now `aL` covers both possible relative thirds for 198 and all three relative thirds of 270 in region 1. Thus 270 cannot be there. If 270 is in region 0, `bS` excludes the small parity and absence for 112. No statement about small or absent 270 follows from these calculations.

The [fast](fast.txt) and [signed](signed.txt) runs of the [verifier](check.py) agree on the signs of all eleven pairs of comparisons. The [audit](audit.txt) independently reconstructs the physical lengths, the two corrections and the sorted factors. It covers 43,128 physical entries here and 18,972 for the [split at 180](../q0180/README.md). Neither that split nor [the four tests using 198 and 352](../q0333T/README.md) eliminate Q0. A negative margin describes the weights tested and implies no existence result.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
