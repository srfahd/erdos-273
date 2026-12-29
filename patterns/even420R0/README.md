# The half of 420 when it lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42.

**If 420 lies in $R_0$, it must agree with 28 modulo 4.** By [the digit condition in this progression](../join420R0/README.md), it then agrees with 70 modulo 5 and differs from both 70 and 28 modulo 7.

## Proof

Suppose 420 belongs to $R_0$ with residue different from 28 modulo 4. Its residue is odd by hypothesis on the region. Use [orientation 111](../side555T/README.md) with 28 on even $q$ and 420 on odd $q$. Thus in transformed coordinates the allowed residue at 420 is 6 modulo 12. This is the entire projection since the greatest common divisor of 420 and 144 is 12.

Use [comparison F](../caseB555T/README.md#joint-width-at-5-and-7) with [126 in the progression of 42](../need126L/README.md) and [250 odd](../finishA555T/README.md). Use the common outside bound $d_* v_5$ for either choice of the digit at 100. In the [verifier](check.py) the last flag omits the extra reduction available in NG, and taking the first three outputs of the factors routine excludes the mixed credit for GT. Use no other mixed credit or union. In particular 420 is retained at ordinary prices with only the indicated address restriction. This comparison itself is independent of the digit of 420 at 5.

The [audit](audit.txt) checks the projected addresses of the sixteen specified labels. The file contains 176 regional tests. Both the [fast](fast.txt) and [signed](signed.txt) calculations give strictly positive normalized floors in units of $10^{-15}$, respectively 5216165107 and 5216165108. This contradicts the nonpositive comparison required of a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
