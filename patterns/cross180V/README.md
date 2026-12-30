# Locating 180 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**The class at 180 lies in $R_0$ on the half of 28.** In the original coordinates,
```math
a_{180}\equiv a_{30}\pmod6,\qquad a_{180}\equiv a_{28}\pmod4.
```

## Proof

By [the oddness of 180](../fifth180V/README.md#conditional-theorem) only $R_0$ and $R_1$ are possible, and in $R_0$ the required half is already known. Suppose that 180 lies in $R_1$. By [the simultaneous exclusion](../closeBothV/README.md#conditional-theorem) and [the location of 270](../proper270T/README.md#conditional-theorem), the class at 270 must then lie in $R_0$.

Use the seven domains of the first witness set $A$ and the quarter of 88. In each, take the following four comparisons.

| Tag | Digit of 270 modulo 5 | Half of 180 |
|---|---|---|
| `D0` | One of the digits of 10, 30, 40 and 60 | That of 28 |
| `F0` | The digit of 100 and 150 | That of 28 |
| `D1` | One of the digits of 10, 30, 40 and 60 | That of 60 |
| `F1` | The digit of 100 and 150 | That of 60 |

The two digit choices cover all five digits by [the witness in quarter 1](../locate270T/quarter.md#existence-of-the-fibre). Apply [the same mixed restrictions as for the exterior comparison](../fifth180V/README.md#proof) with the following changes. At 270 impose transformed residue 0 modulo 6. At 180 impose transformed residue 4 or 10 modulo 12 according as its half $b$ is 0 or 1. At 112 keep only the half restriction in every domain. In particular 180 misses the small regions. Use [the additional weighted comparison in region 3](../fifth180V/weighted3.md) when indicated by the weights. Combine its charges with the ordinary regional charges at the same projected address before maximizing.

Use [the physical comparison at 600](../low600V/README.md#physical-comparison) with 270 on ninth 0 in region 0. No singleton at 112 is counted. On the ninth of 270 in `D`, delete a repeated row on quarter 1. In `F` on that ninth outside quarter 1, remove the lifts of 100 and 150 when present, crediting only 100 on missing quarter 3. Use the same singleton credit and restore the nominal mixed prefixes. Retain the same marked supports for 70, 210 and 330 and the same treatment of the missing quarter for 150.

Place 126 on third 0 in region 1. Write $h$ for the third of 180, $v$ for the ninth of 378 and $r$ for the third of 198. For binary eighth $t$ and ternary ninth $j$ in that region, add the following compulsory contributions.

* Add $200[t\bmod2=b][j\equiv h\pmod3]$ to the length at 5 in thousandths.
* In `D1` and `F1` add $[j\equiv r\pmod3]$ to the singleton count at 11.

Take $h=0,1$ and $v=0,1,2$. When using 198 take all three $r$. These choices suffice by exchanging the nonzero thirds and permuting the ninths inside each third, since no other physical data in region 1 distinguish the ninths of a third. The sorted discount bands at 5 are independent of these positions. As in [the simultaneous exclusion](../closeBothV/README.md#physical-counts), take separate maxima for the high and pure terms and minima for the credit in each test.

In region 1 use [the compulsory rectangle of 462](../charge462V/README.md#reproduction) with the same allocation. Both marks at 7 are retained, together with the mark of 330 at 11. The physical singleton count at 7 is at most four, the one at 11 is at most four and the length at 5 is at most 648 thousandths. [The required placement of 462](../leftPairV/README.md#conditional-theorem) holds with 270 in region 0.

All twenty-eight lower bounds are positive. This excludes 180 in $R_1$, proving the theorem.

## Verification

The [verifier](check.py) takes [seven earlier lists](../both180V/weights.gz) for half 0 and [seven new lists](weights.gz) for half 1. Each list serves both digit choices with prices recomputed separately. There are 2,708 regional tests with multiplicity, including 614 grouped tests. The smallest normalized lower bound is 591,237,293 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic, in `013-3-D1`.

The [audit](audit.py) checks the addresses, ternary orbits, physical counts, coefficients at 462, rank profiles, mixed support and grouped and averaged prices. See [the audit transcript](audit.txt). The [direct calculation](direct.py) independently reconstructs the two weighted rectangles in region 3. It compares all 28,325 increments of the 55 distinct weighted tests with signed arithmetic. See [its transcript](direct.txt).

An [additional check](events.py) verifies the transport to 336 representatives and compares the cap at 462 with the maximum over nine pairs of endpoints for [912 patterns of marks](events.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B events.py | diff -u events.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -Bu direct.py "$NOTE25" --signed | diff -u direct.txt -
~~~
