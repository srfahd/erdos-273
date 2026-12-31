# Locating 352 when 88 and 112 are in opposite quarters of the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 378](../meet378twoDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 equal to zero and the normalized eighth of 112 equal to two.

**The class at 352 lies in the quarter of 88 and has a private point.** Its digit modulo 11 therefore differs from that of 88.

## Proof

Use [the placement of 280](../half280Q/README.md), [the placement of 336](../all296DV/README.md) and [the parity of 400](../parity400Q/README.md). In the normalized positions `0dL2yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) we have [equality of the thirds of 198 and 396](../meet02DV/README.md), and [equality of the thirds of 126 and 378](../meet378twoDV/README.md). Thus $y=e$ and $3\mid u$. Take the [same eleven choices of group and pair $(y,u)$](../match352DV/README.md#proof) for each half $h$ of 396.

Write $R_1$ for the progression of 42 modulo 6 and $x=2t$ on the large parity in transformed coordinates. Suppose 352 is absent or outside the quarter of 88. Use [the same price domains and physical counts](../match352DV/README.md#proof) with the actual eighth 2 of 112. In particular allow $x\not\equiv0\bmod8$ at 352, which also accommodates absence by the zero option. Keep $x\equiv4\bmod12$ at 336 and $x\equiv0\bmod2$ at 400.

Append two characters $r,f$ specifying eighths $t\bmod8$ at 336 and 400 respectively. The digit 9 leaves that eighth free. The character N at 400 allows every quarter other than 3, equivalently $x\bmod8$ in $\lbrace 0,2,4\rbrace$.

| Half $h$ | Suffixes | Comparisons |
|---|---|---:|
| 0 | `09`, `29`, `6N`, `63` | 44 |
| 1 | `90`, `92`, `96`, `29`, `01`, `03`, `61`, `63` | 88 |

To see that these suffice, exchange sibling eighths as needed, preserving eighth 2 of 112. Carry all descendants along. The exchanges preserve every quarter and ternary digit.

* For $h=0$ take the even eighth of 336 to be 0, 2 or 6 by interchanging 4 with 0 if necessary. Only in case 6 distinguish the quarter of 400. If this quarter is 3 we may interchange 7 with 3, preserving the eighth 6 of 336.
* For $h=1$ first consider 400 in an even eighth. Reduce this eighth to 0, 2 or 6 and leave 336 free within the prescribed half. Otherwise reduce the eighth of 400 to 1 or 3 and independently the eighth of 336 to 0, 2 or 6. If the eighth of 336 is 2 we can drop the extra restriction on 400.

## Physical counts and prices

For $r\ne9$, require $x\equiv 2r\bmod16$ at 336, mark 336 at 7 in $R_1$ and truncate the count to five as in [the other quarter](../match352DV/README.md#proof). Omit the increment of 336 from the [296 deductions](../all296DV/README.md) exactly in these cases. There is no binary or ternary union.

For a prescribed eighth $f$ of 400, require $x\equiv 2f\bmod16$ there. In $R_1$ on that eighth add 40 thousandths to the individual length at 5 whenever the result is at most 648 thousandths. This marks the single condition of $400=16\cdot25$ on the chosen cells. As in [the quarter 3 calculation](../three336Q/README.md#physical-counts-and-prices), both ordinary mixed prices are retained in full. Keep the two grouped events in the mixed credit, the mark of 330, the rectangle of 462 and the original clipped comparisons. No location of 180 is used.

The positive margins contradict the assumed location or absence of 352. Removing a redundant class at 352 would preserve the hypotheses. This proves the private point assertion and the different digit modulo 11 since $88\mid352$.

## Verification

The [verifier](check.py) uses [24 integer lists](weights.gz). For each half and suffix use one list for B and C and one for D and F. Recompute every price at each placement. Normalize the base, intersection saving and individual deductions separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 20,836 tests per mode. The least resulting floor at `0DL210106N` is 2823904227 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [the 704 placements after ternary normalization, price domains, physical cells and deductions](audit.txt) independently. The [price review](review.py) checks [the clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
