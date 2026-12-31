# Locating 240, 336 and 400 when 270 and 420 lie with 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for 396 on the half of 60 and 270 with 42](../right3420C/README.md#conditional-theorem). Suppose also that 420 lies with 42 modulo 6. Let $R_0,R_1$ denote the progressions of 30 and 42 modulo 6 respectively, $H$ the half of 28 and $K$ the half of 60. By that theorem the tag is `3CL02021` and 420 lies in $R_1\cap H$.

**Both 180 and 240 have the digit of 40 modulo 5. On putting 352 on sixteenth 3, the eighths of 336, 400 and 240 can simultaneously be put at 4, 1 and 7 respectively.** Only the sibling choice 1 or 5 at 400 is used in the last normalization.

## Coordinates and orbits

Write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on $R_z$. Here 112 is on eighth 0 and 88 is on quarter 3. As in [the previous comparison](../right3420C/README.md#the-positions), normalize 352 to $t\equiv3\bmod16$. We can still exchange sibling eighths 1 and 5, or 2 and 6, carrying all descendants along. The sibling eighths 3 and 7 must now be distinguished.

Use [the position suffix](../cross3Q/README.md#positions-and-digits) `pirfedw`. Here $p$ is the quarter of 280, $i$ the eighth of 336, $r=3$ the sixteenth of 352, $f$ the eighth of 400, $e$ the eighth of 240 and $w=1$ the position of 420 in $R_1\cap H$. A 9 does not specify a position within its known domain. The character $d$ determines the comparison. The table gives all 32 cases, with omitted numerical fields set to 9.

| $d$ | $e$ | $i$ | $f$ | $p$ | Count |
|---|---|---|---|---|---:|
| G, T | 9 | 9 | 9 | 9 | 2 |
| F, S, E | 0, 2, 4 | 9 | 9 | 9 | 9 |
| U | 1 | 9 | 9 | 9 | 1 |
| P | 3, 7 | 9 | 9 | 9 | 2 |
| K | 3 | 0, 2 | 9 | 9 | 2 |
| K | 3 | 4 | 0, 1, 2, 3, 4, 7 | 9 | 6 |
| K | 7 | 0 | 9 | 9 | 1 |
| K | 7 | 9 | 0, 2, 4 | 9 | 3 |
| K | 7 | 2, 4 | 3, 7 | 9 | 4 |
| K | 7 | 2 | 1 | 0, 2 | 2 |

## Physical comparisons

Keep the [marks in the progression of 42](../right3420C/README.md#the-positions) for $y=2$, with no overlap discount at 270. In particular increase the individual length at 5 by 40 thousandths for a marked 400 only where the new length is at most 648 thousandths. At 7 retain the event of 420 on $H$. For specified $p$ [mark 280](../cross3Q/README.md#high-pure-and-mixed-terms) on that quarter in both progressions. Use all 296 deductions except those of 352 and any marked 336, with full mixed prices. These extra events of 280 and 420 affect only the high and pure bounds.

Write $D,S,F$ for the digits of 40, 60 and 100. In $R_0$ neither [180](../inside180Q/README.md#position-of-180) nor [240](../right240X/README.md) can have the digit of 10 or 30 by privacy. Thus [the five distinct digits](../locate270T/quarter.md) leave only $D,S,F$. On $K$ the digit $S$ is also impossible for 240 by containment in 60, and on quarter 1 the digit $D$ is impossible by containment in 40.

Mark 180 on $H$ throughout its third. All ninths in $R_0$ otherwise have the same counts, so we may use $j=0,3,6$ in this region. This is a histogram identity for every choice of the third. Keep [the individual deletion credit and the bounds on the half of 28](../cross3Q/README.md#counts-in-the-progression-of-30) with the following changes. Lengths are in thousandths.

* `G` tests digit $F$ at 180. Remove the 40 of 150 wherever 180 is active. `T` tests digit $S$ at 180. Omit 70 there. Leave 240 unmarked in both cases. This forces digit $D$ at 180.
* With 240 on $H$, add its 200 on its eighth. For its digit $F$ use `F` and delete the 40 of 150 on that eighth. For $S$ use `S` and omit 70 there. For $D$ use `E` and delete the 200 of 180 on their intersection.
* For 240 on quarter 1, use `U` and retain the price domain of its eighth without a physical mark.
* For 240 on quarter 3, add its 200 on its eighth. If its digit is $F$ use `P`, deleting the 80 of 100 and 150 there, both covered by that digit. This leaves 808 with credit for 80. For $D$ use `K`, retaining the full 888. Only in `K`, for tests contained in this eighth, [clip the remaining width](../cross3Q/README.md#clipping-on-an-eighth-of-quarter-3) to $112/(1000-d_5)$ with prefix $10,30,240,60,100,150,250$. There is no 270 in $R_0$.

For `S` apply [the eighth deletion at 70](../cut70X/README.md#the-reduced-support). For `T` its remaining support is $H$ crossed with six ninths. The [interpolation in ternary height](../third70X/README.md#interpolation-on-the-ternary-axis) uses equal weights at $1/3,1/9$ for the resulting height $2/9$, with one common order. In all cases 70 is omitted on $K$.

All comparisons are strictly positive. To see the remaining choices for `K` when $e=7$, first reduce an even $f$ to 0, 2 or 4 without prescribing $i$. For odd $f$ independently reduce $i$ to 0, 2 or 4 and $f$ to 1, 3 or 7. Only $i=4,f=1$ escapes the table. This proves the claimed restriction and leaves both quarters of 280 open.

## Verification

The [verifier](check.py) uses [26 integer lists](weights.gz). Each mode recomputes 5,272 tests. The minimum floor in units of $10^{-15}$ is 383907112 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [the addresses, counts and orbits](audit.txt), covering 13,808 raw placements and identifying the 16 remaining placements before normalization. The [direct review](review.py) checks [21,714 clipped prices and the extents at 70](review.txt). Use [the same external files and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
