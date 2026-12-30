# A private point of 198 in the progression of 42 for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../place112V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42.

**The class at 198 occurs in $R_1$ and has a private point there. Its residue modulo 11 differs from those of 22 and 66.**

## Proof

Suppose 198 is absent or outside region 1. In case of absence assign a nominal exterior address. Use the same [seven domains and four comparisons per domain](../place112V/README.md#proof) with just two changed address restrictions in the mixed prices.

* By the [placement at 112](../place112V/README.md#conditional-theorem), the original residue there is odd. Take even transformed parity at 112.
* At 198 take any transformed residue other than 4 modulo 6. This includes both region 0 and the exterior.

Keep all other restrictions, including the prescribed region of 270 in each of D, F, B and C. Use the same physical comparison, with no compulsory count for 112 or 198. No information about 600 or about the digit of 70 beyond its agreement with 210 modulo 5 is needed.

All 28 comparisons are strict. Thus 198 lies in region 1. Deleting a redundant 198 there would preserve region 0, hence the proper first set, contradicting the same exclusion of absence. Since 22 and 66 divide 198, the common parity with 22 and the common region with 66 now force both stated inequalities at 11.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,908 regional tests, 573 grouped. The minimum floor in units of $10^{-15}$ occurs at `012-0-B` and is 4,978,663,657 [fast](fast.txt) and 4,978,663,658 [signed](signed.txt). The [audit](audit.py) checks the addresses and physical profiles, recomputes the sorted bounds for all nine positions of 378 after normalizing 270, and verifies the averaged and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
