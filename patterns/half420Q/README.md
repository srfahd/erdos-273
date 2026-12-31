# Excluding 420 on the half of 28 in the progression of 42 for quarter 0 of 88

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 240](../right240Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 to be zero. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Let $H$ be the half of 28.

**If 420 lies in $R_1$ it lies on the half opposite to $H$.**

## Proof

Use [the 24 positions](../right240Q/README.md#positions) for quarter 0, before any conclusion on the ninth of 378 in B. In transformed coordinates write $x=2t$ on the large parity. By [the location of 240](../right240Q/README.md) and its [parity and private point](../right240X/README.md), require $x\equiv0\bmod6$ at 240. Indeed 6 covers the other odd progression. At 352 require $x\equiv0\bmod8$ by the calculations for [eighth 0](../match352DV/README.md) and [eighth 2](../second352DV/README.md) of 112.

Suppose 420 lies on $H$ in $R_1$, so $x\equiv4\bmod12$ there. Use [the physical comparison with 180](../right240Q/README.md#physical-counts-and-prices) in $R_0$, keeping the two or three additions in $H$. Use no individual marks for 240 or 352.

* For `0DL21011` and `0FL21011` append the eighth $i=0,2,6$ of 336. The sibling eighths 0 and 4 may be exchanged, carrying all descendants along, since 112 is on eighth 2 and 352 is constrained only to quarter 0. Require $x\equiv2i\bmod16$ in addition to $x\equiv4\bmod12$ at 336. In $R_1$ add one individual condition at 7 on eighth $i$, truncating the count to five. Omit 336 from the [296 increments](../all296DV/README.md).
* Otherwise append 9 and leave 336 anywhere on $H$ in $R_1$. Retain its increment.

On $H$ in $R_1$ include the event at 420 in the high and pure bounds only. Apply [the additional mark rule](../markRightFV/README.md#additional-marks-at-7-and-11) with the two grouped targets 70 and 210 first, one extra event from $420=12\cdot5\cdot7$, the mark of 330 and [the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462). Use $T=W_1$ without lift shortening. For individual count $b$ at 7 the effective multiplicities are $g=\min(2,6-b)$ and $n=\min(1,6-b-g)$. The additional event uses width $W_2$ if retained. The bound requires no assumption that the digit of 420 at 5 differs from the common digit.

Keep the mixed comparison including its price and ordinary increment for 420. The grouped pair still counts as two targets for the mixed saving. No ternary union applies. All $22+2\cdot3=28$ comparisons are positive.

## Verification

The [verifier](check.py) uses [ten integer lists](weights.gz) and recomputes 4,360 regional tests per mode. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The minimum floor at `0CL210119` is 444553712 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [288 placements, 881,216 addresses and 51,444 physical cells](audit.txt) as well as the deductions. The [price review](review.py) checks [10,857 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
