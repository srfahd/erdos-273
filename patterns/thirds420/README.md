# Excluding 420 in the progression of 42 for two sets of three quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**The class at 420 must be in $R_0$.**

## Proof

The pair of two sets `012` was [excluded separately](../right420/README.md). For the remaining nine pairs up to the simultaneous interchange of 0 and 2, use [the placements of 336 and 462](../allMore/README.md) and their prerequisites. In particular [420 is in one of the two regions](../allPair/README.md#conditional-theorem). Suppose it is in region 1. In the [transformed coordinates](../routes389/README.md#proof) this puts 270 at 0 modulo 6 and 126, 198, 330, 336, 378, 396, 420 and 462 at 4 modulo 6. Keep 112, 250 and 280 on the large parity and 240 in either large region. Test each quarter $r$ of 88.

Use the [shortened labels](../allPair/README.md#proof), retaining 150 on $A$ and 210 on $B$. As in [the joint comparison](../joint378/README.md#proof), put 270 in ninth zero of region 0, 126 in third zero of region 1 and 378 in ninth $k$ of region 1. Within region 1 distinguish the following cases. The five digits of a tag are $r,i,d,w,t$ in this order.

* If $r=0,1,2$, put $i=3,d=2$. These values instruct the verifier to omit the physical column of 198 and mark of 420, keeping their regions in the prices.
* If $r=3$ and 198 lies in the third of 126, put $i=0,d=2$.
* Otherwise $r=3$ and 198 lies in a different third, normalized to $i=1$. Fix the half $d=0,1$ of 420, requiring its transformed residue to be $4+6d$ modulo 12.

In `111` for the pairs `023/012` and `023/013`, when the first three digits are `302` or `311`, keep 396 as well. Fix its half $w=0,1$ and its third $t$ in region 1. If $i=0$ the two thirds distinct from the third of 126 are still interchangeable, so take $t=0,1$. If $i=1$ the three thirds are distinguished, so take $t=0,1,2$. Use only the half and region of 396 for the mixed prices. In all other cases omit this physical column and set $w=t=8$, retaining only the region in the prices. Write $I=[q\bmod2=w][j\bmod3=t]$.

With these normalizations $k=0,1,2$ cover all relative positions of 378 because only its third matters to the other columns. These choices do not move the binary coordinates. For binary eighth $q$, ternary ninth $j$, middle orientation bit $h$ and region $z$ use

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=r]+z[j\bmod3=i]+zI,\\[1pt]
n&=\min(6-7b,1+z[q\bmod4\in B]+z[q\bmod2=d]).
\end{aligned}
```

The marks at 7 come from 70, the retained 210 and, when specified, 420. Mark 330 at 11 in region 1. All quarters of 280 are allowed, with no physical mark for that label. Apply the [joint bound and its compression](../joint378/README.md#joint-bound) to these lengths and marks. Each individual test uses the largest high and pure upper coefficients and the smallest mixed credit separately over $k$. All final margins are positive. This excludes 420 from region 1.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) using the [shared list of orders](../allThree/README.md#verification). It uses 12,933 regional tests in 124 comparisons. The smallest final floors in units of $10^{-15}$ are 269597148 in [fast](fast.txt) and 269597150 in [signed](signed.txt) arithmetic for `111-023-012-31088`. The [rank audit](audit.txt) enumerates 4,320 positions before symmetry, including the third of 198, the half of 420 and both coordinates of 396. The [physical audit](physical.txt) checks all nine possible positions of 378 on the same grid as 126, 198 and 396. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
