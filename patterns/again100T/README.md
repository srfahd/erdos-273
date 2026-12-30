# The digit of 270 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding two possible digits](../row270T/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `111`, the witness sets are `023` and `0123`, and 270 lies in the progression $R_1$ of 42.

**The residues of 270 and 30 agree modulo 5.**

## Proof

By [the two possible digits](../row270T/README.md), it suffices to exclude agreement of 270 with 100 modulo 5. Assume this agreement. The [first comparison](../same100T/README.md) already excludes quarter 1 of 88. Interchange quarters 0 and 2 as necessary to put 88 in quarter $r=0$ or $3$.

Use [the same mixed prices and placements](../same100T/README.md#proof) with this change of quarter and with the half $h=0,1$ of 396 prescribed. Thus the transformed addresses of 88 and 396 are respectively $2r$ modulo 8 and $2h$ modulo 4, with 396 in region 1. In that region put 126 in third zero. The [common third of 126 and 378](../union126T/README.md) puts 378 there as well. Write $d$ for the [common third of 198 and 396](../union198T/README.md). These are restrictions on the physical counts. Keep the two separate prices in each pair and leave their ternary coordinates within region 1 unrestricted in the mixed prices.

### Simultaneous positions

The first three digits of each tag are $r,h,[d\ne0]$. Write $i,p$ for the ninths of 270 and 378 in region 1. Thus $p$ is divisible by 3. In `000`, `001` and `311` use the following split.

| Letter | Position | Representatives $(i,p,d)$ |
|---|---|---|
| A | $3\mid i$ | $(0,0,[d\ne0])$ and $(0,3,[d\ne0])$ |
| B | $3\nmid i$ and $d\in\lbrace 0,i\bmod 3\rbrace$ | $(1,0,[d\ne0])$ |
| C | $3\nmid i$ and $d$ is neither 0 nor $i\bmod 3$ | $(1,0,2)$ |

Indeed we can permute the nonzero thirds and the three ninths within each third. These operations transport all positions together. For a tag without a letter take $(i,p)=(0,0),(0,3),(1,0)$ and every $d$ with the specified indicator. This also covers all possibilities.

In all cases beginning with `311`, 88 is in quarter 3. Hence we may exchange quarters 0 and 2 to put [280 in quarter 0](../half280T/README.md) without moving 88. Prescribe residue zero modulo 8 at 280 in these mixed prices.

The remaining split in `311A` concerns 180. It [has a private point](../low180T/README.md), so an odd address must be in region 0 or 1 since the other odd progression is covered by 6. Region 1 [would force the digit of 30 at 270](../digit180T/README.md), contrary to our assumption since [30 and 100 differ modulo 5](../other100T/README.md). In region 0, [180 must lie on the half of 28](../high180T/README.md). Therefore use the following two cases.

* `311AE` has 180 even, with transformed address odd.
* `311AR` has 180 in region 0 on the half of 28, with transformed residue zero modulo 12. Normalize its third to zero in that region, independently of region 1.

### Physical bounds

In region $z$ with binary eighth $q$ and ternary ninth $j$, start from the [lift comparison](../same100T/README.md#proof) with quarter $r$ at 88. In particular retain the omission of 150 in quarter 1 of region 0 and subtract $1/25$ from the singleton length at 5 when $z=1$, $j=i$ and $q$ is odd. On exactly those fibres the row of 270 contains the lift of 100. Keep the corresponding singleton credit and the original mixed prices on prefixes.

Use the following additions before sorting.

* Add $z[j\equiv d\pmod3](1+[q\equiv h\pmod2])$ to $11c$ for 198 and 396.
* In the `311` cases mark 280 on quarter 0 after 70 and, in region 1, 210. Stop at $6-7b$ marks, keeping the mixed price even for a dropped mark. The count $7b$ is at most four, so both 70 and 210 fit in region 1. Retain the mark for 330 there and [the joint comparison](../halves02/README.md#one-pair-and-additional-marks).
* In `311AR` add $200[z=0][q\text{ even}][3\mid j]$ to $1000a$ for 180.

As in [the simultaneous comparison at 280](../half280T/README.md#simultaneous-ninths), the bands at 5 are independent of the chosen representative. In region 1 only 270 distinguishes the ninths there. Region 0 uses its own fixed positions. For each test take separate maxima of the high and pure bounds and a minimum of the credit over the indicated representatives. All fourteen margins are positive. This excludes the digit of 100 and proves the claim.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,492 regional tests including 307 grouped tests. The smallest floor in units of $10^{-15}$ occurs in `001C`. It is 100545547 in [fast](fast.txt) and 100545548 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 1,944 placements after normalizing the third of 126, checks 440,608 projected residues, and compares the physical counts, ranks and credits against the full lists of positions for each tag.

Use [the same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
