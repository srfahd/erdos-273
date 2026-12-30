# Distinguishing the two digits after locating 240

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**The residues of 150 and 270 modulo 5 are those of 40 and 100 in some order.**

## Proof

By [the location of 270](../finish240T/README.md), it lies in region 0. Both [150 and 270](../left40T/README.md) take digits among 40 and 100, with at least one of them taking the digit of 100. Suppose they both take that digit. We denote this case by `C`.

### Positions and simultaneous reductions

Use [the position of 240](../region240T/README.md) to put it on eighth zero of region 0. We may exchange quarters 0 and 2, then children of the chosen quarter to do this. Afterward the two even quarters play different roles. We take all four quarters $r$ of 88. Use transformed address zero modulo 48 for 240 and $2r$ modulo 8 for 88.

Keep [the positions and physical comparison in case C](../third240T/README.md#simultaneous-savings-on-the-same-fibre) with the following specifications.

* Put 270 on ninth zero in region 0. In region 1 put [126 and 378](../left126T/README.md) on third zero and [198 and 396](../leftUnionT/README.md) on third $d=0$ or $1$. Write $h$ for the half of 396. Take ninth zero for 378. These choices transport the other recorded ternary addresses, including that of 180 when specified. No other physical count in region 1 distinguishes ninths inside a third.
* Count 88 at 11 in both regions, 198 on third $d$ and 396 on its part in half $h$ in region 1. Prescribe residue $2h$ modulo 4 in that region at 396. Keep [462 in region 1](../left462T/README.md) and [336 on the half of 28](../opp336T/README.md) in region 1 with no physical count. Leave 280 on the same half and prescribe only parity at 420. Use just 70 where retained, 210 in region 1 and 330 in region 1 as marks. No condition on the digits of 240, 280 or 420 at 5 is needed.
* Add 200 thousandths to the compulsory length at 5 on eighth zero of region 0 for 240. Count 180 only in the cases below. When an eighth of 112 is prescribed, use twice its index modulo 16 and count 112 at 7 there, stopping at four compulsory columns. Otherwise use only its half.

Omit 70 in quarter 3 of region 0 and keep it available in quarter 1 when using the first grid test to omit 150. Use the same mixed price and physical corrections as in case `C`. On the ninth of 270 the row of 270 covers the lift of 150 outside quarter 1 and also that of 100 in quarter 3. On the even half the possible changes in thousandths are 648 to 608, 848 to 808 and 1048 to 1008. The last occurs when 180 and 240 are both counted. In quarter 3 the change is 888 to 808. The nominal prices on mixed prefixes are unchanged. Add the singleton saving and any remaining excess as in [the convex comparison](../row270T/README.md#counting-the-duplicated-row-once).

For an effective length $u$ above 800 in region 0, use zero measure if $u\ge1000$. Otherwise the pure coefficient is multiplied by $(1000-u)/200$. Indeed there is no mark at 11, and there is at most one mark at 7. With cap $D/1000$ at 5 the available mass is at most $(1000-u)/(1000-D)$. The one enlarged event, when present, occupies the entire selected mass because its assigned width is $200/(1000-D)$. The improvement therefore applies also on the even half with one or more compulsory columns at 7.

### The partition

Read the six characters as $r$, `C`, $h$, $d$, the eighth of 112 and the position of 180. Use `8` for an unspecified eighth of 112. For 180, `9` means that only the [two](../left180T/README.md) [half exclusions](../leftOpp180T/README.md) are used, forbidding transformed residues 6 and 4 modulo 12. For the other choices use privacy of 180 to exclude the progression covered by 6.

| Last character | Position of 180 | Physical contribution |
|---|---|---|
| `0`, `1` | transformed residue 0 modulo 12 | on the even half of third 0 or 1 in region 0 |
| `3`, `4`, `5` | transformed residue 10 modulo 12 | on the odd half of third 0, 1 or 2 in region 1 |
| `7` | even in original coordinates | none |
| `9` | only the exclusions above | none |

Add 200 thousandths to the length at 5 on the indicated part. In region 0 the two thirds missing the ninth of 270 are interchangeable. In region 1 we explicitly keep all three choices, each giving length at most 648 there.

If $r=1$, $d=0$ or $(r,h)=(3,0)$ use suffix `89`. Otherwise if $(r,h)=(2,1)$ prescribe only the eighth of 112. In every remaining case prescribe the position of 180. Also prescribe the eighth of 112 if the last character is `1` or if it is `7` with $r=3$. The possible prescribed eighths are 0 and 4 in the quarter of 240 and 2 in the other even quarter after exchanging its children. The 48 positive margins give the contradiction.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 4,414 regional tests including 819 grouped tests. The smallest margin in units of $10^{-15}$ occurs in `3C0189` and equals 311622704 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 8,064 assignments before normalizing the recorded positions and checks 1,510,656 projected residues as well as the positions of 378, the physical corrections, sorted profiles and grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
