# A private point of 280 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**There is a private point of 280 in $R_0$. Hence its digit modulo 5 is that of 150 or that of 270.**

## Proof

Use [the placement of 280](../half280W/README.md) with the same positions and coefficients. It puts 280 on the half $H$ of 28. Retain the two permitted addresses $x\equiv0,4\bmod8$ for 280 in the transformed coordinates $x=2t$. Suppose 280 has no private point in $R_0$. Omitting it there leaves every point covered. The physical counts for the high and pure bounds do not mark 280. For each mixed comparison on $R_0$ use the same order of the other labels and omit 280. Computationally we put 280 last and set its charge to zero, since moving it to the end and then dropping the last increment gives the telescoping sum for the shorter list. Keep the two ternary exponents of 70 with the same weights in the shorter list. All other regions use the original prices, including 280, and the same address for that label in the joint maximum.

This gives a positive margin, proving the first assertion. In $R_0$ on $H$, the classes of 10, 30 and 60 each cover their whole digit modulo 5. Thus a private point avoids all three. By [the distinct digits](../lift270W/README.md) and [the agreement of 60 and 40](../avoid270W/README.md#the-common-digit-of-40-and-60), the remaining digits are exactly those of 150 and 270.

## Verification

The [verifier](check.py) uses [one list](weights.gz) with 95 regional tests and margins 40227213063 in [fast mode](fast.txt) and 40227213067 in [signed mode](signed.txt), in units of $10^{-15}$. The [audit](audit.py) checks [16 placements, 31,472 projections, 2,232 cells and 256 endpoints](audit.txt). The [separate integration](split.py) omits 280 from the event lists and checks [10,340 prices](split.txt). Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
