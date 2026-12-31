# Distinct eighths for 112 and 336

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the support theorem](../supportDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue and 180 lies in $R_0$.

**The eighths of 112 and 336 are distinct.** In particular

```math
a_{112}\not\equiv a_{336}\pmod{16}.
```

## Proof

Use the [seven placements for the progression of 30](../supportDKX/README.md#normalization). Write $x=2t$ on the transformed large parity and suppose both classes have $t\equiv i\bmod 8$, where $i$ is the normalized eighth of 112. By [the location of 336](../half336X/README.md), 336 is in $R_1$ on the half of 28. Restrict its transformed address to 4 modulo 6 and $2i$ modulo 16. In $R_1$ on this eighth add one individual condition at 7 for 336, truncating to five before the grouped targets. The [five-condition calculation](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) permits ignoring the sixth individual condition in the marks while keeping its full mixed price.

Keep the seven original tags `qXLihs`, with $q$ the quarter of 88, $h$ the half of 396 and $s$ the original marker for 352. We make the following further choices.

* When $i=2$, both 88 and 352 are in quarter 0. Normalize 352 to sixteenth 0, restrict its projected address to 0 modulo 16 and add one individual condition at 11 in that sixteenth of each large region. The original tag retains $s=9$.
* For `0XL209` only, take all eight possibilities $e$ for the eighth of 400. Indeed the [support table](../supportDKX/signed.txt) puts this class on the large parity. Restrict its address to $2e$ modulo 16. Since $400=16\cdot25$, it contributes 40 thousandths of individual length at 5 on this eighth in either large region. Count this contribution only in $R_1$. Keep the full price of 400 in both regions.
* Append $e$ to the original tag, using 9 when no location of 400 is imposed.

To justify the extra normalization at $i=2$, exchange the two eighths inside quarter 0 if necessary, then exchange the two sixteenths inside the chosen eighth. Carry all descendants together. The common eighth 2 of 112 and 336, eighth 3 of 240 and quarter 1 of 40 stay fixed. All odd coordinates are preserved. In particular we use [the small parity of 576](../supportDKX/README.md#conditional-theorem) **before** the exchange. Its actual residue is unchanged and so still satisfies the [earlier support table](../supportX60V/signed.txt), even though this permutation need not preserve every nominal large address of 576 in that earlier table. We take all eight positions of 400 after the exchange. No other prescribed address distinguishes these descendants.

The length at 5 in $R_1$ is at most 488 thousandths after the new mark. Recompute the bands and [intersection saving](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) on these physical cells. The count at 11 remains at most six. Neither of the [two clipped prefixes](../supportDKX/README.md#a-second-clipped-prefix) in $R_0$ changes. All fourteen comparisons have strictly positive margins, excluding the common eighth.

## Verification

The [verifier](check.py) uses [fourteen integer lists](weights.gz) and 1,659 regional tests with multiplicity. Both [fast](fast.txt) and [signed](signed.txt) modes give a minimum normalized floor of 1971708546 in units of $10^{-15}$ at `3XL0179`. The [audit](audit.py) checks [384 raw placements, 440,608 address projections and 19,134 physical cells](audit.txt) together with the two clipped prefixes. The [price review](review.py) recomputes [8,272 prices](review.txt) by direct integration.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
