# Excluding 270 and 420 together in the progression of 30 for quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 352](../third352DV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111` with 88 in quarter 3 and 112 on eighth 0. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Let $H$ be the half of 28 and $K$ the half of 60.

**If 396 is on $K$ and 270 lies in $R_0$, then 420 must lie in $R_1$.**

## Positions and digits

Suppose 420 lies in $R_0$. It must lie on $H$ by [the half theorem](../quarter420DV/README.md). By [the location of 352 and the two pairs in the progression of 42](../third352DV/README.md#positions), we have tags `3DL01011` or `3FL01011`. In particular 180 lies in $R_0$ on $H$, 240 in $R_0$, 336 in $R_1$ on $H$, 352 in quarter 3 and 400 on the large parity. Use $x=2t$ on that parity and $x\equiv z+3j\bmod27$ in $R_z$. The ninth of 270 is $j=0$.

Write $D,S,F$ for the respective digits modulo 5 of 40, 60 and 100. By [the witness in the quarter of 40](../locate270T/quarter.md) the five digits of 10, 30, 40, 60 and 100 are distinct and 150 shares the digit of 100. Each class among [180](../inside180Q/README.md#position-of-180), [240](../right240X/README.md) and [270](../tripleDV/README.md#the-688-positions) has a private point. It cannot have the digit of 10 or 30 inside $R_0$, so these three choices suffice. The second letter in the tag is D when 270 has digit $D$ or $S$, and F when it has digit $F$.

Append a seven-character suffix `pirfedw`. With 9 for an unspecified position within the known domain, its numerical fields are as follows.

| Field | Position |
|---|---|
| $p$ | Quarter of 280 on $H$ |
| $i$ | Eighth of 336 |
| $r$ | Sixteenth of 352 |
| $f$ | Eighth of 400 |
| $e$ | Eighth of 240 |
| $w$ | Location of 420, using 0 for $R_0\cap H$, 1 for $R_1\cap H$ and 2 for $R_1\cap K$ |

Here $p=9$, $r=3$ and $w=0$ throughout. Setting $r=3$ uses sibling exchanges inside quarter 3. Sibling eighths 1 and 5, or 2 and 6, remain interchangeable. Carry all descendants along. The exchanges preserve the eighth of 112, all prescribed quarters and the ternary positions.

## Counts in the progression of 30

Use [the comparison with 180](../right240Q/README.md#physical-counts-and-prices). Choose two ninths in its third distinct from ninth 0. Mark its individual length at 5 on $H$ on these two ninths. All new rules below either act on them as a pair, act on the exceptional ninth 0, or treat all ninths alike. Hence the same row histogram argument gives representatives $j=3,6$ for the selected pair, with no restriction on the actual third of 180.

Keep [the ordinary counts and clipping on quarter 1](../small280V/README.md) unless specified. The character $d$ determines the following changes. Lengths at 5 are given in thousandths. When a length is deleted because another class covers it, retain its full mixed price and use the [singleton credit](../leftCommon40V/README.md#lengths-in-the-progression-of-30) once. For effective length $a$, total deletion $s$ and cap $d_5/1000$ it equals

```math
\frac{(a+s-d_5)_+-(\min(a,1000)-d_5)_+}{1000-d_5}.
```

* `A` applies to 270 with digit $S$. On its ninth in $K$ delete its 200 since 60 covers it. This includes the ordinary deletion on quarter 1.
* `U` leaves 240 unmarked and keeps the ordinary individual counts.
* `K` prescribes 240 on an eighth of quarter 3. Use the clipped comparison below.
* All remaining characters prescribe 240 on an eighth of $H$. Add its 200 on that eighth, then apply the corresponding rule in the table. The conditions listed in the middle column concern digits modulo 5.

| $d$ | Conditions | Additional change in $R_0$ |
|---|---|---|
| `D` | $240,270$ both use $D$ | Delete 270 on the eighth of 240 in ninth 0. |
| `F` | 240 uses $F$ | Delete 40 on the eighth of 240 for the overlap with 150. |
| `S` | 240 uses $S$ | Omit 70 on this eighth. |
| `E` | 270 uses $F$, 240 and 180 use $D$ | Delete 180 on the eighth of 240 in the two selected ninths. |
| `G` | 270 and 180 use $F$, 240 uses $D$ | Delete 150 on $H$ in the two selected ninths. |
| `T` | 270 uses $F$, 240 uses $D$, 180 uses $S$ | Omit 70 on $H$ in the two selected ninths. |

In `F` when 270 already has digit $F$ on ninth 0, the base comparison already deletes the 40 of 150 there on $H$. At the intersection the classes at 240 and 270 coincide on the digit, so one can instead delete a further 40 out of the repeated 200. The total deletion there is 80. The comparison may retain any excess individual length by enlargement.

## Two reductions at 70

As usual 70 is omitted on $K$ since its digit is $S$. In `S` apply [the eighth deletion](../cut70X/README.md#the-reduced-support). Transporting the eighth of 240 to $e$ leaves 70 on the other three eighths of $H$. In the whole test or on $H$ interpolate equally between binary depths 2 and 3. On the quarter containing $e$ use depth 4. On eighth $e$ itself put 70 last with zero price.

In `T` the remaining support on the binary and ternary coordinates lies in $H$ crossed with seven ninths of $R_0$. In a test meeting $H$ use the width of its intersection with $H$ and height $7/27$ in full-period units. Apply [the interpolation on the ternary axis](../third70X/README.md#interpolation-on-the-ternary-axis), now with weights $2/3,1/3$ at heights $1/3,1/9$ respectively. Indeed the other compressed supports are constant between those heights, and the rank-zero discount at 5 acts only on labels prime to 5. The same price order is used at both endpoints. These omissions also remove the corresponding physical mark of 70.

## Clipping on an eighth of quarter 3

In `K` add 200 for 240 on its entire eighth. The nominal length there is 888 before 270. On ninth 0 use nominal length 1088 and choose zero mass, taking **only** the excess credit $88/(1000-d_5)$. This is valid even for coincident digits by [the clipping lemma and its application to trial F](../roofFV/README.md#application-to-trial-f). The singleton loss with multiplicity pays for the whole unit of lost mass. No other deletion credit is used there. This rule gives the physical counts also on tests crossing this eighth.

Only for a test contained in that eighth replace 40 by 240 in [the clipped prefix](../small280V/README.md#clipping-on-quarter-1-of-region-0). Thus the prefix is $10,30,240,60,100,150,250,270$. All except 270 are present throughout the test. The selected width is bounded by $112/(1000-d_5)$, the same as on quarter 1. Use the same two endpoint prices with weights $9/20,11/20$ and the same rank-one saving in the high coefficient. The pure terms keep their physical bounds.

## High, pure and mixed terms

Use [the comparison for the other quarter](../close02Q/README.md#physical-counts-and-prices) with the actual quarter, eighth and sixteenth positions here. In particular use the extra mark of 420 at 7 on $H$ in $R_0$. For clarity the common verifier also permits 280 to be marked on a prescribed quarter in both regions, and permits 420 to be placed on either half in $R_1$, marking it only there. These additional event marks change the high and pure terms only.

On $H$ in $R_0$ let $N$ count the retained event of 70 and the active additional marks. Use $a'=\min(a,800)$ in the physical bounds on this half. This weaker individual length gives the ordinary upper bound $U=1-H_5(a'/1000)\ge v_5$ on the selected mass. The singleton credit still uses the actual deletion. If 70 is omitted, the remaining events start with width $W_1$. For the individual count $b$ at 7 we have $b\le2$ and $b+N\le5$. With the notation of [the additional mark bound](../markRightFV/README.md#additional-marks-at-7-and-11), use

```math
J=(B_1-B_0)\sum_{j=1}^N W_j.
```

All events here are single targets. Convexity at the indicated counts and the enlarged event bounds give this simultaneous correction, even when two digits agree. The proof uses only $U\ge v_5$ for this range of lengths. In particular the pure coefficient is $((1-H_5)(1-B_0)-J)_+(1-C_0)$. For the high coefficient the correction acts at zero ranks of 5 and 7, with the usual normalization, before multiplication by the factor for 11.

In $R_1$ keep the ordinary pair 70 and 210, the mark of 330, the rectangle at 462 and the mixed intersection saving. When specified, mark 336 at 7 on its eighth, capping the individual count at five, and 400 at 5 on its eighth for 40 thousandths. Mark 352 at 11 in both progressions on the specified sixteenth with price address $x\equiv 2r\bmod16$. Use the individual counts for the intersection saving and omit 336 and 352 from [the 296 additional deductions](../all296DV/README.md) whenever individually marked. All corresponding mixed prices remain in force.

## The 68 comparisons

The table gives the four variable fields in the order $i,f,e,d$. When a field is left free by 9, keep its known price domain but do not use a physical mark for that field.

| Group | $i$ | $f$ | $e$ | $d$ | Count per group |
|---|---|---|---|---|---:|
| D and F | 9 | 9 | 1 | U | 1 |
| D and F | 0, 2, 4 | 9 | 3 | K | 3 |
| D and F | 0 | 9 | 7 | K | 1 |
| D and F | 2, 4 | 0, 1, 2, 3, 4, 6, 7 | 7 | K | 14 |
| D and F | 9 | 9 | 0, 2, 4 | F, S | 6 |
| D only | 9 | 9 | 9 | A | 1 |
| D only | 9 | 9 | 0 | D | 1 |
| D only | 0, 4 | 9 | 2, 4 | D | 4 |
| D only | 2 | 9 | 2, 4, 6 | D | 3 |
| F only | 9 | 9 | 0, 2, 4 | E, G, T | 9 |

For example, after reducing $i$ to 0, 2 or 4, if $i=2$ retain both 2 and 6 for $e$. If $i=0,4$ the sibling exchange still reduces 6 to 2. A prescribed eighth 7 of 240 is retained separately from 3 since 352 has already been put on sixteenth 3. All margins are positive. Thus 420 lies in $R_1$ by [the location theorem](../even420V/README.md).

## Verification

The [verifier](check.py) uses [25 integer lists](weights.gz) and recomputes 10,287 regional tests per mode. Normalize the base, credit and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The minimum floor at `3DL0101194317K0` is 510535840 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [55,296 placements, 204 choices of thirds, 2,140,096 addresses and 110,124 physical cells](audit.txt) as well as the interval deductions. The [price review](review.py) checks [13,959 clipped prices](review.txt) by direct integration and checks the support of 70 in every test of $R_0$. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
