# Locating 180 on the half of 28 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 198 and 462](../bothDV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 is in the progression $R_0$ of 30 modulo 6, 210 is in the progression $R_1$ of 42 and 250 has even residue or is absent.

**The class at 180 is in $R_0$ on the half $H$ of 28.** Its transformed address is 0 modulo 12.

## The alternatives

Use the [39 restrictions](../markSmall60V/support.txt), the [distinct eighths of 336 and 112](../same112DV/README.md) and [198 and 462 in the progression of 42](../bothDV/README.md). Exclude [`3FS0`](../end3FS0/README.md). For each of the eleven remaining tags for 88, 270 and 112, suppose the assertion fails. The starting table leaves addresses 4, 5, 10 and 11 modulo 12 at 180.

* In S take 5 and 11 together in all eleven tags.
* In R take 4 and 10 together for the eight tags of types B, C and F.
* In the three tags of type D separate the two halves of $R_1$ as H and K, with addresses 4 and 10 respectively. On each half take the third of 180 either equal to that of 126 or different.

In D the class at 270 is in $R_0$. Fix the third of 126 in $R_1$ at 0. The two other thirds can be exchanged along with their descendants. Transport 198 as well. The starting price restrictions in $R_1$ do not prescribe any digit beyond the first ternary digit. Thus thirds 0 and 1 suffice for 180 in H and K. The value 9 printed for S and R means there is no third specified.

## Comparisons

Use [the previous comparison](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) with the following choices. In $R_0$ retain the [original lengths and clipping](../markSmall60V/README.md) throughout. In both regions omit the optional physical marks for 280, 336 and 420. Their price restrictions remain. In $R_1$ keep the rectangle of 462, the grouped targets 70 and 210, and 330. Increase the count at 11 in the third of 198. Only in H and K add 200 thousandths to the individual length at 5 on the indicated half and third, using $180=4\cdot9\cdot5$. In these cells the total length at 5 is at most 440 thousandths. No additional singleton saving is needed.

For each of the three thirds of 198 compute the coefficients and mixed intersection saving before taking the envelope. As before the mixed bands agree, since 198 affects only the count at 11. Take componentwise maxima of the nonnegative high and pure coefficients and the minimum saving over the three choices. In particular this retains the possibility that 198 is on the third of 270 in C. Weight the singleton and mixed intersection credits separately, flooring each after division by the total test weight.

The 31 comparisons use [19 lists of integer weights](weights.gz). B and C share weights, as do the two choices of third within each of H and K. All 3,778 regional tests with multiplicity are evaluated for the stated geometry. In both [fast](fast.txt) and [signed](signed.txt) arithmetic the least final margin is **1730004101** in units of $10^{-15}$, at `0BS2` in S. Each alternative therefore violates a necessary inequality for a covering.

## Verification

The [audit](audit.py) reconstructs the [975,632 address checks and 176,436 cell checks](audit.txt) with multiplicity. It tests the exchange of thirds on the 153 applicable regional tests and checks the three concrete choices underlying every envelope.

After the preceding theorems use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --fast | diff -u audit.txt -
~~~
