# Locating 336 when 112 is in eighth zero and 88 is in quarter zero or one

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198, 330, 378 and 396 lie in $R_1$.

Use [the normalized quarters and eighths](../fourOddDV/README.md#proof) with $q$ the quarter of 88 and $i$ the eighth of 112. Let $H$ be the half of 28.

**If $i=0$ and $q\in\lbrace0,1\rbrace$, the class at 336 lies in $R_1$ on $H$ and has a private point.**

## Proof

Use [the locations of 462](../tripleDV/README.md) and [280](../half280Q/README.md). Suppose 336 is absent or fails the required location. Apply [the comparison with 296 deductions](../all296DV/README.md) with its physical counts, clipping, unions and prices unchanged. In transformed coordinates use address 4 modulo 6 at 462 and address 0 modulo 4 at 280. Allow every address except 4 modulo 12 at 336, including the half $H$ in $R_0$. The maximum after the deduction includes zero to allow absence.

The [normalized positions](../tripleDV/README.md#the-688-positions) `qdLiyueh` use third $y$ for 198, ninth $u$ for 378, third $e$ and half $h$ for 396 in $R_1$. For each of the pairs $(q,i)=(0,0)$ and $(1,0)$, cases B, C, D and F contribute respectively 40, 72, 30 and 30 positions. There are 344 comparisons. For each pair and each half $h$ there is one list for B and C and one for D and F. Use a separate list when $h=1$ and $y\ne e$ in precisely these two groups.

* Cases D and F at $q=0$.
* Cases B and C at $q=1$.

Thus there are ten lists. All positions, prices and deductions are recalculated for each tag. The positive margins contradict the assumed absence or location of 336. Removing a redundant class at 336 would preserve all hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [ten integer lists](weights.gz) on 39,032 regional tests with multiplicity per mode. The smallest normalized floor is 3,828,164,787 in units of $10^{-15}$ at `0BL02011` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [the counts and deductions](audit.txt) independently. The [price review](review.py) checks [208,351 union prices and 7,755 clipped prices](review.txt) by direct integration. Use [the same external files and evaluators](../even420V/README.md#verification) from this directory, with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
