# The seven other binary orientations when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), [geometry `555T`](../loss0100/README.md#geometry) and word `0101100`. Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6. **If 210 lies in $R_0$, then 40, 60 and 100 all differ from 28 modulo 4.**

## Proof

Use [the placement of 270](../chain462L/README.md). With $r=0,1$ for its region, use the positions of [the ninth comparison](../ninth555T/README.md#positions), moving 270 to $R_r$. Let $s,h,p$ be the binary differences of 40, 60 and 100 from 28 respectively. Each is zero for agreement modulo 4 and one otherwise. Suppose $(s,h,p)\ne(1,1,1)$. In the same transformed coordinates put 28 on even $q$, 40 on $q\equiv s\bmod4$, and 60 and 100 at $q\equiv h,p\bmod2$ respectively. This uses a permutation of the two quarters in the half of 40. Use all fourteen strings `rshp`.

Use the [physical calculations](../ninth555T/README.md#physical-estimates) with 126 on third zero and 378 on ninth $k$ in region 1. If $r=0$, put 270 on ninth zero in region 0. If $r=1$, omit its extra physical discount, leaving the full mixed charge. Thus there is no restriction on its position relative to 126 or 378. Also omit the physical discounts from 88, 112, 198 and 396. Write $[P]$ for the indicator of $P$. The widths become

$$
L=208+240[z=0]+40[q\bmod2=p]+200[q\bmod4=s]+200[z=1][q\bmod2=h]+200[z=r=0][j=0],
$$

$$
b=[q\text{ even}]+[z=1]\big(1+[j\bmod3=0]+[j=k]\big),\qquad c=1+[z=1].
$$

For the common digit $G$ at 5 use the bound

$$
d_*=2+[z=1][q\bmod4\ne s][q\bmod2\ne h].
$$

In region 0 use the digits of 10 and 30. In region 1 use 10, and also 40 on its quarter or 60 on its half. Both differ from 10 by their private points and from $G$ by [the digit separation](../quarterGL/README.md). They need not differ from each other.

Use the [same compression](../ninth555T/README.md#compression-and-verification), maximizing high and pure factors over the three choices of $k$. The additional intersection credit vanishes in these certificates. Across 890 regional tests the minimum floors are **172594137157** and **172594137160** in units of $10^{-15}$ in the [fast](fast.txt) and [signed](signed.txt) runs. Thus each choice gives a contradiction. The [audit](audit.txt) enumerates 56 nominal directions, the ternary cases and all label addresses, and checks the physical factors separately.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
