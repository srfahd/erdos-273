# Two simultaneous thinnings in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), [geometry `555T`](../loss0100/README.md#geometry) and word `0100100`. Write $a_m$ for the original residue at modulus $m$ and $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 150 and 270 lie in $R_0$, while 126, 198, 210 and 330 lie in $R_1$. Assume 250 is odd, and 40, 60 and 100 agree modulo 4 and differ from 28 modulo 4.

**Removing the parts of both 150 and 270 in the binary half of 60 leaves a gap.** In particular it is impossible to have

```math
a_{150}\equiv a_{270}\equiv a_{60}\pmod5 .
```

There is no assumption on 112. With 112 in the half of 40 the [single thinning proof](../clip555T/README.md#conditional-theorem) gives the stronger conclusion that 150 alone has a private point there. A gap after removing both parts need not be a private point of either individual class.

## Proof

Use the [previous coordinates](../clip555T/README.md#thinning-a-class). Region 0 contains 60. If the simultaneous removal leaves no gap, retain 150 and 270 only at even $q$. Each surviving part is a single cylinder, with periods 300 and 540 respectively. The old class at 540 keeps its own address. The proof prices both cylinders of period 540 as distinct requirements. This use of repeated exponents in the comparison does not change the original question about distinct moduli.

If 112 is odd with odd $q$, removing just the specified half of 150 would already leave a gap by the previous proof. For the other possibilities use [the partition at 112 and 88](../pair555T/README.md#cases), splitting further on the third of 198 in both even quarters of 88. In region 1 fix 126 in third zero, and put 198 in third zero or one by permuting the two other thirds. Relabel every address, including that of 396, by the same permutation. If the third of 198 is unspecified, use either normalized value in the mixed savings and omit its contribution from the high and pure discounts. In region 0 fix 270 in ninth zero.

In the notation of the [intersection calculation](../pair555T/README.md#prices), use

```math
\begin{aligned}
1000L={}&208+200[z=0]+40[z=0,\ q\text{ even}]+40[q\text{ odd}]\\[1pt]
&+200[q\equiv1\bmod4]+200[z=0,\ q\text{ odd}]
 +200[z=0,\ j=0,\ q\text{ even}].
\end{aligned}
```

The contributions at 5 are from 10 and 250, 30, the remaining half of 150, 100, 40, 60 and the remaining half of 270. Take the same widths at 7 and 11 as in that calculation, now counting 112 in its specified eighth also for the high and pure bounds. Use the same binary and ternary sorting and the ordinary mixed saving $(1-H)UV+VA+UC$ of the [intersection lemma](../pair555T/product.md). No excess correction is used.

### Adding several credits

Consider an individual physical cell. The following labels provide extra lengths if present there. For 378 use the credit only in case `21`, and there only if the original $b_0$ is at most $3/7$. Thus the enlarged value is at most $6/7$ even if both 336 and 448 are present. The enlarged $c_0$ is at most $6/11$.

| Moduli | Increment | Credit for each present label |
|---|---|---|
| 336, 448, eligible 378 | $1/7$ in $b_0$ | $((1-H)V+C)\Delta U$ |
| 352, 396 | $1/11$ in $c_0$ | $((1-H)U+A)\Delta V$ |

Here each difference is evaluated from the original lengths. In `21` only, also take $U\Delta C$ for 396, where the difference is for a single addition of $1/11$ to $c_0$. To verify the sum of these lower bounds, apply the lemma with all indicated additions together. By convexity the total increases of $U,V$ dominate the sums of their respective first increments. The functions $A,C$ are nondecreasing in their respective lengths by increasing differences of the positive part. If 396 is present, the total increase of $C$ is at least its increase from 396 alone. Expand the three products and discard the remaining nonnegative terms. This proves the claimed simultaneous saving without assuming disjointness. Absent optional labels may be inserted after thinning. All other labels retain their ordinary prices.

For a test of binary depth $l$ in a large region the physical support of $m$ on the first two axes either misses the test or has mass

```math
\frac{1}{\operatorname{lcm}(2^l,3,\gcd(m,64\cdot27))}.
```

For example 396 has mass $1/36$ in a compatible whole or half test and $1/72$ in a quarter test. Average the savings over the compatible eighths and ninths before multiplying by this mass. In particular 396 has one third, while 378 has one ninth. For 378 lift its ordinary address modulo 18 to all compatible addresses modulo 54 and use a single address throughout. For each of the five labels take the difference between the maximum combined ordinary price and the maximum adjusted price over the common addresses. The small regions use their unaltered prices.

## Results and verification

In each numerical case the first digit is the quarter of 88 for the large placements of 112. A second digit is the third of 198. Case `s` places 112 on the small parity and leaves the quarter of 88 free.

| Case | Tests | Note 25 | Signed kernel |
|---|---:|---:|---:|
| `s` | 76 | 27766514252 | 27766514253 |
| `00` | 108 | 58991341706 | 58991341706 |
| `01` | 118 | 17133347949 | 17133347950 |
| `1` | 84 | 60704252525 | 60704252525 |
| `20` | 124 | 13936086068 | 13936086069 |
| `21` | 119 | 286583388 | 286583389 |
| `3` | 123 | 36246702212 | 36246702213 |

The [checker](check.py) uses the original names 150 and 270 for the two thinned labels in every order. It updates their binary exponents and uses the new periods in both the address sums and their maximizations. The [first](fast.txt) and [second](signed.txt) calculations use different mixed price kernels. The normalized ordinary margin and each additional credit are rounded down separately in units of $10^{-15}$. All sums are positive, so each assumption of continued coverage leads to a contradiction. Finally, if both residues agreed with 60 modulo 5 they would agree with it modulo 30 since they lie in $R_0$. Their removed parts would be wholly covered by 60, which proves the congruence assertion.

**Private points.** If one of 150 and 270 agrees with 60 modulo 5, the other has a private point in the half of 60. Indeed 60 already covers the entire removed part of the first class, so the gap has to be private to the other. If neither has a private point in that half, a gap is covered by both and by no other class before removal. They must then agree with each other modulo 5 and differ from 60 there.

The [independent calculation of the savings](direct.py) integrates the intervals at 5 and enumerates all 1,728 physical residues and the compatible addresses. Its [transcript](direct.txt) agrees in every column with the credits above. Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), in addition to the [first thinning tests](../clip555T/README.md#reproduction).

~~~sh
python3 -B direct.py --signed | diff -u direct.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
