# Distinguishing the two digits of 70 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**88 cannot share the quarter of 40. If 88 shares the half of 28, then 70 agrees with 270 modulo 5 and 100 agrees with 150 modulo 5.** The last two classes have different lifts modulo 25 by [the first witness on quarter 1](../allLeft/README.md).

## Proof

Use [the common digit of 40 and 60](../avoid270W/README.md#the-common-digit-of-40-and-60) and [the separation of 150 and 270](../lift270W/README.md). Write $G,J$ for the distinct digits at 5 of 150 and 270 respectively. The digit of each of 70 and 100 belongs to $\lbrace G,J\rbrace$.

Use [the normalized positions and four initial comparisons](../support101W/README.md#the-seven-comparisons) without marking the eighth of 336. In particular 600 remains unrestricted. Write $q,i$ for the quarter of 88 and the eighth of 112 in those coordinates, with 40 on quarter 1 and 28 on the half $H$ of even quarters. The opposite half $K$ contains 100. Put 270 on ninth 0 of $R_0$. As in [the placement of 240](../finish240W/README.md#proof), we can reduce the support of 70 in $R_0$ in two ways. The comparisons here leave the positions of 240 and 352 free in their original domains.

* In `F00,F02,F10` the digit of 70 is $G$. On all of $R_0$ omit the lift covered by 150 from the event of 70. Its width in the high and pure bounds is at most $4v/5$ for $v=200/(1000-d)$ with cap $d$ at 5 in thousandths. In the mixed calculation use [the two exponents at 5](../n5V/README.md#a-fractional-charge-at-5) with weights $3/4,1/4$. There is no singleton credit.
* In `T10` the digit of 70 is $J$. On ninth 0 of $R_0$ omit the event for 70 since 270 covers it. In the high and pure bounds its width is now zero there and bounded by $v$ elsewhere. In the mixed calculation its compressed height on the ternary axis is $8/27$. Between heights $1/9$ and $1/3$ the other active labels do not change. By [interpolation](../third70X/README.md#interpolation-on-the-ternary-axis), take ternary exponents one and two for 70 with weights $5/6,1/6$ in the same order. No singleton credit enters.
* In `C00,C02` both 70 and 100 use $J$. Make the same changes as in T. In addition, on the intersection of ninth 0 with $K$, the class at 270 covers 100. Subtract 40 thousandths from the individual length at 5 there and apply [the singleton credit](../avoid270W/README.md#the-ninth-of-270) $40/(1000-d)$ before compression, since the retained length is at least $448\ge d$. The omitted parts of 70 and 100 can overlap. Both are contained in the retained class at 270. No charge for 270 itself is removed.

Keep the upper mass at 5 based on the retained individual length truncated at 800 in the high and pure bounds. Keep the two-digit union in $R_1$ unchanged. All six margins are positive. Thus `10` is impossible, and in `00,02` only the digit $J$ at 70 and $G$ at 100 remain. The pair `30` is untouched.

## Verification

The [verifier](check.py) uses [four lists](weights.gz) and one [previous list](../support101W/weights.gz) twice. The 885 regional tests in each mode give minimum floors in units of $10^{-15}$ of 2175988759 in [fast mode](fast.txt) and 2175988762 in [signed mode](signed.txt), at `F02`. The [audit](audit.py) checks [188,832 address projections, 17,190 physical cells and 774 endpoints](audit.txt). Direct integration verifies [53,251 prices](review.txt) for [F](review.py) and [66,176 prices](split.txt) with the [explicit cut at height 8/27](split.py) in T and C.

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for name in review split
do
    python3 -B "$name.py" "$NOTE25" "$UPDATE" --signed | diff -u "$name.txt" -
done
~~~
