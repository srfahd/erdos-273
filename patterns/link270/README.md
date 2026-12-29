# Six address exclusions when 420 is in region 0 and 270 in region 1

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42.

**Suppose 420 lies in $R_0$ and 270 in $R_1$. Then 198, 336, 330 and 396 must all occur in $R_1$, and the class at 112 must agree with 28 modulo 4.**

## Proof

Use [the comparison with 420 in region 0](../large270/README.md), including the correction from both 70 and 420 at the common digit in the half of 28. In transformed coordinates retain 420 at 0 modulo 12. Unlike that comparison, restrict 270 to region 1 here. Put 126 on the first third of that region. The ninth $y$ of 270 can be taken to be 0 if in this third and 1 otherwise, by permuting the other two thirds and then ninths within thirds. No other ternary subdivision is prescribed in that region. Use the same weights in the two evaluations of each file.

Increase the compulsory length at 5 by $1/5$ precisely on this ninth. The length in thousandths becomes

$$
L=208+240[z=0]+40[q\text{ odd}]+200[q\bmod 4=1]+200z[q\text{ odd}]+200[z=1][j=y].
$$

Keep the discount at 5 capped, including on the cells with $L=848$. The other lengths and outside counts are unchanged. Keep ordinary mixed prices, without union or intersection credit. Use the [ninth comparison](../ninth555T/README.md#compression-and-verification), taking all 81 rows in each large region. The increase from 270 affects just one ninth, so the three smallest binary band discounts at 5 still agree.

| File | Assume for contradiction | Additional address restrictions |
|---|---|---|
| N | 198 outside region 1 | None |
| 112-0 | 112 on the small parity | 198 in region 1 |
| 112-7 | 112 on odd $q$ of the large parity | 198 in region 1 |
| 336-1 | 336 outside region 1 | 198 in region 1 and 112 on the large parity |
| 330-1 | 330 outside region 1 | 198 and 336 in region 1 and 112 on the large parity |
| 396-1 | 396 outside region 1 | 198, 336 and 330 in region 1 and 112 on the large parity |

Absent classes can be assigned a small destination. No physical length from any of the five labels is used in this step. The [verifier](check.py) uses six files with 818 regional tests in total, each evaluated twice. The [audit](audit.txt) enumerates 4,096 nominal choices of the five addresses and checks 23,688 physical cells. The minimum normalized floors, in units of $10^{-15}$, are 103906077 and 103906079 for the [fast](fast.txt) and [signed](signed.txt) runs, respectively. All floors are positive, contradicting the nonpositive comparison required for a cover. Using the files in the indicated order gives the conclusion.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
