# An even octant of 240 and the ninth of 270 in 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose that 180 lies in the progression of 42 modulo 6, giving code `110`. Use the usual transformed coordinates $x=2q$ on the large parity.

Suppose 400 occupies quarter 3, 600 occupies quarter 2 or 3 of region 0, and 240 lies in region 0 on the half of 28. Then **240 uses the digit of 70 modulo 5**.

## Lengths and charges

Use [750 in region 0](../away750Y/README.md) and [the halves of 196 and 396](../next196Y/README.md). In the [comparison with 400 and 600 marked](../move600Y/README.md) take the octant $p=3,7$ of 400, the quarter $h=2,3$ of 600 and all four even octants $j$ of 336. For 196 take the charge at zero modulo 4 and add $1/49$ at 7 on even $q$ in both regions. For 396 take the charge at 10 modulo 12 and add $1/11$ at 11 in its third on odd $q$ in region 1. Retain all placements of its third.

Fix the even octant $a$ of 240. Since $240=16\cdot3\cdot5$, add $1/5$ at 5 in region 0 on this octant, both for the mixed discounts and before sorting in the high and pure terms. Restrict its mixed charge to the single transformed address congruent to zero modulo 3 and to $2a$ modulo 8, using the [physical placement](../oct240/confirm.py). In region 0 the nominal sum at 5 in thousandths is

$$
456+240[q\text{ odd}]+200[q\equiv1\pmod4]+200[y=0]
+40[q=p]+40[q\equiv h\pmod4]+200[q=a].
$$

Here $q$ ranges over the eight octants and $y=0$ denotes the ninth $Y$ of 270. The sums at 7 and 11 are unchanged from the stated marks, and region 1 has no added length at 240.

Write $C,D,G$ for the digits of 40, 100 and 70 modulo 5. On $Y$, count three distinct whole digits outside $G$ from 10, 30 and 270. Elsewhere in region 0 use the following [lower bound off the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit), in units of one digit.

$$
2+[q\equiv1\pmod4]+\frac{1+[q\text{ odd}]}5+\frac1{25}.
$$

The first terms count 10, 30, 40, 150 and 100 where active. By [the condition on the leaves](../next180Y/transfer.md#conditional-theorem) at least one of 250 and 750 occupies a child of $D$ other than the two children at 100 and 150. It supplies the final term throughout region 0.

## Extra credit

Suppose 240 avoids $G$. Its [private point](../parityY/README.md) rules out the digits of 10 and 30 since both moduli divide 240 and its region is fixed. Thus both 240 and 270 use $C$ or $D$. On the intersection of octant $a$ and $Y$, equal digits give an overlap of 200 thousandths. With different digits, one whole digit is $D$. It covers the child at 150 and the leaf just identified, which are disjoint and have lengths 40 and 8. In either case use **48**. The nominal sum there is at least 856, so subtraction leaves at least 808, as required by [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds).

The [odd-half credits](../move600Y/README.md#credit-on-the-odd-half-of-region-0) are disjoint from this intersection. Use the same ordinary excess, now 96 in quarter 1 on $Y$. In addition take the lesser of the total credits from 104 on quarter 1 for digit $C$ and from 80 on quarter 3 for digit $D$, increasing the latter to 96 for a test covering the entire odd half. The even credit is independent of the digit. It enters as 24 times the same quarter coefficient for every test containing $a$ because one octant has half the size of one quarter.

## Verification

The [verifier](verify.py) uses three vectors for the 64 choices of $h,a,p,j$. The [transcript](replay.txt) also gives the test count, grouped event count and normalized margin at scale $10^{15}$ for each choice. All margins are positive, contradicting the nonpositive bound required of a cover. The minimum is **174,102,809** over 8,736 tests including 3,024 grouped events.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with them to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
