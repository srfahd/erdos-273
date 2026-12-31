# Locating 180 on the parity of 30 and 42 in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 336 in quarter 3](../three336Q/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`. The quarter of 88 is 3 and the normalized eighth of 112 is 0. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**The class at 180 lies in $R_0$ or $R_1$ and has a private point.**

## Proof

Use [the placement of 336](../three336Q/README.md) and [the parity of 400](../parity400Q/README.md). Suppose 180 is missing or lies outside both progressions. Take the 172 tags `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions). Use the same price domains and physical counts as in [the calculation for 336](../three336Q/README.md#the-positions) with the following changes in transformed coordinates.

* Require $x\equiv4\pmod{12}$ at 336.
* Allow $x\equiv 1,2,3,5\pmod 6$ at 180. The prices at 180 are nonnegative, so this allows absence as well.
* Require $x\equiv 0\pmod 2$ at 400. For the six tags with $y=e\ne0$, $h=1$ and $3\mid u$, prescribe $x=2t$ with $t\equiv s\pmod8$ for $s=0,1,2,3,4$ in turn. The same permutations of sibling eighths preserve the required half of 336 and the allowed addresses of 180. Use suffix $s$ for these cases, R when only parity is prescribed.

There are $166+6\cdot5=196$ comparisons. In each split case include the mark of 400 in $R_1$ on the prescribed eighth except where adding 40 thousandths would take the individual length above 648 thousandths. Neither 180 nor 336 has an individual mark. Keep both unions, all clipped prices, the rectangle of 462 and all [296 increments](../all296DV/README.md) as before. In particular 336 still receives its individual increment at 7 where applicable.

Normalize the base, intersection saving and each increment separately by the total regional weight. Round each down in units of $10^{-15}$. All sums are strictly positive. This excludes every case and proves the private-point assertion because removal of a redundant class at 180 preserves the hypotheses.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) shared by B and C, and by D and F. It recomputes all prices and counts at each position. The 196 comparisons use 19,080 tests per mode. The least margin occurs at `3DL01201R` and is 1162412638 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks the permutations at 400, price domains, physical cells and coefficients, including the [separate check of the increments](../all296DV/intervals.py). The [audit transcript](audit.txt) records 1,376 placements, 6,168,512 projected addresses, 320,472 cells and 3,361,204 address corrections. The [price review](review.py) checks [134,420 union prices and 4,136 clipped prices](review.txt) by direct integration.

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [locating 336](../three336Q/README.md#combined-replay), this [combined check](replay.py) covers [1,314 comparisons and 156,696 regional tests per mode](check.txt). It includes [the exclusion of quarter 1 at 88](../freeQ1DV/README.md), [the parity of 400](../parity400Q/README.md), the result on 180 above, the coincidences at [198 and 396](../meet198DV/README.md) and [126 and 378](../meet378DV/README.md) for pair `00` and the coincidence at [198 and 396](../meet02DV/README.md) for pair `02`.

Of the 688 original positions these comparisons leave at most 22 for `00`, 64 for `02` and 172 for `30`. The tests for 400 and 180 add restrictions without removing a position in this count. The full command rebuilds all 24 transcripts with the same external inputs.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
