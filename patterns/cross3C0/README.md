# Locating 240, 336 and 400 when 270 lies with 42 and 420 lies with 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 270](../join3CQ/README.md#conditional-theorem). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively, $H$ for the half of 28 and $K$ for the half of 60. Thus 270 lies in $R_1$ and 396 lies on $K$. Assume 420 lies in $R_0$.

**Both 180 and 240 have the digit of 40 modulo 5. After normalizing 112 and 352 to eighth 0 and sixteenth 3 respectively, the eighths of 336, 400 and 240 can simultaneously be put at $(2,1,7)$ or $(4,1,7)$.**

## Proof

By [the separation of 198 and 270](../join3CQ/README.md), the tag is `3CL02021`. The class at 420 lies on $H$ by [the half theorem](../quarter420DV/README.md). Use [the same coordinates, digits and suffix](../cross3C/README.md#coordinates-and-orbits), with `w=0`. Thus in transformed coordinates $x=2t$ the suffix `pirfedw` gives the quarter $p$ of 280, the eighth $i$ of 336, the sixteenth $r=3$ of 352, the eighth $f$ of 400, the eighth $e$ of 240, the comparison $d$ and the location $w$ of 420. A 9 leaves the position unspecified within the known domain. Throughout take $p=9$.

Use [the physical comparison](../cross3C/README.md#physical-comparisons) with one change. The price address of 420 is now $x\equiv0\bmod12$ and [its additional event at 7](../cross3Q/README.md#high-pure-and-mixed-terms) is on $H$ of $R_0$. This event affects only high and pure terms. In particular it enters as the first event wherever 70 has been omitted on this half. Keep the two compulsory marks at 70 and 210 in $R_1$, with the mark of 330, the rectangle at 462 and the same mixed savings. The class at 420 keeps its ordinary mixed price.

The table describes all 31 comparisons.

| $d$ | $e$ | $i$ | $f$ | Count |
|---|---|---|---|---:|
| G, T | 9 | 9 | 9 | 2 |
| F, S, E | 0, 2, 4 | 9 | 9 | 9 |
| U | 1 | 9 | 9 | 1 |
| P | 3, 7 | 9 | 9 | 2 |
| K | 3 | 0, 2 | 9 | 2 |
| K | 3 | 9 | 0, 2, 4 | 3 |
| K | 3 | 4 | 1, 3, 7 | 3 |
| K | 7 | 0 | 9 | 1 |
| K | 7 | 9 | 0, 2 | 2 |
| K | 7 | 2, 4 | 3, 4, 7 | 6 |

As in [the other progression](../cross3C/README.md#physical-comparisons), privacy leaves only the digits of 40, 60 and 100 at 180 and 240, with the digit of 60 impossible at 240 on $K$. Positive margins for `G,T` force the digit of 40 at 180. Those for `F,S,E,U,P` force 240 onto quarter 3 with the digit of 40.

For `K`, after putting 352 on sixteenth 3, the exchanges $1\leftrightarrow5$ and $2\leftrightarrow6$ remain available on eighths, carrying all descendants along. If $f=2,6$ put $f=2$ without prescribing $i$. Otherwise independently reduce $i$ to $0,2,4$ and $f$ to $0,1,3,4,7$. At $e=3$ all choices are excluded. At $e=7$ only $i=2,4$ and $f=1$ remain. Both quarters of 280 within $H$ are still allowed.

## Verification


The [verifier](check.py) recomputes 4,817 regional tests per mode from [29 integer lists](weights.gz). The smallest normalized floor in units of $10^{-15}$ occurs at `3CL0202199327K0` and is 150154097 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [975,632 projected addresses and 52,650 physical cells](audit.txt) together with the gains and the 13,776 excluded and 48 remaining placements before normalization. The [price review](review.py) checks [20,163 clipped prices](review.txt) by direct integration and verifies the support of 70 in every test of $R_0$. Use [the same external files and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
