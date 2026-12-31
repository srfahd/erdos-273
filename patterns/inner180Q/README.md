# Excluding the opposite half at 180 for two pairs in the same respective thirds

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 336 in quarter 3](../three336Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be 3 and the normalized eighth of 112 to be 0. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively, $H$ for the half of 28 and $K$ for the other half. Suppose 198 and 396 lie on the same third of $R_1$, and likewise 126 and 378. The thirds of the two pairs may differ.

**The class at 180 lies in $R_0$ or in $R_1$ on $H$.**

## Proof

By [the parity calculation](../active180Q/README.md), 180 lies in one of these two progressions. Suppose it lies in $R_1$ on $K$. In the 22 tags `3dL0yueh` of [the placement of 352](../outer180Q/README.md), we have $y=e$ and $3\mid u$. That result forces 352 into the quarter of 88. Use its positions and price domains with the following changes.

In transformed coordinates write $x=2t$ on the large parity. Normalize the sixteenth of 352 to $t\equiv3\pmod{16}$ by exchanging sibling eighths in quarter 3 and then sibling sixteenths in the resulting eighth as necessary. Carry all descendants along. The prescribed eighth 0 of 112 and the quarter of 88 are preserved. In the price table modulo 144 take $x\equiv6\pmod{16}$ for 352, since $\gcd(352,144)=16$. The physical mark uses $x\equiv6\pmod{32}$. Thus the price maximum uses only the coarser of the two addresses.

At 400 retain the alternatives R and H of the previous calculation. In the six tags with $h=1$ and $y\ne0$, split the remaining positions into $t\equiv1,3,7\pmod8$. Eighth 5 may be taken to 1 without disturbing 352. Keep both eighths 3 and 7. As before the final digit $v=0,1,2$ specifies the third of 180. This gives $16\cdot3+6\cdot4\cdot3=120$ comparisons.

## Physical counts and prices

Increase the count at 11 by one on the sixteenth of 352 in both progressions. Omit the increment of 352 from [the price deductions](../all296DV/README.md) and retain the other 295. Keep the full ordinary price for 352. The count at 11 is at most six in $R_1$.

Write $x\equiv1+3j\pmod{27}$ in $R_1$. Start with the same individual length at 5 as before the marks of 180 and 400. Increase it by 200 thousandths when $t$ is odd and $j\equiv v\pmod3$, omitting that increase if it would take the length above 648 thousandths. For each numeric eighth of 400 add 40 thousandths on that eighth even when the length has reached 648. Thus the new length $a$ satisfies $a\le688/1000$.

For a cap $\delta_5$ let $v_5=1/(5(1-\delta_5))$ and $U=1-H_5(a)$. The inequality needed in the [joint zero ranks](../charge462V/README.md#the-joint-zero-ranks) is

```math
U=\min\left(1,\frac{1-a}{1-\delta_5}\right)\ge v_5.
```

It holds since $a\le 4/5$ and $v_5\le1$. In particular the convex integral bound there applies unchanged. Use [the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) with the grouped pair 70 and 210, the mark of 330, no additional events and the unspecialized width $W_1$ for 70 and 210. The count $b$ at 7 is at most five, so use $g=\min(2,6-b)$ targets at the high and pure terms. The [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) uses both targets, with $0<W_1\le v_5\le U$. The same length bound is sufficient for the remaining 295 deductions.

Neither ternary union applies. At fixed binary rank, only the three ninths of 180 and possibly the additional ninth of 270 can increase the individual length over the baseline that includes 400. Thus there are at least five ordinary ninths. The three smallest discounts coincide and the six remaining ones use their ordinary mean. Keep the original credits and clipped prices in $R_0$.

Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. All margins are positive. This excludes the assumed location at 180.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) shared by B and C, and by D and F. It recomputes every price and physical count. There are 16,636 regional tests per mode. The least resulting floor at `3DL0101110` is 2011276206 in [fast mode](fast.txt) and 2011276206 in [signed mode](signed.txt).

The [audit](audit.py) checks [2,112 raw placements, 3,776,640 projected addresses and 196,236 physical cells](audit.txt) with multiplicity. It checks the coefficients by direct integration of the nested widths. It includes the [separate check of the increments](../all296DV/intervals.py). The [price review](review.py) checks [9,306 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
