# Locating the common digit of 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the simultaneous thirds comparison](../thirds023/README.md#scope). In particular we are in `0100100`, geometry `555T`, orientation `111`, witness sets `023` and `0123`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42.

**The classes at 60, 70 and 210 agree modulo 5. The class at 420 has a private point. The residues of 70 and 28 differ modulo 7.**

## Proof

Write $G$ for the [common digit](../allLeft/README.md) of 70 and 210 modulo 5. It differs from those of 10 and 30 by [privacy at 70](../both70/README.md) and from 40 by the [second witness in quarter 1](../liftR1/README.md#private-lifts-in-the-progression-of-42). The [five distinct digits](../other100T/README.md) leave only 60 and 100.

Suppose $G$ equals the digit of 100. By [exclusion of the opposite region](../finish240T/README.md) and [the two digits of 270](../left60T/README.md), 270 lies in region 0 with the digit of 40 or 100. Write `D` and `F` respectively. In `D` the [digit of 150](../left40T/README.md) must be that of 100, with two distinct lifts modulo 25 by [the first witnesses on both halves](../close13/README.md). In `F` we make no further assumption on 150.

### Positions and prices

Use [the placement of 112](../low112T/README.md#proof) with transformed residue zero modulo 4 at 112 and [280](../low280T/README.md). Exclude residues 6 and 4 modulo 12 at 180 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions. Normalize 270 to ninth zero of region 0 and 126 to third zero of region 1.

The digit after `D` or `F` is the quarter $r$ of 88. Interchanging quarters 0 and 2 gives $r=0,1,3$. Prescribe residue $2r$ modulo 8 at 88 and count it at 11 in that quarter. For `D0` and `D1` use only the half of 112. In `F00` and `F02` the last digit is the eighth of 112, up to exchanging children of a quarter. In the remaining cases the two even quarters are still interchangeable, so put 112 on eighth 0. For a specified eighth $v$ prescribe residue $2v$ modulo 16 at 112 and count it at 7 there, stopping at four compulsory columns as [before](../moreLeftT/README.md#physical-changes).

In tags starting with `F3` append the third of 198 in region 1, normalized to 0 or 1. Count its column at 11 on that third. When the third is 1 also append the half $h$ and third $p$ of 396, taking **all six** possibilities. Count the column of 396 there and prescribe transformed residue $2h$ modulo 4. In all mixed prices the ternary positions of 198 and 396 need only region 1, with one refinement below. Take the [usual extrema](../left198T/README.md#proof) over the possible ninths of 378.

For prefixes `F30` and `F3111` append the region and half of 420, using `00`, `10`, `11` by [the exclusion on the opposite half](../half420T/README.md). In these tags prescribe that region and half for its mixed price. Mark 420 at 7 there after 70 and, if present, 210, stopping at six compulsory and marked columns together. In all other tags use only parity at 420 with no extra mark.

In `F3112` the thirds of 198 and 396 are disjoint. In tests entirely within the odd half of region 1 use [the combined indicator on two thirds](../union198T/README.md#combining-disjoint-ternary-supports) for mixed prices. Only that local argument is used. Here the discount at 5 is constant across the ternary rows in region 1 since 270 lies in region 0. Use the same physical counts as before combining.

### Two reductions in region 0

Apply [the replacements on the ninth of 270](../left180T/README.md#two-disjoint-sets-of-fibres). In `D` on quarter 1 use the original digits and replace the duplicate row of 270 by the lift of 150. The nominal length in thousandths changes from 1048 to 888. In `F` on quarter 3 omit the lift of 100 covered by 270, reducing 888 to 848. Use the singleton correction for the difference, with the original prices on prefixes. Elsewhere in quarter 1 of region 0 omit 150 using the failing choices of the first grid test. For all effective lengths above 800 apply [the selected mass or zero measure bounds](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) with **no** shortening of events.

For effective lengths at most 800 use the [shortening of the first event](../share100T/README.md#shortening-the-first-event) with the following lower bounds on the number of forbidden lifts of $G$ modulo 25.

* In region 1 count one on the odd half and zero on the even half. Only shorten the event when 70 and 210 are grouped.
* In region 0 in `D` count one for 150 and one more on quarter 3 for 100. Both retain their original digits at these lengths.
* In region 0 in `F` count one on quarter 3 and zero on the even half, except on the ninth of 270 on the even half. There count four. Indeed the whole row of $G$ is already covered by 270 on these fibres. Thus even the enlarged event of capacity $\gamma_5/25$ suffices. No local reassignment occurs here.

All seventeen margins are positive. This excludes the digit of 100. Therefore $G$ equals the digit of 60. The [insertion argument at 420](../both70/README.md#consequence-at-420) gives its private point. Since 28 and 60 are on opposite halves, agreement of 70 and 28 modulo 7 would leave no private point of 70 in region 0.

## Verification

The [verifier](check.py) uses the [integer weights](weights.gz) on 1,757 regional tests, 361 grouped. The minimum in units of $10^{-15}$ occurs at `D3` and equals 312704479 in [fast](fast.txt) and 312704480 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 5,184 assignments before normalization and checks 535,024 projected residues. It recomputes 277 shortened profiles, checks the sorted bounds, integrates the mixed credit directly and compares the ten union prices with a separate strip calculation.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
