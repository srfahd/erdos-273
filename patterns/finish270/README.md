# The location of 270 when 420 is in region 0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42.

**If 420 lies in $R_0$, the class at 270 is necessary and lies in $R_0$.** Hence its digit modulo 5 differs from that of 30.

## Proof

By [the first location of 270](../large270/README.md), 270 must occur in $R_0$ or $R_1$. Suppose it is in $R_1$. By [the address exclusions](../link270/README.md), 198, 336, 330 and 396 are also in $R_1$, and 112 agrees with 28 modulo 4.

In the same transformed coordinates put 28 on even $q$ and 40 on quarter 1. Exchange quarters 0 and 2 as necessary, then the two eighths within quarter 0, to put 112 on $q=0$. The quarter $u$ of 88 can now be any of 0, 1, 2 and 3. As in the previous comparison put 126 on the first third of region 1, and take the ninth $y$ of 270 in that region to be 0 or 1. The addresses of 198, 336, 330 and 396 are restricted only to the region, which is preserved by these permutations.

Keep the same lengths and joint correction as in the address exclusions, adding the physical contributions at 7 and 11 of 112 and 88. In thousandths at 5 and counts at 7 and 11 these give

```math
\begin{aligned}
L&=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200z[j=y],\\[1pt]
b&=[q\text{ even}]+z(1+[3\mid j])+[q=0],\\[1pt]
c&=1+z+[q\bmod4=u].
\end{aligned}
```

At the common digit modulo 5 of 70, 210 and 420 use $n=1+z+[z=0][q\text{ even}]$ extra conditions of length $1/7$. We have $b+n\le6$. Keep the common outside bound and ordinary mixed prices. The [verifier](check.py) also computes the [intersection credit](../pair555T/product.md#the-saving-before-compression), including 330 in region 1. Every such credit is zero. Only the base comparison is needed.

The [audit](audit.txt) enumerates 144 choices before normalizing the binary addresses and the ninth of 270, and checks 8,784 physical cells. The four files contain 505 regional tests, each evaluated at both values of $y$. The minimum normalized floors, in units of $10^{-15}$, are 1204303807 and 1204303808 in the [fast](fast.txt) and [signed](signed.txt) runs, respectively. All floors are positive, contradicting the nonpositive comparison required for a cover. This proves the claimed placement. Agreement of 270 with 30 modulo 5 would give containment since they are in the same progression modulo 6, contradicting necessity.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
