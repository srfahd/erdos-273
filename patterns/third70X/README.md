# Removing a third from the support of 70

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the two-digit theorem](../digitX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H,K$ for the halves of 28 and 60.

**If 180 is in $R_0$, it must have the digit of 40 modulo 5. In this case 240 must lie on $K$, in eighth 3 or 7, and its digit at 5 must also be that of 40.**

## The contrary placement

By [the two-digit theorem](../digitX/README.md), 180 in $R_0$ lies on $H$ and uses one of the digits of 40 and 60. Suppose it uses the digit of 60. We treat all six eighths of 240 without restricting its digit.

Use [the same normalization](../loc240X/README.md#proof) with the third of 180 numbered 0 within $R_0$. Write $q,i,h$ for the quarter of 88, eighth of 112 and half of 396. Take $(q,i)=(0,0),(0,2),(3,0)$ and $h=0,1$. Mark 352 in sixteenth 3 when $(q,i,h)=(3,0,1)$. For the eighth $e$ of 240 use $0,2,3,4,6,7$. Its transformed residue is 0 modulo 6 and $2e$ modulo 16. The tags `qXLihDe` give 36 cases. Keep [the comparison in region 1](../digitX/README.md#overlap-on-the-same-physical-cell), with the two pairs in different thirds and the eighth of 336 left free.

## The support that remains in $R_0$

The classes at [70, 210 and 60 have a common digit](../markLeftFV/README.md) at 5. In $R_0$ on $K$, every point of 70 belongs to 60. On $H$ in the third of 180, every point of 70 belongs to 180 by the contrary placement. Omit these traces of 70. Its remaining support on the binary and ternary coordinates is contained in $H$ crossed with two thirds of $R_0$, a rectangle of width $1/4$ and height $2/9$ in the full-period normalization.

Recompute [the physical counts](../digitX/README.md#overlap-on-the-same-physical-cell) with no singleton deletion. Retain the eight thousandths of 250 and add 200 thousandths each on the third and half of 180 and on the eighth of 240. Omit the physical mark of 70 on $K$ and in the third of 180 on $H$. The [clipped quarter](../small280V/README.md#clipping-on-quarter-1-of-region-0) is unchanged because it is disjoint from both additions.

Where the two additions meet, the length is 848 thousandths. At this length and at 888 elsewhere on $K$, the mark of 70 is absent. Use the high coefficients at 800 and multiply the pure coefficient there by $152/200$ or $112/200$, respectively, by the selected mass bound. Where the mark remains, the length is at most 648. Recompute the bands of the mixed comparison. Only the saving in $R_1$ is added separately.

## Interpolation on the ternary axis

In every test contained in $K$, put 70 last with zero charge as before. In a whole test or one contained in $H$, use binary depth 2 for 70, restricted to the test width. After [initial interval compression](../rederive339/README.md#compression-and-one-hand-calculation) average the two mixed lists with 70 at ternary depths 1 and 2, using the same order.

Indeed at fixed compressed horizontal position the other supports are constant on the strip between heights $1/9$ and $1/3$. The mixed discount at rank zero of 5 acts only on labels prime to 5 and is independent of 70. The desired height $2/9$ is the midpoint. Thus every prefix integral is the mean of its two endpoint values. Take successive differences and round the endpoint prices and their mean upwards.

Every comparison gives a positive margin. Hence 180 uses the digit of 40 when it is in $R_0$. By [the eighth deletion theorem](../cut70X/README.md#conditional-theorem), 240 also uses this digit. The two-digit theorem excludes equal digits on $H$, leaving only the indicated two eighths on $K$.

## Verification

The [verifier](check.py) uses [seven lists](weights.gz) and reuses 29 lists of [case F](../digitX/weights.gz) with new physical counts and prices. There are 4,969 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `0XL00D2` and equals 131049704 in [fast mode](fast.txt) and 131049705 in [signed mode](signed.txt).

The [audit](audit.py) checks [1,132,992 address projections and 80,622 physical cells](audit.txt) together with the compressed heights. The [direct integration](split.py) inserts the boundary at height $2/9$ on [all 939 tests using the interpolation](split.txt). The [clipping check](review.py) recomputes [25,850 prices on 50 distinct tests](review.txt) in quarter 1.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review split
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~

## Combined replay

Under the stated hypotheses [180 is necessarily in the progression of 30 on the half of 28](../other486X/README.md). Hence the conclusion above holds whenever 270 has even residue. The [three lifts of 100, 150 and 250](../traces250X/README.md) are forced under those same hypotheses.

After the [previous 341 comparisons](../loc240X/README.md#combined-replay), the [replay](replay.py) covers [266 comparisons and 35,489 regional tests](check.txt) per arithmetic mode, including the [separate bounds on multiples of 11](../exposed352X/README.md). These counts include multiplicity. The full command rebuilds the signed support table, runs each verification in a fresh process and checks the transcripts byte for byte.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The [finite implication check](chain.py) also starts from the signed and fast comparison tables and [enumerates](chain.txt) 96 choices of quarter, eighth, half, sixteenth of 352 and eighth of 336 before grouping. It checks all placements of 180 and 240 left by the preceding results and enumerates the possible residues modulo 25 at 250 in the progression of 30.

~~~sh
python3 -B chain.py | diff -u chain.txt -
~~~
