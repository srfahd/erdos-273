# Locating 270 on the small parity

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the two compulsory pairs](../ninthX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The class at 270 lies in transformed region 5. The class at 540 lies outside transformed region 3.**

Moreover [at least twenty rows](rows.md) are exposed on deleting 108, 162, 486 and 270, even [in a single column](columns.md). In particular 108, 162 and 270 are active in three different residues modulo 27.


## The first exclusion

Suppose 270 is in transformed region 3. By [the simultaneous exclusion](../pair3X/README.md), 540 then lies outside region 3. The [support table](../supportX60V/signed.txt) therefore permits us to restrict its transformed address to 0, 4 or 5 modulo 6. Keep the other restrictions of [the quarter comparison](../quarterX/README.md), including the placements of 280, 420 and 462. By that comparison and the [binary normalization](../markX60V/README.md#proof), the quarter $q$ of 88 and eighth $i$ of 112 form one of the pairs $(0,0),(0,2),(3,0)$. Take $h$ to be the half of 396, whose transformed residue is $2h$ modulo 4.

Use [both compulsory pairs](../ninthX/README.md). In $R_1$ normalize the common third of 126 and 378 to 0 and the ninth of 378 to 0. The remaining choices within that third preserve the stated restrictions, as no other prescribed location distinguishes its ninths. The common third $y$ of 198 and 396 can be 0, 1 or 2. Add the count at 11 from 198 in that third, and the count from 396 in its intersection with half $h$. Add a count at 7 for 378 on ninth 0, truncating the individual count at four before the pair 70 and 210 by the [truncation rule](../markX60V/README.md#proof) used in [the previous comparison](../doubleX/README.md#the-fourteen-cases). Use the full mixed prices of all four labels.

Tags have the form `qXLihdsy`. The pair of symbols $d,s$ records the tests on 180 and 352.

| $(q,i,h)$ | Choices of $d,s$ | Integer lists | Cases over all $y$ |
|---|---|---:|---:|
| $(0,0,0),(0,0,1),(0,2,0),(0,2,1),(3,0,0)$ | `Ox`, `Hx` | 10 | 30 |
| $(3,0,1)$ | `NX`, `OI`, `HI` | 3 | 9 |

The symbol `x` leaves 352 free. In the last row put 352 in `X` if it lies outside quarter 3 of the large parity, including a possible absence. This uses every address except 6 modulo 8, with no physical mark. Otherwise use `I`. Within quarter 3 the two eighths can be interchanged and so can the two sixteenths of either eighth. The address restrictions on all other labels are invariant under these permutations. In particular the two affected residues 22 and 46 modulo 48 are both allowed for 576. Transport all finer binary digits with them. Thus we can put 352 in sixteenth 3, at transformed residue 6 modulo 32. Add its individual count at 11 there in both large regions. The price restriction uses only the projection 6 modulo 16, since $\gcd(352,144)=16$. The individual count at 11 in $R_1$ is now at most six.

As in [the split at 180](../pair3X/README.md#two-alternatives-for-180), `H` puts 180 in $R_0$ on the half of 28, `O` puts it outside that set and `N` imposes no extra restriction. In `H` normalize the third of 180 to 0 in $R_0$ and add 200 thousandths to the individual length at 5 on its support. The resulting 648 thousandths are outside the clipped quarter of $R_0$.

These are the only changes to the physical comparison. In particular retain the [mixed intersection saving in region 1](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1), with the marked 330 and grouped 70 and 210, and the rectangle of 462. Every comparison gives a strictly positive margin. Hence 270 lies in region 5.

## The exchange

If 540 were in region 3, place 270 on its reduction modulo 270. Put 540 on the old class of 270 restricted to the [free small parity](../gridDV/README.md#the-small-parity), where every free point has transformed residue 3 modulo 4. This is a single class since $\operatorname{lcm}(270,4)=540$. Coverage and all initial hypotheses are preserved. The new class at 270 still has even original residue, now in region 3, contradicting the first exclusion. This is the [exchange previously checked on the twelve frames](../nextX/direct.py). The derived restrictions apply afresh to the new covering.

## Verification

The [verifier](check.py) uses [thirteen lists](weights.gz) and 6,051 regional tests counting multiplicity. The smallest margin in units of $10^{-15}$ occurs at `3XL01OI1` and `3XL01OI2`, with 1168952139 in [fast mode](fast.txt) and 1168952140 in [signed mode](signed.txt). The [audit](audit.py) checks [1,227,408 address projections and 114,318 physical cells](audit.txt). The [price review](review.py) checks [26,367 prices over 51 distinct clipped tests](review.txt) by direct integration.

After reproducing the support table, use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [the fourteen-label theorem](../supportX60V/README.md), the [replay](replay.py) checks [246 comparisons and 36,421 regional tests per mode](check.txt) with multiplicity. It starts at the location of 198 and ends with the twenty-row bound, including [the location of 336](../half336X/README.md). The optional full run reconstructs the signed support table first, then compares each transcript byte for byte in a separate process. It requires the [external inputs and compiled evaluators](../grouped40V/README.md#verification).

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
