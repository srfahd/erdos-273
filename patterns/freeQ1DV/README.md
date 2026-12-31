# The quarters of 88 and 40 differ

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 280](../half280Q/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The residues of 88 and 40 differ modulo 8.** This does not require the location of 336 or the parity of 400.

## Proof

Suppose 88 shares the quarter of 40. In [the normalization at 88 and 112](../tripleDV/README.md#the-688-positions) this means $q=1$ and $i=0$. Consider all 172 such normalized positions `qdLiyueh`, with $y$ the third of 198, $u$ the ninth of 378 and $e,h$ the third and half of 396 in $R_1$. There are 40 cases B, 72 cases C, 30 cases D and 30 cases F.

Use [the comparison with 462 marked](../half280Q/README.md#proof) with 280 now on the half of 28. This requires transformed residue 0 modulo 4 at 280. Allow every projected residue at 336, 352 and 400. Retain the same prices, counts, marks, unions and credits. Apply [the 296 additional deductions](../all296DV/README.md#the-constant-part-of-an-intersection) before compression in $R_1$, using [the sum at each consistent address](../all296DV/README.md#summing-at-a-consistent-address). Keep the zero option at each corrected maximum. The proof of the deductions is independent of the quarter of 88. In particular 280 and 336 remain unmarked.

All margins are positive. Thus quarter 1 is impossible. The quarter exchanges used in the normalization fix the quarter of 40, so the two original residues must differ modulo 8.

## Verification

The [verifier](check.py) uses [seven lists](weights.gz). Use the four-character prefix with C replaced by B and F by D, followed by $h$. Replace that last index by H when $h=1$ and $y\ne e$. Use one separate list at `1CL01011`. Recalculate every term for each tag. Normalize the base, credit and each gain separately by total regional weight, round each down in units of $10^{-15}$ and sum.

There are 34,169 regional tests per mode. The least resulting floor at `1DL01011` is 84583590 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [648 raw positions, 5,413,184 projected addresses, 469,746 physical cells, 40,660 increments and 2,957,196 charges](audit.txt) with multiplicity. The [price review](review.py) checks [260,568 union prices and 27,401 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
