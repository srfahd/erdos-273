# Locating 432 and 576 by shortening the supports of 180 and 270

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the two restorations](../restoreX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue and 180 lies in transformed region 5.

**The class at 576 lies in transformed region 3.** Its residue is 7 modulo 8 and 3 modulo 9 in transformed coordinates.

**If 432 lies in region 5, the classes at 108, 162 and 432 occupy the three distinct residues modulo 27 in the same third.** This is the third opposite 180 and 270. Otherwise 432 lies in region 3 and the two classes at 432 and 576 occupy residues 7 and 15 modulo 16 in some order.

## Comparisons

Use [stage S](../restoreX/README.md#three-tests-on-the-small-parity). With 180 in region 5, it has transformed residue 11 modulo 12. Seven tags remain after omitting H. Keep their seven lists of weights and all their physical coefficients, high terms and pure prices. In region 5 both [180 and 270 occupy the same third](../meet5X/README.md). Their full heights are 27 and nine rows among the 54 available.

Fix the 47 free columns modulo 256 outside the column of 256. Take the usual 41 rows modulo 243 obtained by deleting the thirteen rows of 108, 162 and 486. We can drop any mixed condition on cells entirely covered by a pure class. The pure charge for that class is retained. The test domain is unchanged. Compress the mixed conditions [vertically first, then horizontally](../outsideX/columns.md), separately in every prefix of the same price order. Only prices in region 5 change.

### C. The class at 432 in the third of 180

Suppose 432 occupies this third. Since $432=16\cdot27$, its trace on the free grid uses sixteen columns, of which at least fifteen are selected, on nine rows. In those columns, 180 needs at most eighteen rows. Indeed its original 27 rows include these nine, and the bound of eighteen holds **before** the thirteen row deletions, regardless of overlaps with them.

After vertical compression the height of 180 is therefore at most 18 in at least fifteen columns, and at most 27 elsewhere. After horizontal compression the following upper support suffices.

| Columns | Height of 180 |
|---|---:|
| First 32 | 27 |
| Last 15 | 18 |

Keep the full bound at 270. Let $P_{ab}$ be the mixed price list with the binary and ternary depths of 180 replaced by $a,b$ respectively. Binary depths 2 and 3 give widths 47 and 32. Ternary depths 2 and 3 give heights 27 and nine. For every prefix integral use

```math
\frac{P_{22}+P_{32}+P_{23}-P_{33}}{2}.
```

Indeed on the first 32 columns the terms of depth 3 on the ternary axis cancel. On the last fifteen columns the contribution averages the two heights 27 and nine because all other compressed indicators at fixed horizontal position are constant between those heights. This gives height eighteen. The identity passes to successive differences. For the negative term use a lower bound of the rounded ceiling less one unit, then round the half upwards.

### P. The class at 576 in the third of 180

Suppose 576 occupies this third. Since $576=64\cdot9$, its trace covers the entire third on four columns. All four columns are selected by [disjointness from 256](../restoreX/README.md#the-eight-pure-labels). Both 180 and 270 are dispensable on those columns. After compression their widths are at most 43 at the original heights of 27 and nine.

Let $F$ be the original price list and $T$ the list with the binary depths of 180 and 270 both set to 3. Use

```math
\frac{11 F+4 T}{15}.
```

This interpolates between widths 47 and 32. All other compressed supports at fixed height are constant over the last fifteen columns, so the formula is exact on every prefix integral and every successive difference before rounding. Take the weighted mean of upward rounded prices, then round upwards.

## Consequences

The [fourteen margins](signed.txt) are positive. Therefore neither 432 nor 576 can occupy the third of 180. Both are [present in small regions](../restoreX/README.md#conditional-theorem), where every free point is 3 modulo 4. In region 5 the other third contains 108 and 162 [in different ninths](../meet5X/README.md#consequences).

If 576 occupied that other third it would intersect 108, since their residues would agree modulo $\gcd(576,108)=36$. The loss would be at least $62208/\operatorname{lcm}(576,108)=36$ units, above the [budget of less than 24](../restoreX/README.md#the-eight-pure-labels). Thus 576 is in region 3.

Similarly, if 432 lies in the third of 108 and 162 it must avoid their ninths. A coincidence modulo 27 would cause an intersection since all free columns agree modulo 4. The corresponding losses are 144 and 48 respectively. This leaves exactly the stated ninth.

Every class at 432 or 576 in region 3 has residue 7 modulo 8 by the two restorations. These columns meet only the [wide rows](../gridDV/README.md#the-small-parity), giving residue 3 modulo 9. If both are there, agreement modulo 16 would then imply agreement modulo 144, contrary to their disjointness. This proves the remaining assertion.

## Verification

The [verifier](check.py) reuses the [weights of stage S](../restoreX/weights.gz) for 2,436 regional tests. Both [fast](fast.txt) and [signed](signed.txt) modes give a minimum floor of 2425721954 at `C3XL01OI1`, in units of $10^{-15}$. The [grid audit](audit.py) checks [1,920 traces and 440,608 projected addresses](audit.txt) together with the transfer of the lists. The [direct integration](price.py) computes every price in region 5 directly from the final supports, including the step at height eighteen and the cut at column 43. It checks [104,434 prices in 202 distinct comparisons](price.txt). The excess over the direct ceiling is either zero or one price unit. All physical and clipping checks are unchanged from stage S.

After reproducing [stage S](../restoreX/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B price.py "$NOTE25" --signed | diff -u price.txt -
~~~
