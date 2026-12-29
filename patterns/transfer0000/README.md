# Fixed whole-region weights in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope of the test

Under the [conditional hypotheses](../trim88/README.md#conditional-theorem), can we transfer existing comparisons to `0100000` simply by relocating 66 and 88? For the four collections below, **all 375 fixed vectors give negative margins**. This diagnoses the need to change the comparisons. It neither certifies feasibility of the underlying relaxation nor implies existence of a cover.

The [whole-region verifier](../joint0003/confirm.py) uses 66 and 88 only as mixed labels. Moving them preserves the geometry, all compulsory lengths, the test caps and orders, and the charges for every other label. In the new word, 66 pays in region 0, and 88 pays across regions 0 and 1. Keep all other restrictions of each old test, including any on 100, 126, 150, 198 and 250. Thus each result concerns the corresponding restricted comparison. There is no assumption of equality between the residues of 66 and 88 modulo 11.

| Old comparisons | Number | Old placement of 66 | Old placement of 88 |
|---|---:|---|---|
| [joint0003](../joint0003/README.md) | 56 | 0 | 3 and 5 |
| [force66](../force66/README.md) | 226 | 3 or 5 | 0 and 1 |
| [force126](../force126/README.md) | 58 | 1 | 3 and 5 |
| [force100](../force100/README.md) | 35 | 1 | 3 and 5 |

For the 105 one-letter branches of `force66`, the old charge for 66 takes the larger of the two totals in regions 3 and 5. The remaining 121 branches specify the region in the first character of the name.

## Integer comparison

Let $V$ be the sum of all regional test weights in one file and $S$ the integer price scale. For each of the two labels, accumulate the integer mixed prices times the test weights by region. Let $D$ be the sum of the two old charges minus the sum of the two new charges, in these integer units. Use the original floor $M$ of the margin normalized by $V$ and scaled by $10^{15}$ from the corresponding `confirm.txt`. The new floor belongs to the closed interval

```math
\left[M+\left\lfloor\frac{10^{15}D}{SV}\right\rfloor,\quad
      M+\left\lceil\frac{10^{15}D}{SV}\right\rceil\right].
```

This follows by bounding the fractional part discarded in the original floor between zero inclusive and one exclusive. The [transcript](replay.txt) lists both endpoints. The largest upper endpoint is $-505607728765$.

## Reproduction

The inputs are the archived vectors and `confirm.txt` files in the four linked folders. Their `confirm.py` commands can independently regenerate the old margins with the [external inputs](../choice389/README.md#replay). For the repricing alone, run the following command here. Append `--fast` to use the [optional accelerator](../loss0100/FAST.md).

~~~sh
python3 -Bu verify.py
~~~
