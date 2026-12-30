# Exclusion of the witness sets 023 and 0123 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the twelve pairs](../trim88/README.md#conditional-theorem) with word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42.

**The [grid witness sets](../joint023/README.md#theorem-for-the-specified-witness-sets) cannot be $A=\lbrace0,2,3\rbrace$ and $B=\lbrace0,1,2,3\rbrace$.**

## Proof

Assume these two sets occur. The [five distinct digits](../other100T/README.md) at 10, 30, 40, 60 and 100 exhaust the residues modulo 5. Refer to a digit by the corresponding modulus.

By [the comparison at 270](../finish240T/README.md), 270 lies in region 0. By [the location of 240](../region240T/README.md), 240 lies in this region on the half of 28. Its private point excludes the digits of 10 and 30. By [the two digits of 150 and 270](../double100T/README.md) and [the digit of 240 when 270 has the digit of 40](../meet240T/README.md), the following four cases are exhaustive.

| Case | Digit of 150 | Digit of 270 | Digit of 240 |
| --- | ---: | ---: | ---: |
| `D` | 40 | 100 | 40 |
| `F` | 40 | 100 | 100 |
| `G` | 40 | 100 | 60 |
| `H` | 100 | 40 | 60 |

### Positions

Use [the comparison after locating 240](../double100T/README.md#positions-and-simultaneous-reductions). Normalize 240 to eighth zero of region 0 by exchanging even quarters and their children. In region 0 normalize the ninth of 270 to zero. Independently put 126 on third zero and [378 on ninth zero](../left126T/README.md) in region 1. Keep 462 in region 1 and 336 on the half of 28 in that region. At 180 exclude transformed residues 4 and 6 modulo 12. None of 180, 336 and 462 adds a physical count here. Keep all four binary discount bands.

Read the eight characters in each [tag](check.py) as follows.

1. The quarter $r=0,1,2,3$ of 88. Prescribe transformed residue $2r$ modulo 8 and count its column at 11 in that quarter.
2. The digit case in the table.
3. The half $h=0,1$ of 396. Prescribe residue $2h$ modulo 4 and count 396 at 11 in its half of the third below. The symbol `9` leaves the half free and omits that count.
4. The [common third](../leftUnionT/README.md) of 198 and 396 in region 1, normalized to 0 or 1 up to exchanging the two thirds other than that of 126. Count 198 at 11 in that third. The mixed prices retain just the region for both ternary positions.
5. The eighth $i=0,2,4$ of 112 after exchanging children of quarter 2 if needed. Require residue $2i$ modulo 16 and count 112 at 7 there. The symbol `8` keeps only the half of 28 and omits this count. Stop at four compulsory individual columns at 7.
6. The quarter $w=0,2$ of 280. Require transformed residue $2w$ modulo 8 and mark 280 at 7 in this quarter of **both** regions. The symbol `9` keeps only the half of 28 with no mark.
7. The region of 420.
8. The half of 420. The possible pairs are [`00`, `10` and `11`](../half420T/README.md). In these tags prescribe the position and mark 420 at 7 there. The pair `92` keeps only the parity of 420 with no mark.

Both even quarters can matter because of the eighth fixed at 240. The other half contains quarter 1 of 40 and quarter 3. The [audit](audit.py) transports all these positions together and checks that every placement belongs to exactly one tag.

### Changes in region 0

Write $X$ for eighth zero of 240 and $Y$ for ninth zero of 270 in region 0. Count 200 thousandths each on $X$ and $Y$ in the nominal length at 5. Keep the nominal support of 150 on quarters 0, 2 and 3. Use the following full-list savings with the original digits.

* In `D`, `F` and `G` the lift of 150 on quarter 1 is covered by 40. Omit it without any reassignment. On quarter 3 of $Y$ drop the lift of 100 covered by 270, reducing the nominal length from 888 to 848.
* Additionally in `D`, on all of $X$ drop the lift of 150 covered by 240. This reduces 648 to 608 outside $Y$ and 848 to 808 inside $Y$.
* Additionally in `F`, 240 and 270 occupy the same row on $X\cap Y$. Drop one copy, reducing 848 to 648.
* In `H` on quarter 1 of $Y$, 40 covers 270. Replace this duplicate row by the original lift of 150, [reducing 1048 to 888](../left180T/README.md#two-disjoint-sets-of-fibres). In `H` elsewhere on quarter 1 use the [failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150.

By [the digit of 70](../digit70T/README.md) the row at 60 covers 70 on quarter 3 in region 0. The same holds on quarter 1 in `D`, `F` and `G` since the original digits are retained. In `G` and `H` the row of 240 also covers 70 on $X$. Omit 70 in precisely these places. Keep its original support in region 1. These deletions require no change to 280 or 420, even on a fibre where one of them is also covered by a row.

Use the [binary support calculation](../omit240T/README.md#binary-support-of-70). On a region 0 test contained in a half, retain the exact fraction of 70 remaining after the omissions. This gives depth three when half of the odd half remains and depth four when half of quarter zero remains. For three quarters of the even half use the average of depths two and three, rounding upward. A test missing 70 moves it last and sets its price to zero. All other tests use full price for 70, an upper bound even on a whole-region test since this retains all possible contributions from 70.

### Common digit and physical bounds

Use the [common digit of 70, 210 and 280](../join280T/README.md). By [the two positions of 420](../join420T/README.md), 420 also has this digit in `00` and `11`. On each regional test select the following group.

* Start with 70, adding 210 in region 1. In region 0 use no group on tests meeting the omitted trace of 70.
* Append 420 when the test lies entirely in its prescribed support in `00` or `11`. Append 280 when the test lies entirely in its specified quarter.
* Keep the longest initial segment of length $g$ with $g\gamma_7/7\le1$. Use ordinary prices when fewer than two labels remain.

Every resulting group has at most three members. Use [the common-digit prices](../columns280T/README.md). In the [physical comparison](../events280T/README.md) mark 70 where retained, 210 in region 1 and 280 and 420 at the positions specified above. Stop when marks and compulsory individual columns at 7 together reach six, retaining grouped marks first. Keep 330 as a mark at 11 in region 1. Even if the original digit has zero selected mass, its event can be [enlarged](../q0180/enlargement.md) to its assigned capacity or the entire selected measure, whichever is smaller.

Apply the [convex singleton correction](../left60T/README.md#the-two-quarters-of-the-duplicated-row) for the changes in length. Retain the nominal mixed prices on prefixes and recompute the physical coefficients and intersection savings at the effective length. For effective length $u>800$ use [the selected mass rule](../third240T/README.md#simultaneous-savings-on-the-same-fibre). Indeed these fibres are in region 0, have at most one mark at 7 and none at 11. When $u=1048$ keep the excess of 48 and set the high and pure coefficients to zero. For $800<u<1000$ multiply the pure coefficient by $(1000-u)/200$.

All 99 margins are positive. This excludes the four rows of the table and proves the assertion.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 10,175 regional tests including 2,385 grouped tests. The smallest final floor in units of $10^{-15}$ occurs in `2F110092` and is 85599424 in [fast](fast.txt) and 85599425 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 82,944 tuples with the ninth of 270 already fixed in region 0, checks 3,115,728 projected residues and recomputes physical and rank profiles and grouped and averaged prices. For the 41 distinct requests averaging depths two and three it directly integrates the split binary strip. Of the 21,197 increments, 21,088 agree with a single rounding and 109 are rounded upward by one additional unit. The reported reduced margins use only the singleton correction as mixed credit. The proof uses the full margins.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
