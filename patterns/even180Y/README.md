# An excluded half for 180 in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. **If 180 belongs to the progression of 42 modulo 6, it differs from 28 modulo 4.**

By [the regional theorem](../loc1110Y/README.md) the orientation is `1110Y`. Use [the comparison F](../digit1110Y/README.md) with its price of 70 in region 0, the progression of 30, and the same grouped event in region 1, the progression of 42. Retain the same overlap credits in region 0, using the ordinary excess when `330T` leaves only 80 rows. Keep 112 at octant zero and 198, 330, 378 and 396 in region 1. Leave 240, 336, 352, 420, 448 and 750 unrestricted.

## A third of the even half

Suppose 180 belongs to region 1 and agrees with 28 modulo 4. In transformed coordinates on the large parity $x=2q$ this gives $x\equiv4\bmod12$, where $12=\gcd(24,180)$. Sum its price at this one compatible address across the tests. Keep the mixed price kernels, mixed discounts and all charges for high and pure terms in region 0 unchanged.

In region 1 take the [individual lengths of the earlier calculation](../why336Y/README.md#physical-lengths) with 336 and the half of 396 unmarked. In addition $180=4\cdot9\cdot5$ contributes a length of $1/5$ at 5 on one third $T$ of the ternary rows in the even half. Let $y=0,\dots,8$ index ninths with 126 on $y\equiv0\bmod3$. Take the ninth $W$ of 378 and third $t$ of 198 independently of $T$, so that all $9\cdot3\cdot3=81$ placements are admitted. The sums of individual lengths at 5, 7 and 11 are

$$
\begin{aligned}
1000a &=208+40[q\text{ odd}]+200[q\equiv1\bmod4]
                 +200[q\text{ even},\ y\equiv T\bmod3],\\
7b&=1+[q\text{ even}]+[q\equiv0\bmod8]+[y\equiv0\bmod3]+[y=W],\\
11c&=2+[y\equiv t\bmod3].
\end{aligned}
$$

For the [width outside the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit) $G$ of 70 and 210, use at least
$$
5+5[q\equiv1\bmod4]+[q\text{ odd}]
$$
forbidden children modulo 25. Indeed 10 and 40 contribute distinct digits outside $G$ wherever active. On odd $q$, 100 excludes another child in a third digit outside $G$ by [the five distinct residues](../digit1110Y/README.md#conditional-theorem). This count needs no assumption on the digit of 180.

Compute the high and pure coefficients before sorting as in the earlier calculation. For each placement sort the binary coefficients within each ninth, compute the indicated band mean and sort the nine means. Each appears nine times. With 80 rows discard one copy of the least value. The maximum bounds the inner contribution, the smallest $n-27$ retained values give the high outer average and the pure average uses all $n$. Then maximize each bound over the placements. This gives a positive margin for each tuple, contradicting the nonpositive bound required of a cover.

## Reproduction

The [verifier](verify.py) uses one vector per tuple with both parities at each of 352 and 448. The [transcript](replay.txt) contains 967 regional tests including 309 double events. Each line gives the tuple, test count, double events and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **32,902,284,559**.

The [independent audit](audit.py) expands all 81 placements with integer survival numerators for every distinct set of new high and pure bounds. Its [transcript](audit.txt) covers 83 checks, 36 with 80 rows and 47 with 81 rows.

Run here with [the two external inputs](../choice389/README.md#replay) for the first command. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -Bu audit.py
~~~
