# Restricting 420 when 270 lies with 42 and 396 is on the half of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates after quarter 0 has been excluded](../end0CQ/README.md#quarter-0-is-impossible), with word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. Write $R_0,R_1$ for these progressions and $H$ for the half of 28. Suppose 396 is outside $H$ and 270 lies in $R_1$.

**The class at 420 lies on $H$. If it is in $R_1$, then 198 and 270 differ modulo 9.**

## The positions

In [the eight remaining tuples](../end0CQ/check.txt) the assumptions leave `3CL01011` and `3CL02021`. Write $y=1,2$ for the common third of 198 and 396. In transformed coordinates use $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ in $R_z$. The ninth of 270 in $R_1$ is 1.

By [the location of 420](../even420V/README.md) it is in $R_0$ or $R_1$. In $R_0$ it necessarily lies on $H$ by [the half theorem](../quarter420DV/README.md). Suppose 420 is in $R_1$. It remains to exclude its presence outside $H$ and its presence on $H$ when $y=1$.

As in [the other half of 396](../even396Q/README.md#proof) put 352 on sixteenth $t\equiv3\bmod16$. Append `hif` for the half $h$ of 420 and the eighths $i,f$ of 336 and 400. A 9 leaves that eighth free in its known domain.

| $h$ | $y$ | Codes `if` |
|---|---|---|
| 0 | 1 | `09`, `90`, `92`, `94`, `41`, `43`, `47`, `21`, `23`, `27` |
| 1 | 1, 2 | `09`, `90`, `92`, `94`, `41`, `43`, `47`, `29` |

After fixing 352 we can still exchange the sibling eighths 2 and 6, or 1 and 5, carrying all descendants along. If 400 has even eighth reduce it to 0, 2 or 4 and leave 336 free within $H$. Otherwise take $f=1,3,7$ and independently $i=0,2,4$. For $i=0$ and also when $i=2,h=1$ drop the restriction on 400. This gives $10+2\cdot8=26$ comparisons.

## Physical counts and prices

Apply [the preceding marks and prices for 180, 240, 352 and 420](../even396Q/README.md#proof). The only conditions on 240 and 180 are membership in $R_0$ and in $R_0\cap H$ respectively. Mark 180 on its three ninths, represented by $j=0,3,6$. This normalization in $R_0$ preserves every prescribed position in $R_1$. Mark 352 at 11 in both progressions on sixteenth 3. In $R_1$ the count at 11 is at most six. For 420 require $x\equiv4+6h\bmod12$ and [use its event in the high and pure terms](../half420Q/README.md#proof) on this half of $R_1$ after the pair 70 and 210. Keep its ordinary mixed price and increment, the mark at 330 and the rectangle of 462.

Use [the eighth marks](../third352DV/README.md#physical-counts-and-prices) in $R_1$. When $i\ne9$, require $x\equiv2i\bmod16$ at 336 and count it at 7 on this eighth, truncating to five. When $f\ne9$, require $x\equiv2f\bmod16$ at 400 and increase the individual length at 5 on this eighth by 40 thousandths wherever the result is at most 648 thousandths. Omit 352 and also 336 when marked from the [296 additional deductions](../all296DV/README.md), retaining their full mixed prices. No ternary union is used.

When $y=1$ take the [overlap of 198 and 396 with 270](../end0CQ/README.md) before compression. In the fixed count at 7 include 336 when marked and the test lies in its eighth. For the fixed count at 11 use 22, 66 and also 88 if the test lies in its quarter. For the increment use the block of both 198 and 396 when the entire test is on the half of 396, and 198 alone otherwise. The mark at 352 leaves all discounts at 5 unchanged and does not enter the fixed count. As before, even on an eighth where 400 is marked only on ordinary ninths, the exceptional ninth retains at least the ordinary discount.

Every comparison is positive. Thus in $R_1$ the only remaining possibility is $h=0,y=2$, as claimed.

## Verification

The [verifier](check.py) uses [18 integer lists](weights.gz), one per suffix `hif`. Recompute the prices and physical counts at each placement. Normalize the base, intersection saving, individual deductions and overlap separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 4,420 tests per mode. The least resulting floor at `3CL02021129` is 5868236983 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [1,152 placements, 818,272 projected addresses, 48,996 physical cells, the increments and the overlap](audit.txt). The [price review](review.py) checks [14,476 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
