# Two possible digits of 270 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 112](../even112RFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30, the classes at 210 and 270 lie in the progression $R_1$ of 42, and 70, 100, 150 and 210 all have a common digit $F$ modulo 5.

**The digit of 270 modulo 5 is that of 30 or that of 60.** There is no assumption on the digit of 250.

## Comparison

By [the comparison modulo 125](../even250FV/README.md), 270 has a private point and avoids $F$. It cannot share its digit with 10 since 10 would then cover it throughout. By [the first witness in quarter 1](../locate270T/quarter.md), the remaining digits are precisely those of 30, 40 and 60.

Suppose 270 has the digit of 40. By the comparisons at [250](../right250FV/README.md), [88](../evenRightFV/README.md) and [112](../even112RFV/README.md), 250 is odd, 88 is in quarter 3, and 112 occupies an even eighth. Exchange the two even quarters and interchange the two eighths inside the selected even quarter as needed to move 112 to eighth zero. Transport the finer positions of all classes simultaneously. These permutations preserve 40 and 88.

Use the [two choices B and C for 270](../right250FV/README.md#ten-comparisons) relative to the third of 126. Use [the same physical lengths and charges](../right250FV/README.md#lengths-and-charges), with $P=L=8$, $N=0$ and $q=3$. Count one more individual requirement at 7 on eighth zero in both regions from 112. The count at 7 including the marks is at most six.

In quarter 1 of the prescribed ninth of 270 in region 1, the class of 40 covers 270. Take the deleted length $s=200$ there and zero elsewhere. This leaves $a=448$ on that part, still above the threshold 248 in the half of 100 in region 1. For cap $d/1000$ take the [singleton saving](../even250FV/README.md#physical-lengths-and-savings) of density

```math
\frac{(648-d)_+-(448-d)_+}{1000-d}
```

on each of those sixteenths in the prescribed ninth, of measure $1/864$. Retain the nominal charge for 270 in mixed comparisons. All other terms are unchanged. Both comparisons are strictly positive. Thus 270 cannot use the digit of 40, proving the assertion.

## Verification

The [verifier](check.py) uses the same [integer list](weights.gz) in the two cases with recomputed profiles and prices. There are 308 tests with multiplicity. The smallest normalized floors occur in `3OB` and are 18313618647 in [fast mode](fast.txt) and 18313618648 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [62,944 projections and 6,480 cells](audit.txt) with multiplicity. The [price check](review.py) performs a [separate integration](review.txt) over the strips on 5.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
