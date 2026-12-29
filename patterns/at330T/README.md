# Locating 198, 330 and 396 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42.

**Each of 198, 330 and 396 has a private point in $R_1$. If 420 lies in $R_1$, then 88 differs from 40 modulo 8.**

## Proof

With 420 in $R_0$ use [the two pairs of targets](../n270G/README.md). Otherwise 420 lies in $R_1$ and [agrees with 60 modulo 4](../group420/README.md). We handle this position here.

By [the half of 112](../opp420/README.md), put 112 on eighth 0, with 28 on even eighths $q$ and 40 on the quarter $q\equiv1\bmod4$. The [necessary odd class at 88](../finish0103/README.md) can have any quarter $e=0,1,2,3$. In the ternary coordinate put 126 on the first third of region 1 and [270 on the first ninth of region 0](../target270T/README.md). As in that argument the permutations are independent.

* The four files `e` exclude 330 outside region 1.
* The four files `eN` put 330 in region 1 and exclude 198 outside region 1.
* File `1Y` puts both in region 1 and excludes the quarter of 40 for 88.
* For $e=0,2,3$ the files `eC` put 330 and 198 in region 1 and exclude 396 outside region 1.

An absent class can be assigned a small address. Removing a redundant class would preserve the hypotheses and give an excluded absence. Thus the three required classes have private points there.

### Physical lengths and verification

Use the [joint widths](../target270T/README.md#proof) with the ninth of 270 now in region 0. For a large region $z$ and ninth $j$ the lengths are

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\\[1pt]
11c&=1+z+[q\bmod4=e].
\end{aligned}
```

The count of targets at 7 on the [common digit at 5](../endY0420/README.md) is $1+z+z[q\text{ odd}]$. This count plus $7b$ is at most six. Cap the length in thousandths at 800 for the discount at 5. Use ordinary mixed prices, without any mixed credit. The three labels being located enter the address comparison only.

The [audit](audit.txt) enumerates 1,024 nominal placements. The 12 outside the exclusions put all three labels in region 1 and 88 outside the quarter of 40. The audit checks 544 address projections per file and the widths of 18,252 physical entries. The [verifier](check.py) uses 1,536 regional tests. The minimum normalized floors are 3549059514 in [fast](fast.txt) and 3549059515 in [signed](signed.txt), in units of $10^{-15}$. Each is positive. This contradicts the nonpositive comparison required of a cover in each excluded case.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
