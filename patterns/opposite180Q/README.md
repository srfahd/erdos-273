# The half of 180 when it lies with 30 and 88 occupies quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 336 in quarter 3](../three336Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be 3 and the normalized eighth of 112 to be 0. Write $R_0$ for the progression of 30 modulo 6 and $H$ for the half of 28.

**If 180 lies in $R_0$, it must be on $H$.**

## Proof

By [the equality of thirds for 198 and 396](../meet30DV/README.md) use the 64 tags `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) with $y=e$. Allow every value of $u$ permitted by the normalization. Use [the placement of 280](../half280Q/README.md), [the placement of 336](../three336Q/README.md) and [the parity of 400](../parity400Q/README.md).

Suppose 180 lies in $R_0$ on the half opposite to $H$. In transformed coordinates use the following addresses for the price maxima.

| Label | Congruence |
|---|---|
| 180 | 6 modulo 12 |
| 280 | 0 modulo 4 |
| 336 | 4 modulo 12 |
| 400 | 0 modulo 2 |
| 462 | 4 modulo 6 |

Keep all other address restrictions of the triple comparison. As in [the parity calculation at 180](../active180Q/README.md), use the ordinary physical counts with 462 marked, the grouped pair 70 and 210, the mark of 330, the clipped prices, the separate credits and the [296 increments](../all296DV/README.md). Leave 180, 280, 336 and 400 individually unmarked. In particular no event at 180 is included in the clipped prefix. Only the union of 126 and 378 can apply, precisely when $3\nmid u$. Use the [ordinary assignment of the excess discount](../end0BCDV/README.md#where-the-excess-discount-goes) to the last strip.

All margins are positive. This excludes the assumed half without any restriction on the digit of 180 modulo 5.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) indexed by $h$ and the group B/C or D/F. It recomputes all prices and physical counts in each comparison. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. There are 8,948 regional tests per mode. The least resulting floor at `3CL01011` is 29140894625 in [fast mode](fast.txt) and 29140894625 in [signed mode](signed.txt).

The [audit](audit.py) checks the addresses, cells and increments. The [price review](review.py) checks the union and clipped prices by direct integration. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
