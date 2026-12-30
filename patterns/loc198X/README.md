# Locating 198 when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the support theorem for 270](../supportX60V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let 150 lie in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The class at 198 lies in $R_1$ and has a private point there.**

This also holds when 112 has even residue. The [lift argument](lifts.md) gives further restrictions on the private points in both cases.

## Proof

Use [the fourteen restrictions](../supportX60V/signed.txt), including the presence and privacy of 198, the [placement of 420](../quarter420DV/README.md) and the [placements of 280 and 462](../markX60V/README.md). In transformed coordinates 250 is even, 420 has address 0, 4 or 10 modulo 12, 280 is on the half $H$ of 28 and 462 is in $R_1$. Both 330 and 378 lie in $R_1$. Suppose 198 is outside $R_1$, leaving addresses 0, 3 or 5 modulo 6.

As in [the normalization at 280 and 462](../markX60V/README.md#proof), take the quarter and eighth of 88 and 112 respectively to be $(0,0),(1,0),(3,0)$ or $(0,2)$. The fourteen restrictions were derived in this normalization. Keep them there. Use one comparison for each of the first three pairs. For the last pair use six comparisons as follows.

| Tag | Quarter of 280 | Transformed address of 336 |
|---|---|---|
| `0XL298` | Either | Outside 4 modulo 12 |
| `0XL209` | 0 | All permitted |
| `0XL292` | Either | 4 modulo 12, eighth 2 |
| `0XL220` | 2 | 4 modulo 12, eighth 0 |
| `0XL224` | 2 | 4 modulo 12, eighth 4 |
| `0XL226` | 2 | 4 modulo 12, eighth 6 |

The alternatives overlap. Once the first two are excluded, 336 is on $H$ in $R_1$ and 280 is in quarter 2. Thus the remaining four choices cover every possibility.

Use the [large-250 lengths and clipping](../small280V/README.md#clipping-on-quarter-1-of-region-0), with 270 absent from the physical counts in the two large regions. Count 112 on its prescribed eighth. In $R_1$ use the grouped pair 70 and 210 with the digit of 60 and the mark of 330 at 11. Use [the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) for high and pure terms throughout $R_1$. Keep the price restriction of 378 without marking its ninth. No mixed intersection credit is taken.

When an eighth of 336 is specified, use its single additional length at 7 on this eighth of $R_1$, retaining at most four compulsory counts before the pair. In particular with eighth 2 for both 112 and 336 one may omit the extra count where 28, 42, 112 and 126 already give four. This weakens the compulsory information while keeping the full price of 336. When a quarter of 280 is specified, mark 280 there in both large regions as [an additional event at 7](../batchSmallDV/README.md#three-inequalities-on-the-same-twelve-moduli). Bind both prices to the prescribed positions. No physical mark for 420 is needed.

In these modified cells the individual length at 5 is at most 448 thousandths. In the [joint formulas](../markRightFV/README.md#additional-marks-at-7-and-11), use $T=W_1$ without any shortening and ordinary width $W_2$ for the additional mark. In $R_1$ the count $b$ at 7 satisfies $b+2\le6$. When $b=4$, the two grouped targets already reach the cap at 7 and any further increment vanishes. All cells on the half opposite to 28 in $R_0$ retain their original bounds.

The [seven integer lists](weights.gz) certify nine strictly positive margins. Their minimum is **53193754** in units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic, at `0XL224`. This contradicts the necessary nonpositive comparison for coverage and proves the assertion.

## Verification

The [verifier](check.py) uses 1,012 regional tests counting multiplicity. The [audit](audit.py) checks [283,248 address projections and 18,162 cells](audit.txt) and the [transport check](transport.py) enumerates [640 initial placements](transport.txt) before normalizing. It finds six physical cells where the count at 7 is reduced from five to four. The [price check](review.py) performs [40,326 direct integrations](review.txt) over 78 clipped tests.

Reproduce [the earlier table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B transport.py | diff -u transport.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
