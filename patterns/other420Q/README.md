# Locating 420 when 88 lies on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used for the other half](../half420Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 equal to zero. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively and $H$ for the half of 28.

**The class at 420 lies in $R_0$ on $H$ and has a private point.**

## The 42 comparisons

By [the location theorem](../even420V/README.md), 420 is indispensable and lies in one of these two progressions. By [the first half calculation](../half420Q/README.md), it cannot lie in $R_1$ on $H$. Suppose it lies in $R_1$ on the opposite half. Use the same 24 tags `0dLiyueh` as for the first half, without assuming any further restriction on 270.

Append two digits $k,r$ for the eighth of 336 and the sixteenth of 352 respectively. A 9 means unspecified within the known domain. In transformed coordinates use $x=2t$ on the large parity. Thus $i$ is the eighth of 112 and $h$ the half of 396.

| $i$ | Group | $h$ | Suffixes | Comparisons |
|---|---|---|---|---:|
| 0 | B, C | either | `99` | 8 |
| 0 | D, F | 0 | `99` | 2 |
| 0 | D, F | 1 | `90`, `94` | 4 |
| 2 | B, C | 0 | `90` | 4 |
| 2 | B, C | 1 | `09`, `29`, `69` | 12 |
| 2 | D, F | 0 | `09`, `29`, `69` | 6 |
| 2 | D, F | 1 | `09`, `29`, `60` | 6 |

The sixteenth of 352 belongs to quarter 0, so is 0, 4, 8 or 12. Swapping sibling sixteenths reduces these to 0 and 4. For $i=0$ we retain both when needed. For $i=2$ the sibling eighths 0 and 4 remain interchangeable. Use this swap to reduce the eighth of 336 to 0, 2 or 6 if prescribed. In the only simultaneous prescription, the eighth of 336 is 6. Hence the same swap remains available to put 352 in sixteenth 0. Carry all descendants along. This preserves the quarter of 88 and all other imposed addresses.

## Physical counts and prices

Use [the first half calculation](../half420Q/README.md#proof) with these changes.

* At 420 require $x\equiv10\bmod12$. Include its additional mark at 7 in the high and pure terms precisely in $R_1$ on the half of 60. Keep all mixed charges as before.
* If $k\ne9$, require $x\equiv2k\bmod16$ at 336 and increase the individual count at 7 on this eighth of $R_1$, truncating to five.
* If $r\ne9$, require $x\equiv2r\bmod16$ at 352 in the price comparison. On sixteenth $t\equiv r\bmod16$ in both progressions increase the individual count at 11 by one. This gives at most six. In particular use the new count in the rectangle and the mixed intersection term.
* Omit each individually marked label among 336 and 352 from the [296 additional deductions](../all296DV/README.md), retaining the ordinary mixed prices throughout.

Each comparison gives a positive margin. Thus 420 lies in $R_0$, and [the half theorem](../quarter420DV/README.md) puts it on $H$.

## Verification

The [verifier](check.py) uses [fourteen integer lists](weights.gz) and recomputes 6,690 regional tests per mode. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The minimum floor at `0DL0101190` is 30932657 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [1,152 placements, 1,321,824 addresses and 78,624 cells](audit.txt) as well as the deductions. The [price review](review.py) checks [25,333 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [the previous five blocks](../right3240Q/README.md#combined-replay), [the replay](replay.py) checks [the two placements of 378](../discount126Q/README.md) in [the two quarters](../discount3126Q/README.md) and [the exclusion of B](../double126Q/README.md). Independently it checks the two half calculations for 420 in quarter 0, including the B positions. Its [output](check.txt) lists the 24 remaining normalized tuples. This is a count within the stated family only. The five blocks give 91 comparisons and 13,945 tests per mode. The full option regenerates 20 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
~~~
