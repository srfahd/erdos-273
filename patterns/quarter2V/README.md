# Eliminating the missing even quarter at 88

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**When 270 lies in $R_0$, the residue of 88 is the residue of 40 plus 4 modulo 8.**

## Proof

Use [the placement of 180](../cross180V/README.md#conditional-theorem) and [the first two quarter exclusions](../low88V/README.md#conditional-theorem). Only `012-3`, `013-2` and `013-3` can remain. Suppose `013-2` occurs, so that the missing quarter and the quarter of 88 are both 2. In transformed addresses impose residue 4 modulo 8 at 88 and retain all other mixed restrictions of [the preceding comparison](../low88V/README.md#positions).

Take the same suffixes as for `013-0`. Put 270 on ninth 0 in $R_0$ and use the two digit cases `D` and `F` and thirds 0 and 1 of 180. Put 126 on third 0 in $R_1$ and write $r,s$ for the thirds of 198 and 396 respectively. The final three characters of each tag give the following alternatives.

| Suffix | Eighth of 112 | Half of 396 | Relation |
|---|---|---:|---|
| `80C` | Unspecified | 0 | All of $0,r,s$ distinct |
| `80H` | Unspecified | 0 | At least two of $0,r,s$ equal |
| `81B` | Unspecified | 1 | $r=s$ |
| `01C`, `21C` | 0 or 2 | 1 | All of $0,r,s$ distinct |
| `01D`, `21D` | 0 or 2 | 1 | $r\ne s$ and one zero |

The two eighths inside each quarter remain interchangeable. The use of a common permutation on all positions when normalizing the missing even quarter brings the quarter of 88 to 2 as well. The remaining choices in the table are exhaustive.

Use [the same physical bounds](../low88V/README.md#physical-bounds) with 88 counted on quarter 2. This changes the 11 count in both regions. In the missing quarter there is no nominal contribution of 150 and no saving for 150 on the ninth of 270. Take the extrema over ternary positions after the same simultaneous normalization of 126, 198, 396 and 378. Use [the weighted test in region 3](../fifth180V/weighted3.md) alongside the ordinary test. The 28 positive bounds exclude `013-2`. Quarter 3 in either surviving domain gives exactly the asserted residue relation.

## Verification

The [verifier](check.py) uses [seven lists of weights](weights.gz), one per suffix, in 3,336 regional tests including 716 grouped tests. The minimum occurs in `013-2-D080C` and is 1,445,634,946 [fast](fast.txt) and 1,445,634,947 [signed](signed.txt) in units of $10^{-15}$. The [audit](audit.py) checks the addresses, the coverage of the positions, the physical counts, rank sorting and prices. See [the audit transcript](audit.txt).

An [independent check](events.py) verifies [the physical counts and 712 patterns of marks](events.txt). A [direct reconstruction](direct.py) of the weighted areas checks [10,300 individual prices](direct.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B events.py | diff -u events.txt -
python3 -B direct.py "$NOTE25" --signed | diff -u direct.txt -
~~~
