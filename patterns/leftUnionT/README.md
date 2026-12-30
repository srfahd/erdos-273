# The two classes at 11 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, witness sets `023` and `0123`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42.

**The residues of 198 and 396 agree modulo 9 and differ modulo 11.**

## Proof

By [the comparison at 240](../finish240T/README.md), 270 lies in region 0. Both [198](../left198T/README.md) and [396](../moreLeftT/README.md) have private points in region 1. Suppose their thirds of region 1 are disjoint.

Use [the comparison locating 336](../left336T/README.md#disjoint-thirds), now requiring **both** [462](../left462T/README.md) and [336](../left336T/README.md) to have transformed residue 4 modulo 6. In region 0 put 270 on ninth zero. In region 1 put 126 on third zero. The first three characters of each tag give the following data.

* Take the quarter $r=0,1,3$ of 88 up to interchanging quarters 0 and 2. Use transformed residue $2r$ modulo 8 and count 88 at 11 there.
* Use `D` or `F` according as 270 has [the digit of 40 or 100](../left60T/README.md). In `D` on quarter 1 of its ninth the effective length in thousandths drops from 1048 to 888 by using the duplicated row for the lift of 150. In `F` on quarter 3 of its ninth the length drops from 888 to 848 by dropping the covered lift of 100. Keep the singleton savings, mixed prefixes and [other grid choices](../left462T/README.md#proof) of the earlier comparison.
* Take the half $h=0,1$ of 396. Prescribe residue $2h$ modulo 4 and [combine the two disjoint thirds](../union198T/README.md#combining-disjoint-ternary-supports) on tests in region 1 contained in that half. Here the discount at 5 in region 1 is independent of the ternary row. The two parts of the outer strip have the same discount. This use of the union calculation does not assume the conclusion for the opposite region of 270.

For $r=3$ except in `3F0` put 112 on eighth 0, prescribing transformed residue zero modulo 16. This uses the free interchange of quarters 0 and 2 and the free interchange of their children. Otherwise require only [its half](../low112T/README.md). Count 112 at 7 only when its eighth is specified. Stop counting compulsory singletons at 7 at four. Keep the region and parity restrictions of [the earlier comparison](../left462T/README.md#proof), including the exclusions of 6 and 4 modulo 12 at 180.

### Refining quarter 3 of 88 with 396 on the odd half

Only for $(r,h)=(3,1)$ append the thirds of 198 and 396 in region 1. Exchanging the two thirds other than that of 126 gives the three ordered pairs `01`, `10` and `12`. Count each column at 11 on its physical support. Take the [usual extrema](../left198T/README.md#proof) over the ninths of 378. No additional physical count in region 1 varies inside a third.

On these refined tags [omit 70 on quarter 3 of region 0](../opp336T/README.md#removing-one-trace). This uses the digit of 60 and leaves the original 70 available for reassignment on quarter 1. In the mixed calculation every region 0 test in these tags is contained in one half. The tests used in fact retain 70 throughout or omit it throughout. No deletion in region 1 is made.

This suffices for `D`. For `F` we refine by 180. By [privacy and the first half restriction](../left180T/README.md) and [the opposite half restriction](../leftOpp180T/README.md), 180 is even in original coordinates, in region 0 on the half of 28, or in region 1 on the opposite half. The remaining odd progression is covered by 6, so transformed residues 2 and 8 modulo 12 are impossible.

1. Append `R` for region 1, using transformed address 10 modulo 12. Do not count 180 physically in this case.
2. Otherwise append the eighth of [336 on the half of 28](../opp336T/README.md). The possible representatives are 0 and 4 in the quarter of 112 and 2 in the other even quarter. Use twice this eighth modulo 16 and count 336 at 7 there in region 1 with the same cut at four.
3. After the eighth, append `E` for even 180, prescribing just transformed odd parity. For 180 in region 0 prescribe transformed residue zero modulo 12. Append `00` if its third contains the ninth of 270 and `01` otherwise. The two other thirds can be interchanged independently of the positions in region 1.

Only in the last two tags per eighth, `00` and `01`, add 200 to the length at 5 on the even half of the specified third in region 0. This is disjoint from the two lift replacements. Where this length becomes 848 on the even half, there is at least one compulsory column at 7 from 28. Use [the ordinary capped comparison](../halves02/README.md#one-pair-and-additional-marks) there without any refinement of the pure coefficient. On the odd half keep [the selected mass and zero measure calculations](../opp336T/README.md#removing-one-trace).

All 43 margins are positive. Thus the thirds coincide. Agreement modulo 11 as well would imply containment of the class at 396 in the class at 198, contradicting privacy.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 4,366 regional tests, 907 grouped. The minimum in units of $10^{-15}$ occurs in `3F1124E` and equals 814463427 in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 7,680 assignments with the third of 126 fixed and the two thirds distinct. It checks 1,353,296 projected residues, physical and rank profiles and the prices. In 98 direct checks of the split ternary strip, 50,124 increments agree exactly with a single rounding and 542 are rounded up by one additional unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
