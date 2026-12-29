# The location of 270 when 420 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42.

**If 420 lies in $R_0$, the class at 270 is necessary and lies in one of $R_0,R_1$.**

## Proof

Suppose 420 belongs to $R_0$. By [its digit condition](../join420R0/README.md) and [the binary half restriction](../even420R0/README.md), it agrees with 70 modulo 5 and 28 modulo 4. In the transformed coordinates put 28 on even $q$ and thus 420 at 0 modulo 12. Suppose 270 can be charged in a small region, allowing also absence.

Use [comparison F](../caseB555T/README.md#joint-width-at-5-and-7) with [126 in the progression of 42](../need126L/README.md) and [250 odd](../finishA555T/README.md). In the half of 28 in region 0, replace $n=1$ with $n=2$. Indeed, both 70 and 420 supply one individual target of length $1/7$ on the same digit $G$ at 5. This change only affects the joint term in the pure and high comparisons. Keep the outside bound $d_* v_5$ for either choice of the digit at 100. Use ordinary mixed prices throughout, including at 70 and 420, and no separate intersection credit.

The [audit](audit.txt) checks the projected addresses of seventeen labels and reconstructs the physical bounds. The [verifier](check.py) uses 162 regional tests. Both the [fast](fast.txt) and [signed](signed.txt) calculations give strictly positive normalized floors in units of $10^{-15}$, respectively 4898172647 and 4898172648. This contradicts the nonpositive comparison required of a cover. Deleting a redundant 270 would bring us back to the excluded case, proving necessity.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
