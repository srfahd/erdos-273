# The thirds of 198 and 396 when 88 lies in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. In [the normalization at 88 and 112](../fourOddDV/README.md#proof) let the quarter of 88 be 3 and the eighth of 112 be 0.

**The residues of 198 and 396 agree modulo 18 and differ modulo 11.**

## The 175 comparisons

Use the locations of [462](../tripleDV/README.md), [280](../half280Q/README.md) and [336](../three336Q/README.md), and [the parity of 400](../parity400Q/README.md). Leave 180 unrestricted. In transformed coordinates use $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$. With [the preceding notation](../tripleDV/README.md#the-688-positions), suppose the thirds $y,e$ of 198 and 396 differ. Take the 108 tags `3dL0yueh`, where $u$ is the ninth of 378 and $h$ the half of 396.

Append three digits $k,r,s$ to a tag. A digit 9 leaves that position free subject to the known locations.

* $k$ specifies the eighth of 336 in $R_1$ on the half of 28, so $x\equiv4\bmod6$ and $t\equiv k\bmod8$.
* $r$ specifies the eighth of 400 on the large parity, so $t\equiv r\bmod8$.
* For 352, digit 8 allows absence and all addresses outside the quarter of 88, i.e. $x\not\equiv6\bmod8$. Digit 3 puts 352 in sixteenth $t\equiv3\bmod16$ with the projected price address $x\equiv6\bmod16$.

| Condition | Tags | Suffixes | Comparisons |
|---|---:|---|---:|
| $h=0$ or $3\nmid u$ | 90 | `999` | 90 |
| $h=1$, $3\mid u$, $ye=0$ | 12 | `099`, `299`, `499` | 36 |
| $h=1$, $3\mid u$, $ye\ne0$ | 6 | `909`, `929`, `949`, `099`, `219`, `239`, `419`, `439` with one split | 49 |

Here $ye$ denotes the product. In `3DL01021` alone replace `419` by `413` and `418`.

In the second row, interchange eighths 6 and 2 as necessary. In the last row, if 400 lies on an even eighth, reduce it to 0, 2 or 4 and leave 336 free. Otherwise use eighths 1 or 3 for 400 and independently 0, 2 or 4 for 336. For 336 in eighth 0 we may drop the condition on 400. In the split case 336 and 400 have eighths 4 and 1. Thus eighths 3 and 7 may still be exchanged, and the two sibling sixteenths inside eighth 3 may be exchanged. This reduces 352 in quarter 3 to the sixteenth specified above. Each exchange carries all descendants, preserves the eighth of 112 and every prescribed quarter, and leaves the ternary digits unchanged.

## Physical counts and prices

Apply [the comparison with distinct thirds](../meet198DV/README.md#proof) with the actual quarter of 88 and eighth of 112 in this note. Make the following additions to its physical counts before compression.

* In $R_1$ add one individual condition at 7 on the prescribed eighth of 336, capping the resulting compulsory count at five. This is a lower bound for the individual length counted with multiplicity in the comparison. The discarded part of the mark retains its full mixed price.
* In $R_1$ add 40 thousandths at 5 on the prescribed eighth of 400 whenever the new length is at most 648 thousandths. This is [the same change](../three336Q/README.md#physical-counts-and-prices) as in the placement proof for 336.
* In the case `413` add one individual condition at 11 in the prescribed sixteenth of 352 in **both** progressions. This mark is outside the clipped quarter of 40.

All prescribed marks retain the full mixed prices. The [296 deductions](../all296DV/README.md) omit 336 whenever $k\ne9$, and also 352 when $s=3$. The count before the grouped marks is at most five at 7 and at most six at 11. Use the same [two ternary unions and variable discount](../end0BCDV/README.md#where-the-excess-discount-goes). No binary union is needed. A missing 352 is covered by the zero option in its corrected maximum.

All margins are positive. Hence the thirds coincide. As both classes lie in $R_1$ their residues agree modulo 18. Agreement also modulo 11 would put the entire class at 396 inside the class at 198, contradicting [the private point at 396](../place396DV/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [34 integer lists](weights.gz). Lists are shared by B and C, and by D and F, subject to the separate split at `3DL01021`. Recompute the prices and counts at each placement. Normalize the base, credit and gains separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 26,501 regional tests per mode. The least resulting floors at `3DL01021219` are 719724486 in [fast mode](fast.txt) and 719724487 in [signed mode](signed.txt).

The [audit](audit.py) checks [432 raw ternary positions, 114,048 binary placements on the normalized tags and 3,000,789 address corrections](audit.txt) with multiplicity. The [price review](review.py) checks [259,017 union prices and 13,442 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

Together with [the two cases](../meet198DV/README.md) for [quarter 0](../meet02DV/README.md) and [the exclusion of quarter 1](../freeQ1DV/README.md), this forces the stated congruences for the entire family under the common assumptions.
