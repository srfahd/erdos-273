# An odd residue at 270 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively.

**The class at 270 has odd residue and a private point.** If 420 lies in $R_1$ and agrees with 28 modulo 4, then 270 lies in $R_0$. If both 420 and 270 lie in $R_1$, then 420 agrees with 60 modulo 4 and 198 lies in $R_1$.

## Proof

The [class at 420](../odd420T/README.md) is odd and has a private point, so lies in one of the two regions. The [case of 420 with 30](../large270/README.md) already gives the first assertion there. Take 420 in $R_1$. By [the three-way agreement](../endY0420/README.md), 70, 210 and 420 all use the same digit $G$ at 5. We retain none of the extra placements derived under the contrary hypothesis.

Use the [coordinates and joint comparison of case F](../caseB555T/README.md#joint-width-at-5-and-7). Recall that 126 belongs to $R_1$ and 250 has odd residue. In the first two files put 270 on the small parity, allowing absence. The file name $h=0,1$ is the parity of the eighth $q$ of 420. Thus $h=0$ corresponds to the half of 28. Keep the lengths of case F. In the joint term at 5 and 7 take

$$
n=1+z+[z=1][q\bmod2=h].
$$

Indeed this is the number of compulsory individual conditions at 7 on the digit $G$ from the three specified classes. Use the common outside bound $d_*v_5$ for either choice of digit at 100. Keep ordinary mixed prices throughout, including for all three classes. No mixed credit is taken. Both comparisons give contradictions. A redundant 270 could be deleted without changing the original hypotheses, giving the excluded possibility of absence.

In the other six files suppose 270 lies in $R_1$. Put 126 on the first third of that region and write $y$ for the ninth of 270. Take $y=0$ if in this third and $y=1$ otherwise, by permuting the other two thirds and the ninths within thirds. Add $1/5$ to the physical length at 5 on ninth $y$ of region 1. This gives

$$
L=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200z[j=y]
$$

in thousandths. As in the [ninth comparison](../ninth555T/README.md#compression-and-verification), cap the length at 800 for the discount, so that one positive-rank width at 5 remains available. The three smallest band discounts agree since at most one ninth is changed. In all eight files the length at 7 in units of $1/7$ is $b=[q\text{ even}]+z(1+[3\mid j])$. Here $b+n\le6$. No additional truncation at 7 is needed. The length at 11 is $(1+z)/11$.

The files `hyN` require 198 outside region 1, including absence. The files `hyY` require it inside. We impose only this address restriction at 198. There is no physical length from 198. For $h=0$ both options lead to contradictions at both values of $y$. For $h=1$ we exclude N for each $y$. These are exactly the asserted implications.

### Verification

The [audit](audit.txt) enumerates 864 nominal placements and marks 243 outside the exclusions in these files. It checks all 544 address projections per file and the physical terms on 19,674 entries, computing the joint width by filling the available digits at 5 in decreasing order of width at 7. The [verifier](check.py) uses 1,111 regional tests. The minimum normalized floors in units of $10^{-15}$ are 8050780288 in [fast](fast.txt) and 8050780289 in [signed](signed.txt). Every file gives a positive floor, contradicting the nonpositive comparison required of a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
