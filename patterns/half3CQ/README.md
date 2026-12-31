# Locating 270 when 396 is on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 420](../even396Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, write $R_0,R_1$ for the progressions of 30 and 42 respectively modulo 6, and $H$ for the half of 28. Thus 396 lies on $H$.

**The class at 270 lies in $R_0$.**

## Proof

Suppose 270 is in $R_1$. As in [the placement of 420](../even396Q/README.md#proof), the tags are `3CL01010` and `3CL02020`. The class at 420 is in $R_0$ on $H$. Write $x=2t$ on the large parity. Append the eighth $f$ of 400 and the sixteenth $r$ of 352, writing 9 for an unspecified sixteenth within quarter 3. Use
~~~text
09 29 49 13 33 37
~~~
Indeed, exchange sibling eighths $2\leftrightarrow6$, $1\leftrightarrow5$ or $3\leftrightarrow7$ to normalize $f$ while preserving eighth 0 of 112. For $f=1$ the last exchange is still available to put 352 in eighth 3. For $f=3$ retain both eighths 3 and 7 at 352. Exchange sibling sixteenths inside the chosen eighth as needed, carrying all finer descendants along. This preserves the quarter of 88 and all other imposed addresses.

Use [the physical comparison and prices](../end0CQ/README.md#physical-counts-and-prices) with 88 now in quarter 3 and 112 on eighth 0. Keep the 180 mark in $R_0$ on $H$ and third 0, and the extra event at 7 for 420 in the high and pure bounds there. At 400 use $x\equiv2f\bmod16$ and add 40 thousandths at 5 on eighth $f$ of $R_1$ wherever this leaves at most 648 thousandths. At 352 use $x\equiv6\bmod8$. For $r\ne9$, require also $x\equiv2r\bmod16$ at 352 and increase the count at 11 in both progressions on $t\equiv r\bmod16$. The count remains at most six. Omit the increment of 352 from the [296 additional deductions](../all296DV/README.md) only when so marked. Keep its ordinary mixed price throughout. Leave 280, 336 and 240 unmarked.

No ternary union or correction for overlapping thirds is used. Every comparison is positive. This excludes $R_1$.

## Verification

The [verifier](check.py) uses [six integer lists](weights.gz), one per suffix, recomputing the physical coefficients and prices for both tags. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. There are 1,824 regional tests per mode. The least resulting floor at `3CL0202013` is 9738835125 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [192 placements, 377,664 projected addresses and 21,924 physical cells](audit.txt) as well as the deductions. The [price review](review.py) checks [4,136 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Half of 396

Under [the hypotheses used to exclude quarter 0](../end0CQ/README.md#quarter-0-is-impossible), **396 and 60 coincide modulo 4**. Indeed, if 396 were on the half of 28, [the first calculation](../even396Q/README.md) would put 420 in the progression of 30 there. Then [the second calculation](../half3DFQ/README.md) would put 270 in the progression of 42 and the present argument would exclude it. These are the only two progressions available to 270. The half of 60 is opposite to that of 28 in orientation `111`.

## Combined replay

The [replay](replay.py) checks the partition of the [eight tuples](../end0CQ/check.txt) and compares the two arithmetic modes on the three blocks. They have [26 comparisons with 4,332 tests per mode](check.txt). The full option regenerates 12 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
~~~
