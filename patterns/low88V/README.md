# Two remaining quarter choices for 88 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111` in `0100100`, the class at 150 lies in the progression $R_0$ of 30 and the class at 210 lies in the progression $R_1$ of 42 modulo 6. Suppose **270 lies in $R_0$**.

**The quarter of 88 is either the missing quarter of the first witness set $A$ or quarter 3.** Quarter 3 is the quarter on the half of 40 distinct from the quarter of 40. In the [seven representative domains](../batch111/README.md#seven-domains) only `012-3`, `013-2` and `013-3` remain possible.

## Proof

By [the location of 180](../cross180V/README.md#conditional-theorem), 180 lies in $R_0$ on the half of 28. We exclude the four domains `012-0`, `012-1`, `013-0` and `013-1`. In each, use the mixed restrictions of that theorem with transformed residue 0 modulo 12 at 180. The quarter $q$ of 88 is the second field of each tag.

### Positions

In region 0 put 270 in ninth zero and 180 in third $h=0,1$. Use the [two digit cases](../low600V/README.md#physical-comparison) of 270. In `D` its digit at 5 is one of the four distinct digits of 10, 30, 40 and 60. In `F` it is the remaining digit, shared with 100 and 150. The last field of each tag begins with the letter and $h$.

Follow these two characters by a suffix $eik$. A value $e=0,2$ specifies the binary eighth of 112 and imposes transformed residue $2e$ modulo 16. The value 8 keeps only the half restriction. The eighths inside each quarter are interchangeable together with their descendants, since 112 is the only prescribed eighth. Thus 0 and 2 suffice on the half of 28. A value $i=0,1$ specifies the half of 396 and imposes transformed residue $4+6i$ modulo 12. The value 8 keeps only the region restriction.

In region 1 put 126 on third 0. Denote the thirds of 198 and 396 by $r,s$ respectively. Use exactly the following suffixes.

| Domain | Suffixes | Condition on $r,s$ |
|---|---|---|
| $q=1$ | `88A` | All, ignoring $s$ |
| $q=0$ | `80C` | $0,r,s$ all distinct |
| $q=0$ | `80H` | At least two of $0,r,s$ coincide |
| $q=0$ | `81B` | $r=s$ |
| $q=0$ | `01C`, `21C` | $0,r,s$ all distinct |
| `012-0` | `81D` | $r\ne s$, one zero |
| `013-0` | `01D`, `21D` | $r\ne s$, one zero |

These conditions exhaust the choices. In particular with $q=0$ the first two applicable rows treat half 0 of 396 and the remaining applicable rows treat half 1. The letter `D` at the end of a suffix concerns thirds, independently of the initial digit case.

### Physical bounds

Use [the comparison with 270 on ninth zero](../cross180V/README.md#proof), including the grouped marks at 7 where permitted, the intersection credit, [the adjustment for 462](../charge462V/README.md#reproduction) and [the weighted alternative in region 3](../fifth180V/weighted3.md). Both 180 and 270 miss the small regions. Keep the two changes on the ninth of 270. In `D` remove one repeated row on quarter 1. In `F` outside quarter 1 remove the lifts of 100 and 150 when present. Restore nominal mixed prefixes and take the same singleton credit on the complete list. In particular for a reduction by $u$ thousandths to length $a$ thousandths, at cap $d/1000$, the extra credit is
```math
\frac{(a+u-d)_+-(a-d)_+}{1000-d}.
```

Write $t$ for the binary eighth and $j$ for the ternary ninth. Make the following changes to the compulsory counts.

* The contribution of 180 at 5 in thousandths is now $200[z=0][t\text{ even}][j\equiv h\pmod3]$.
* When $e\ne8$, count 112 at 7 on eighth $e$ in both large regions. Cap the count at four as in [the physical profiles](../proper270T/README.md#physical-profiles).
* Always count 198 at 11 in region 1 on third $r$. When $i\ne8$, count 396 there on half $i$ and third $s$.

On the even eighths of region 0 the singleton count at 7 is positive. Use the ordinary capped discount and the [ordinary marked coefficients](../halves02/README.md#one-pair-and-additional-marks) there, also for $a=808,848$. The extra credit in these two cases simplifies to $u/(1000-d)$ since $d\le800$. On odd eighths use [the same reductions of the pure term and the zero measure](../low600V/README.md#physical-comparison) as before, since 180 does not meet these eighths.

In region 1 the count before marks is at most four at 7 and at most five at 11. The compulsory length at 5 is at most 448 thousandths. Both marks of 70 and 210 and the mark of 330 are retained. The hypotheses for the adjustment at 462 therefore hold by [the placement of 462](../leftPairV/README.md#conditional-theorem).

After fixing ninth zero in region 0, the other two thirds there are interchangeable. In region 1 take ninth $v=0,1,2$ of 378. These are representatives under permutation within thirds. Exchange the two nonzero thirds to make the first nonzero ternary digit among $v,r,s$ equal to 1 if there is such a digit, ignoring $s$ in `88A`. Take upper bounds for the high and pure terms and lower bounds for the credit separately over the resulting choices. They all give the same discount bands at 5. All sixty comparisons are positive, proving the assertion.

## Verification

The [verifier](check.py) uses [thirteen lists of integer weights](weights.gz). Each serves the four choices of the digit case and $h$, and the suffixes `80C` and `80H` share a list within each domain. Counting multiplicity, the 7,048 regional tests include 1,360 grouped tests. The minimum normalized lower bounds in units of $10^{-15}$ are 163,634,186 in [fast](fast.txt) and 163,634,187 in [signed](signed.txt) arithmetic, both in `013-0-D021C`.

The [audit](audit.py) checks the choices of suffix, projected addresses, ternary orbits, physical counts, coefficients at 462, rank profiles and mixed prices. See [the audit transcript](audit.txt). The [direct calculation](direct.py) reconstructs the areas of the two rectangles in region 3 and checks all 33,475 increments in the 65 distinct weighted tests against signed arithmetic. See [its transcript](direct.txt).

An [independent transport test](transport.py) checks [81,648 joint assignments](transport.txt) after permuting ninths within thirds and 44,928 physical cells.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B transport.py | diff -u transport.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -Bu direct.py "$NOTE25" --signed | diff -u direct.txt -
~~~
