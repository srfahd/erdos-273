# The five digits modulo 5 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Let $G$ denote the [common residue of 70, 210 and 420 modulo 5](../endY0420/README.md).

**The residues of 10, 30, 40, 70 and 100 use all five digits modulo 5. The residue at 60 agrees with that at 30 modulo 5.**

## Proof

It suffices to show 100 differs from $G$. Then apply [the digit consequences of the private points](../both555T/README.md#digit-consequences). Indeed 100 already differs from 10, 30, 40 and 60. The four digits of 10, 30, 40 and 70 are distinct and the same holds with 60 in place of 30.

If 420 lies in $R_1$ the result follows from [the triple at 7](../gt420/README.md). Otherwise 420 lies in $R_0$ and [agrees with 28 modulo 4](../even420R0/README.md). Suppose 100 uses $G$. Take the [placements, lengths and grouping rules in region 0](../n270G/README.md) with 198, 330 and 396 in region 1. Put 112 on eighth 0 and 270 on the first ninth of region 0. No specific quarter is used for 88.

Use the [shortening from 100 for a group](../gt420/README.md#shortening-a-group), now with $n=1+z+[z=0][q\text{ even}]$ targets at 7 on the digit $G$. On odd eighths there is one target in region 0 and there are two in region 1. The proof of the credit is unchanged since it depends only on the number of these targets and the fact that their digit is shortened by 100. In particular no suppression of a group is needed on the full physical list wherever the credit is applied.

The [audit](audit.txt) checks 544 address projections and 1,692 physical entries. It detects 252 positive credits, including 18 entries at equality with the cap. The [verifier](check.py) uses 131 regional tests, including 21 grouping 70 and 210 and eight grouping 70 and 420. The nine active credits all come from tests grouping 70 and 210. In units of $10^{-15}$ the [fast](fast.txt) and [signed](signed.txt) comparisons both give a base floor of −157434632177 and a separate credit of 174468561420. The resulting **17033929243** contradicts the nonpositive comparison required for a cover. This completes the proof.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
