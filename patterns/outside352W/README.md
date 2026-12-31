# Locating 352 by removing two events on the same ninth

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the digit table](../chain101W/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The classes at 352, 88 and 240 all agree modulo 8.**

## The ten comparisons

[The support theorem](../support101W/README.md) ensures 352 is present. Use [the digit table](../chain101W/README.md) and its coordinates $x=2t$. Take 40 on quarter 1, and 88 and 240 on quarter 3. Suppose 352 lies outside quarter 3. Thus its price uses $x\not\equiv6\bmod8$. Keep 600 unrestricted. Put 112 on eighth 0 and 240 on eighth 3, using exchanges within the even half and within quarter 3. These exchanges carry all descendants. The remaining exchange of eighths 2 and 6 reduces the eighth of 336 to 0, 2 or 4. Retain both even quarters for 280 and the [positions of 198 and 396](../unionThree/README.md) in $R_1$.

Use $x\equiv z+3j\bmod27$ on $R_z$. Put 270 on ninth 0 in $R_0$. Independently put 126 on third 0 in $R_1$ and, by exchanging thirds 1 and 2, put 198 on third 0 or 1. The tags `kyhw` specify the eighth of 336, the third of 198, the half of 396 and the third of 396. Write 9 for an unspecified position and 0 for the half of 28.

| $k$ | $y$ | $h$ | $w$ |
|---|---|---|---|
| 9 | 9 | 0 | 9 |
| 0 | 9 | 1 | 9 |
| 2 or 4 | 0 | 1 | 9 |
| 2 or 4 | 1 | 1 | 0, 1 or 2 |

Use the [physical counts of the half comparison](../half280W/README.md) with 280 now on the half of 28. In $R_1$ add one individual condition at 7 on the specified eighth of 336, one at 11 on the specified third of 198 and one at 11 on the intersection of the half and specified third of 396. Omit a mark if its position is unspecified. The mixed prices retain the eighth of 336 when specified and the half of 396, forgetting its third and that of 198. There are at most five individual conditions each at 7 and 11 before [the enlarged union, 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes).

## A common cut and five increments

In $R_0$ on ninth 0, 270 covers both 70 and 280 wherever present, since their digits at 5 all agree. Omit both there. In the high and pure bounds retain the event for 70 elsewhere and use no event for 280. On ninth 0 when the individual length at 5 exceeds 800 thousandths use the [smaller pure coefficient](../narrow240W/README.md#region-0). In the mixed prices the two ternary supports compress to the **same height** $8/27$. Between heights $1/9$ and $1/3$ the other inputs are constant at any fixed binary rank. The [interpolation](../third70X/README.md#interpolation-on-the-ternary-axis) uses exponents one for both labels with weight $5/6$ and two for both with weight $1/6$, keeping their order. The indicator for 280 still requires its own binary depth. There is no change to their prices in $R_1$.

Use [the initial intersection saving](../fiveGainW/README.md#saving-on-the-comparison-intervals) with that notation. In $R_0$ put $T=0$ on ninth 0 and $T=v$ elsewhere. In $R_1$ put $T=\min(U,2v)$. Truncate the individual length at 5 to 800 thousandths for $U$. The following increments use the same [convexity and address rule](../fiveGainW/README.md#additional-labels-at-consistent-addresses).

* For 1050 use length $v/5$ at 5 and one condition at 7. Put $p=\min(T,v/5)$. Its extra saving is at least $C(0)(p(B(2)-B(1))+(v/5-p)(B(1)-B(0)))$.
* For 990 and 2970 use length $u=v$ at 5. For 4950 and 14850 use $u=v/5$. All four supply one condition at 11 with no suppression at 5. Each gives at least $B(0)u(C(z+1)-C(z))$.

The full binary and ternary parts of these five labels divide 864. Sum each increment at a consistent address over all tests, then maximize over the price addresses and absence as before. No increment uses 280. All ten margins are positive, proving the assertion.

## Verification

The [verifier](check.py) uses [four lists](weights.gz) and recomputes 1,379 regional tests per mode. The least floors in units of $10^{-15}$ are 50060559 in [fast mode](fast.txt) and 50060561 in [signed mode](signed.txt) at `4111`. The [audit](audit.py) checks [48,384 placements, 314,720 projections, 29,016 cells and 894 endpoints](audit.txt) as well as 5,504 subset inequalities and 1,500 address charges. The [separate integration](split.py) checks [70,312 mixed prices](split.txt) at the common cut. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
