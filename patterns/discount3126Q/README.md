# Keeping the overlap of 126 and 270 when 88 lies in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to separate the two pairs in the progression of 42](../common0Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 equal to 3 and the normalized eighth of 112 equal to 0. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively, and $H$ for the half of 28. Thus 180 lies in $R_0$ on $H$.

**If 270 lies in $R_1$ on the third of 126, then 270 and 378 agree modulo 54.**

## The eleven comparisons

The argument for [quarter 0](../discount126Q/README.md#the-four-positions) reduces a violation of the conclusion to `3BL01310` and `3BL01311`. Here 270 lies on ninth 0, 378 on ninth 3, 198 and 396 on third 1 in $R_1$. For the last digit $h=0$ append `999`. For $h=1$ append one of

~~~text
909 929 949 099 239 439 213 218 413 418
~~~

Use the [suffix digits](../meet378threeDV/README.md#the-157-comparisons) $k,r,s$ at 336, 400, 352 respectively. A 9 permits every position in the known domain. In transformed coordinates put $x=2t$. If 400 lies on $H$, its eighth $t\bmod8$ can be taken as 0, 2 or 4. In the other half it can be taken as 1 or 3, independently of taking the eighth of 336 to be 0, 2 or 4. When $k=0$ drop the condition on 400. When $k=2,4$ and $r=1$, split at 352. In case $s=8$ allow absence or any position outside the quarter of 88. Otherwise $s=3$ specifies sixteenth $t\equiv3\bmod16$. Indeed the sibling eighths 3 and 7 remain interchangeable, as do the two sixteenths of eighth 3. All these exchanges preserve the quarter of 88 and the eighth of 112.

Apply [the counts and domains of the other quarter](../discount126Q/README.md#the-four-positions) at the actual quarter and eighth, with these changes.

* For prescribed $k$ increase the count at 7 on eighth $k$ of $R_1$ by one. [Cap this count at five](../meet30DV/README.md#physical-counts-and-prices) for the physical upper bounds and intersection deductions, keeping the full mixed price.
* For prescribed $r$ increase the individual length at 5 on eighth $r$ of $R_1$ by 40 thousandths wherever this leaves at most 648 thousandths.
* For $s=3$ increase the count at 11 in both progressions on the specified sixteenth and use $x\equiv6\bmod16$ in the price. For $s=8$ take $x\not\equiv6\bmod8$.
* In the [296 additional deductions](../all296DV/README.md) omit 336 when $k\ne9$ and omit 352 when $s=3$.

Use [the overlap deduction](../discount126Q/README.md#an-increment-before-sorting) with 336 included in the fixed count $b$ exactly when the test lies in its prescribed eighth. The class at 352 covers at most a sixteenth, so is never needed in the fixed count $c$. Here $b\le4$ and $b+1\le5$. The argument uses the full pair loss before any truncation. For each fixed $t$, the eight ordinary ninths have equal individual lengths at 5. Ninth 0 has 200 thousandths more, except on the prescribed eighth 1 of 400, where the increase is 160 thousandths because the mark at 400 is omitted on ninth 0. Hence $D(t,0)\ge D(t,1)$ as required. The deduction uses the actual discounts in every test.

All eleven margins are positive. As in quarter 0, equality of ninths gives equality modulo 54.

## Verification

The [verifier](check.py) uses [eleven integer lists](weights.gz) and 1,517 regional tests in each mode. Normalize the base, intersection saving, additional deductions and overlap as in [quarter 0](../discount126Q/README.md#verification). The least floor at `3BL01311439` is 2766131348 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [2,112 binary placements](audit.txt), price domains, physical counts, coefficients and deductions. The [price review](review.py) checks [8,789 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
