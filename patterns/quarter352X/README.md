# The classes at 352 and 88 agree modulo 8

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame](../trim88/README.md#conditional-theorem) and [Pérez's external estimates](../high389/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

**The class at 352 occurs, agrees with 88 modulo 8, differs from 88 modulo 11 and has a private point.**

An [exchange argument](exchange352.md) using the common quarter gives a lower bound of 17 on the number of exposed residues modulo 15840 after removing thirteen multiples of 11.

## Proof

Write $H$ and $K$ for the halves of 28 and 60 respectively. The case where 396 lies on $K$ was [proved separately](../inside352X/README.md). Suppose 396 is on $H$. Thus it has transformed residue 4 modulo 12. By [the location of 180](../place180X/README.md), either 180 is in transformed region 5 (A) or it is in the progression of 30 on $H$ (D).

Keep the [normalization of the two pairs](../place180X/README.md#proof). The third of 126 and 378 is 0 with 378 on ninth 0. The third of 198 and 396 is 1. In D set the third of 180 to 0 in the progression of 30, independently of these choices. Carry all finer digits along as in [the earlier split](../thirdX/README.md#proof). Keep the established placements including 270 in region 5, 540 outside region 3 and 336 in the progression of 42 on $H$.

Let $q$ denote the quarter of 88 and $i$ the eighth of 112. For each $(q,i)=(0,0),(0,2),(3,0)$ and each of A and D, suppose 352 is absent or outside quarter $q$. In the tag `qXLi0ds0` the symbol $d$ is A or D and $s$ specifies the price restriction on 352. No physical mark uses 352.

* W allows every transformed address except $2q$ modulo 8.
* For $(q,i)=(0,2)$ in D, split W into L with residues 2, 4 and 6 modulo 8 and S with every odd residue. Absence can be included in S by charging the maximum of the nonnegative prices there.

Use [the five-condition comparison](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with [the two different thirds](../place180X/README.md#proof). In A leave 180 unmarked. In D add 200 thousandths to the individual length at 5 on its third and half. The initial length of 448 thousandths there increases to 648. This does not meet the clipped quarter in the progression of 30. In the progression of 42 the individual count at 11 is now

```math
c=2+[t\equiv q\bmod4]+[j\equiv1\bmod3](1+[t\equiv0\bmod2]).
```

Keep the count at 7 including the fifth individual condition. Use both grouped increments in the mixed intersection saving and the effective multiplicity $\min(2,6-b)$ for the high and pure terms. Retain the rectangle of 462 and the price of every mixed label.

All seven comparisons have positive margins, excluding every contrary placement. Removing a redundant 352 would preserve the hypotheses, so 352 has a private point. Agreement with 88 modulo 11 as well as modulo 8 would contradict this by containment.

## Verification

The [verifier](check.py) uses [seven integer lists](weights.gz) and 832 regional tests. Both [fast](fast.txt) and [signed](signed.txt) arithmetic have minimum floor 1666007791 in units of $10^{-15}$ at `0XL20AW0`. The [audit](audit.py) checks [220,304 addresses and 14,418 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [22,748 prices on 44 distinct clipped tests](review.txt) by direct integration.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
