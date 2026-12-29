# The exceptional half for a different digit at 420

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42, and $a_m$ for the original residue at modulus $m$. Let $G$ denote the [common digit of 70 and 210 modulo 5](../unionR1L/README.md).

**If 420 uses a digit different from $G$ modulo 5, it must be in the progression of 42 and in the binary half of 28.** More precisely,

```math
a_{420}\not\equiv G\pmod5\quad\Longrightarrow\quad
a_{420}\equiv a_{42}\pmod6,\qquad a_{420}\equiv a_{28}\pmod4.
```

Under this antecedent the residue at 420 differs from those of 28 and 42 modulo 7.

## Proof

By [the odd residue at 420](../odd420T/README.md), [its private point](../twins555T/README.md) and coverage of the third odd progression by 6, only $R_0,R_1$ are possible. The [comparison in region 0](../join420R0/README.md) excludes $R_0$ when the digits differ. Suppose 420 is in $R_1$ and its residue agrees with 60 modulo 4. In [orientation 111](../side555T/README.md) this is odd $q$, with $q$ the physical eighth.

Use [comparison F](../caseB555T/README.md#joint-width-at-5-and-7) with [250 odd](../finishA555T/README.md) and [126 in the progression of 42](../need126L/README.md). As in region 0, keep both choices for the digit of 100 by using the common upper bound $d_*v_5$ off $G$ and no mixed credit at 100. In the high and pure terms keep the two mandatory conditions on $G$ from 70 and 210 in region 1, ignoring the extra one on the digit of 420 there. The split between N and Y restricts the address of 198, with N allowing all locations outside region 1 including absence, and Y putting 198 in region 1. No physical input from 198 is needed.

In tests contained in the designated half of region 1, use the [union of 70 and 420](../join420R0/README.md#half-containing-420). **Here 210 is also present.** At each point of the union, exactly one of 70 and 420 supplies a compulsory individual condition of length $1/7$. On $G$ there is the additional target from 210. Apply the [union comparison](../unionR1L/README.md#union-in-region-1) leaving 210 among the ordinary targets. The singleton procedure can suppress these remaining targets, including 210. Its measure on the union of the two digits remains bounded by $\min(U,2v_5)$ even if some of the spare capacity is used on $G$. On positive ranks we charge the compulsory condition and allow the ordinary increments, so coinciding with the digit of 70 does not invalidate the upper bound for 210. The same measure supports the high and pure corrections.

The [verifier](check.py) uses the name exchange from the region 0 calculation only inside this union routine. It gives the constant to 420, omits 70 after the union is taken and keeps 210 in its original relative order. In every refined test all occupied binary and ternary ranks have depths at least two and one respectively. The two labels therefore have identical eligibility on those ranks. Outside the refined tests use ordinary mixed prices.

## Verification

A cover requires a nonpositive normalized comparison. The N and Y files give strictly positive floors in both implementations, in units of $10^{-15}$. Thus the odd half is impossible. Agreement modulo 7 with 28 or 42 in the remaining half would put the whole class at 420 in that class, contradicting its private point.

| File | Half of 420 | 198 | Tests | Union tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---|---:|---:|---:|---:|
| N | 60 | Outside region 1 | 98 | 17 | 77904999853 | 77904999853 |
| Y | 60 | Region 1 | 127 | 11 | 5496873517 | 5496873518 |
| O | 60 | Free | 207 | 32 | −16460823461 | −16460823461 |
| E | 28 | Free | 203 | 23 | −295059353734 | −295059353731 |

O and E are unsuccessful trials. N and Y supersede O. [Further splits of E](../limits420/README.md) also gave negative floors with the weights tried. These trials establish no feasibility claim.

The [audit](audit.txt) checks 2,214 cells and 10,071 occupied ranks across the 83 union tests, including the trials. The [direct calculation](cross.py) uses the integer pair formula from [the two-digit comparison](../unionR1L/direct.py) without any exchange of labels. It integrates a compulsory condition on the union, assigns the empty-prefix charge to 420 and skips 70 and 420 in the remaining order. In the [transcript](cross.txt) the signed prices exceed the directly rounded prices by zero, one or two units in all 42,911 comparisons. The prices of 70, 210 and 420 agree exactly in every test. In particular 210 has a positive charge in every refined test.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu cross.py --signed | diff -u cross.txt -
~~~
