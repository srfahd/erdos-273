# Three distinct thirds in the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 396](../half3CQ/README.md#half-of-396) with word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. Write $R_0,R_1$ for these progressions and $H,K$ for the halves of 28 and 60.

**The class at 270 is in $R_1$. The pair 126 and 378, the class at 270 and the pair 198 and 396 lie on the three distinct thirds of $R_1$. The classes at 420 and 28 agree modulo 4.**

## The two positions with 270 in the progression of 30

By [the half of 396](../half3CQ/README.md#half-of-396) there are [four positions](../half3CQ/check.txt). Suppose 270 lies in $R_0$. This gives `3DL01011` and `3FL01011`. By [the simultaneous placement with 420](../cross3Q/README.md), 420 lies in $R_1$.

Use [the seven indices](../cross3Q/README.md#positions-and-digits) `pirfedw` and the same binary normalization. Put $p=9$ and $r=3$ throughout. Now $w=1,2$ locates 420 on $H,K$ respectively in $R_1$. In transformed coordinates use $x\equiv4,10\bmod12$ respectively in its price.

Use [the counts and reductions in the progression of 30](../cross3Q/README.md#counts-in-the-progression-of-30) including the two selected ninths of 180, the reductions of the support of 70, and clipping on quarter 1 and on the eighth of 240 in case K. There is no additional event at 7 for 420 in $R_0$. In particular the cells on $H$ where 70 is omitted have no event at 7. Retain the same singletons, deletion credits and mixed prices.

In $R_1$ use the same [individual marks and deductions](../cross3Q/README.md#high-pure-and-mixed-terms) for 336, 352 and 400. Add the event at 7 for 420 on its stated half only in the high and pure terms. Use [the rectangle rule](../markRightFV/README.md#additional-marks-at-7-and-11) with first width $W_1$ and additional width $W_2$. With individual count $b$ at 7 take $g=\min(2,6-b)$ targets on the first event and $\min(1,6-b-g)$ additional targets when 420 is active. Keep both grouped targets 70 and 210 in the mixed comparison. Keep the mark of 330, the rectangle at 462 and the ordinary mixed price and increment at 420. As before omit the increment for 352 and for 336 when marked.

## The 93 comparisons

The following rows specify $i,f,e,d$ for both groups except where indicated. Here 9 always leaves that index free within its known domain. In a row using $f$ from the set $L$ of eighths 0, 1, 2, 3, 4, 6 and 7 the exchange of sibling eighths 1 and 5 still preserves all prescribed positions.

| Group | $w$ | $i$ | $f$ | $e$ | $d$ |
|---|---|---|---|---|---|
| Both | 1, 2 | 9 | 9 | 1 | U |
| Both | 1 | 0, 2, 4 | 9 | 3 | K |
| Both | 2 | 9 | 9 | 3 | K |
| Both | 1 | 0, 2 | 9 | 7 | K |
| Both | 1 | 4 | $L$ | 7 | K |
| Both | 2 | 0, 2, 4 | 9 | 7 | K |
| Both | 1, 2 | 9 | 9 | 0, 2, 4 | F |
| Both | 2 | 9 | 9 | 0, 2, 4 | S |
| F | 1 | 9 | 9 | 0, 2, 4 | S |
| F | 1, 2 | 9 | 9 | 0, 2, 4 | E, G, T |
| D | 1 | 9 | 9 | 0 | S |
| D | 1 | 0, 4 | 9 | 2, 4 | S |
| D | 1 | 2 | 9 | 2, 4, 6 | S |
| D | 1, 2 | 9 | 9 | 9 | A |
| D | 1, 2 | 9 | 9 | 0, 2 | D |
| D | 1 | 0, 2, 4 | 9 | 4 | D |
| D | 2 | 9 | 9 | 4 | D |

When both $i$ and $e$ are used, exchanging 2 and 6 transports them together. In particular with $i=2$ in rule S keep both $e=2,6$. This yields 30 and 28 comparisons for D and F on $H$, and 15 and 20 on $K$. All are positive. Thus 270 lies in $R_1$.

By [the comparison with 126](../double126Q/README.md) it is outside the third of 126. By [the comparison with 198](../join3CQ/README.md) it is outside the third of 198. The [two pairs](../common0Q/README.md) already have different thirds. Finally [the half constraint on 420](../right3420C/README.md) applies, giving the last assertion. In the normalization of the [688 positions](../tripleDV/README.md#the-688-positions), only `3CL02021` remains. This reduction alone does not determine the existence of a covering in that position.

## Verification

The [verifier](check.py) uses [42 integer lists](weights.gz). Lists are reused across choices of digit or eighth with all coefficients and prices recomputed. In fast mode use [four binary strips](../spot240/four.py) to distinguish rank three from the higher ranks when the eighth of 240 affects the individual lengths. Signed mode uses the signed sum directly. Normalize the base, credit and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The 14,076 tests per mode give a minimum floor of 351429016 at `3DL0101199392D1` in [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [110,592 placements, 279 choices of thirds, 2,926,896 addresses and 166,554 physical cells](audit.txt) as well as the deductions. The [price review](review.py) checks [16,027 clipped prices](review.txt) by direct integration and checks the support of 70. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

The [replay](replay.py) checks the position sets in the four blocks starting from the [preceding reduction](../half3CQ/README.md#combined-replay). The [total](check.txt) is 197 comparisons with 30,356 tests per mode. The full option regenerates 16 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
