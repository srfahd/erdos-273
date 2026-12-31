# Separating 270 and 150 by the digit of 100

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**The digits of 270 and 150 modulo 5 differ.**

## Two possible digits of 100

Suppose 270 has the digit of 150. By [the first restriction](../avoid270W/README.md), 70 differs from 150, and 88 and 352 share quarter 3. By [the restrictions involving 60](../digit60W/README.md), 70 differs from both 40 and 60. The [private point of 70](../both70/README.md) in $R_0$ distinguishes it from 10 and 30. The [first witnesses](../allLeft/README.md) in quarters 1 and 0 give pairwise distinct digits for 10, 30, 40 and 150, and likewise for 10, 30, 60 and 150. Thus 40 and 60 have the same digit. On quarter 1 the [private lift](../liftR1/README.md#private-columns-in-the-progression-of-30) of 100 lies outside the three rows of 10, 30 and 40. Only the digits of 150 and 70 remain.

Use the [normalization of the inside case](../avoid270W/README.md#the-twelve-comparisons) with 112 on eighth 0 and 352 on sixteenth 3, marking 352 at 11 in both regions but leaving 336 free on the half $H$ of 28 in $R_1$. Put 270 on ninth 0 in $R_0$ and 126 on third 0 in $R_1$. Let $K$ be the other half, which contains 100. Leave 600 unrestricted. Write $a$ for the original compulsory length at 5 in thousandths, $d$ for the cap in thousandths, and $v=200/(1000-d)$.

* In E the digits of 100 and 150 coincide. On ninth 0 of $R_0$ the class of 270 covers the lift at 150 everywhere and the lift at 100 on $K$. Remove a length $s=40$ on $H$ and $s=80$ on $K$ on this ninth. The two lifts are distinct modulo 25 by the witness in quarter 1.
* In M the digits of 100 and 70 coincide. Remove only the length $s=40$ on ninth 0 of $R_0$, the lift at 150. Use the additional information on 70 as below.

In both cases put $s=0$ elsewhere and retain the original singleton prices. Every test in $R_0$ satisfies $d\le448\le a-s$, so the [saving](../avoid270W/README.md#the-ninth-of-270) is $s/(1000-d)$ on each cell before compression. In the high and pure bounds use the upper mass $U=1-H_5(\min(800,a-s)/1000)$ with $U\ge v$. Use the unchanged marked calculations for E and on $H$ for M.

## One lift less on the digit of 70

Consider M on $K$ in either region. The class of 100 excludes one of the five lifts of the digit of 70 modulo 25. Each remaining lift has selected mass at most $v/5$.

In $R_0$ use [the fractional charge](../n5V/README.md#a-fractional-charge-at-5) with $r=1$. The upper length for the event of 70 is $4v/5$. Enlarge it to the minimum of this length and the selected mass. The upper mass off the event is then $U-4v/5$. Every regional test here in $R_0$ is contained in one half. In the mixed calculation on $K$ use the mixture of the ordinary prices and those with the exponent of 5 at 70 raised to two, with weights $3/4$ and $1/4$ respectively.

In $R_1$ the union of the two digits of 70 and 210 has mass at most $4v/5+v$. Use $T=\min(U,9v/5)$ on $K$, retaining $T=\min(U,2v)$ on $H$. Enlarge the union to the minimum of $T$ and the selected mass. This meets the hypotheses $v\le T\le U$ of the [joint cap with 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), with no restriction on the intersection with the event for 330. For the mixed calculation sort the two nonnegative coefficients $U-T$ and $T-v$ independently as in [the one-digit comparison](../digit60W/README.md#comparison). Each is constant in the ternary direction. Other positive-depth inputs on the 5-axis have width at most $v$, so their ranks stay unchanged. No additional mixed credit enters.

Both comparisons are positive. This exhausts the possible digits of 100 and proves the theorem.

## Verification

The [verifier](check.py) uses [two integer lists](weights.gz) and recomputes 324 regional tests in each mode. The least floors in units of $10^{-15}$ occur at M, with 1399448474 in [fast mode](fast.txt) and 1399448478 in [signed mode](signed.txt). The [audit](audit.py) checks [62,944 projections, 6,516 physical cells and 484 endpoints](audit.txt). The [price review](review.py) checks [8,789 mixed prices for the fractional charge and 16,544 for the union](review.txt) by direct integration. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
