# Locating 600 with one witnessing quarter in each half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements with one witness in each half](../placeCross/README.md#conditional-theorem). Thus `555T` has orientation `101` or `111`, 150 is in $R_0$, 210 in $R_1$, $A$ consists of one quarter from each half and $B$ is full.

**The class at 600 occurs and lies in one of $R_0,R_1$.**

## Proof

Use [the placement of 126](../force126T/README.md), [the common digit of 70 and 210](../allLeft/README.md), [six placements including 270](../placeCross/README.md) and [the six parities](../parityCross/README.md). As there, interchange quarters 0 and 2 as necessary to write $A$ as `01` or `03`. Assume absence or even parity at 600. Use a nominal even address when absent, hence odd parity in transformed coordinates in both cases. A class on the progression covered by 6 could first be deleted without changing either witness set.

Use the [mixed lengths for a support meeting both halves](../parityCross/README.md#proof). Write $\eta=0$ in `101` and $\eta=1$ in `111` for the half of 60. Normalize 270 to ninth zero of region 0 and 126 to third zero of region 1. Take 378 on ninth $k$ of region 1. Before marking, for binary eighth $q$, ternary ninth $j$ and region $z$ count

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=\eta]+40[z=0][q\bmod4\in A]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\qquad 11c=1+z .
\end{aligned}
```

Mark 70 at 7 and in region 1 mark 210 at 7 and 330 at 11. Use the [same physical bounds](../close02/README.md#physical-comparisons), grouping 70 and 210 in region 1 if $2v_7\le1$. Omit the physical contributions of 88, 280 and 420. Take the same separate extrema over $k=0,1,2$ since only the third of 126 distinguishes ninths in region 1.

In `101` the base floors suffice. In `111` the [singleton excess in region 0](../close111/README.md#a-smaller-sufficient-correction) on quarter 1 and ninth zero is $(48+40[1\in A])/1000$ before normalization. The additional 40 counts 150 when retained there. With this correction both floors are positive, proving the claim. This comparison uses no restrictions on the quarters of 280 or the halves of 420.

## Verification

The [verifier](check.py) uses 443 regional tests, 109 grouped. The [audit](audit.txt) tests all nine ninths of 378. The minimum floor in units of $10^{-15}$ is 16736588467 for `111-03` in [fast](fast.txt) and [signed](signed.txt) arithmetic.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
