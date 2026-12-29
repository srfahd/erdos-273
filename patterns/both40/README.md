# Private points of 40 in both large progressions

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **The class at 40 has private points in both progressions.** In particular its digit modulo 5 differs from those of 10 and 30. If 40 and 60 agree modulo 4, their digits modulo 5 differ as well.

## Proof

Use [the placement of 100](../odd100L/README.md), [the placement of 150](../loc150allL/README.md) and [the placement of 210](../finish210L/README.md). In the [transformed regions](../routes389/README.md#proof) charge 10, 22, 28, 40, 70, 88 and 100 on both large regions, 30 and 150 in region 0, and 42, 60, 66 and 210 in region 1. Leave 126, 198, 250, 270, 330, 396 and 420 unrestricted. No hypothesis on the digits of 70 and 210 at 5 is needed.

Suppose that 40 has no private point in $R_i$. **Omit 40 throughout region $i$.** Other classes cover all its points there. By the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation), every remaining label can retain its full-order increment.

Put $q=\lfloor x/2\rfloor\bmod8$. Put 28 on even $q$ and 40 on $q\equiv s\pmod4$ with $s=0,1$. Use $h,p$ for the halves of 60 and 100 modulo 2 in $q$. Each case is indexed by the four digits $shpi$. In region $z$ take the compulsory lengths at 5, 7 and 11 to be

$$
1000a=200+240[z=0]+40[q\equiv p\bmod2]+200[z\ne i][q\equiv s\bmod4]+200[z=1][q\equiv h\bmod2],
$$

$$
7b=[q\text{ even}]+z,\qquad 11c=1+z.
$$

At 5 these count 10, 30, 150, 100, 40 when retained, and 60. At 7 use 28 and 42. At 11 use 22 and 66. The [verifier](check.py) uses the unreachable quarter 4 to drop the contribution of 40 to $a$ precisely in the region where its charge is omitted.

Every test uses a whole region. Apply [the three discounts](../strong250/README.md#three-discounts-at-once) and [the ordinary rank-zero discount at 5](../loss0100/README.md#constant-term-at-rank-zero). All 81 rows in each large region have full binary width and the same physical weights. Sort the binary weights as in [the ninth comparison](../ninth555T/README.md#compression-and-verification), taking no extra joint saving, intersection credit or union event. Keep the original small-region prices.

The [audit](audit.txt) enumerates 64 nominal choices before binary normalization and checks 39,168 physical cells. The two files contain 114 tests, 224 shape inequalities, 75 increment inequalities and 36 signed coefficients. Use one file per omitted region, recalculating prices in each of the eight orientations. Across 16 comparisons the minimum normalized floors in units of $10^{-15}$ are **379212894245** and **379212894246** in the [fast](fast.txt) and [signed](signed.txt) runs. All margins are positive, contradicting a cover. The digit restrictions follow since 10 and 30 would each cover all of the trace in $R_0$ under agreement. With agreement modulo 4, agreement with 60 modulo 5 would put the entire trace in $R_1$ inside 60.

## Consequences for two lifts

In either progression, if all private points of 40 there have the same residue modulo 16, **240 must occur**. Indeed those points would all lie in one residue modulo $\operatorname{lcm}(40,6,16)=240$. An absent 240 could be inserted there, contradicting the theorem. Likewise, if all private points of 40 in either progression have the same digit modulo 7, **280 must occur**, since their residue modulo $\operatorname{lcm}(40,7)=280$ would be fixed. Both insertions are admissible and preserve the word, frame and geometry. These arguments concern absence only. Deleting a redundant class could create new private points of 40.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
