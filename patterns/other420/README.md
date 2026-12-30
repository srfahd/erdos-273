# Opposite halves for 420 in the progression of 30 and for 88

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../allMore/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 lies in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three. Write $H_0$ for the half of 28, consisting of quarters 0 and 2, and $H_1$ for quarters 1 and 3.

**If 420 lies in $R_0$, it lies on $H_0$ and 88 lies on $H_1$.** No digit condition on 70, 210, 280 or 420 is assumed.

## Proof

When both sets are `012` the [first comparison](../power420/README.md#conditional-theorem) excludes $R_0$. For the remaining nine pairs up to the exchange of quarters 0 and 2, use [the placements of 336 and 462](../allMore/README.md#conditional-theorem) and their prerequisites. Suppose 420 lies in $R_0$. Use the following two cases.

* Put 420 on $H_1$ and leave the quarter of 88 free.
* Put 420 on $H_0$ and require the quarter of 88 to be 0 or 2.

Thus in transformed coordinates the address of 420 is $0\bmod 6$ and $2d\bmod 4$ with $d=1,0$ respectively. In the first case the projected address of 88 is even, in the second it is divisible by 4. In both cases the quarter of 88 is the same across all tests. These address restrictions are imposed without adding an individual length from 88. Use [the previous comparison](../allMore/README.md#proof) with **both** 336 and 462 in region 1. Keep the quarter of 280 free on the large parity.

Normalize the ninth of 270 to zero in region 0 and the third of 126 to zero in region 1. Write $k$ for the ninth of 378 in region 1. The physical calculation uses the [two shortened supports](../sixQuarters/README.md#three-quarters-in-a-mixed-test), retaining 150 on $A$ in region 0 and 210 on $B$ in region 1. Write $q$ for the binary eighth, $j$ for the ternary ninth, $h$ for the middle orientation bit and $z$ for the region.

The last three digits of each tag give $d$, the third $p$ of 198 and the half $w$ of 396. The sentinel 9 leaves the corresponding coordinate free. The first case always uses `199`. The second uses `099` except for the following splits in `111`.

* For $(A,B)$ equal to `013-013`, `013-123`, `023-012` or `023-013`, distinguish agreement and disagreement of the thirds of 198 and 126. By exchanging the two other thirds take $p=0,1$.
* For `023-013` with $p=1$ also distinguish the half of 396. Require its transformed address to be $2w\bmod 4$ in region 1. Use this last split only for the projected prices.

In each case take the compulsory lengths before marking to be

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+z[j\bmod3=p].
\end{aligned}
```

Mark 70 throughout, 420 in region 0 on its half, and 210 on the retained support. The number of marks at 7 is $n=1+[z=0][q\bmod2=d]+z[q\bmod4\in B]$. At 11 mark 330 in region 1. All counts use multiplicities and remain valid on the fibres where the local replacement moves a digit.

Apply the [joint ordinary comparison](../joint378/README.md#joint-bound). Here $7b+n\le6$ and $11c+z\le4$. Use the physical mixed intersection credit together with [the same singleton excess](../allMore/README.md#proof) before compression. For each test take the largest high and pure bounds and the smallest summed credit over $k=0,1,2$ separately. For any one of these choices, 126 and 378 are counted on the same physical grid with all the active marks. The three representatives suffice because no other individual length in region 1 uses the position within a third. The mixed prices retain all allowed projected addresses at 3. Every comparison gives a positive margin, excluding both proposed placements.

## Verification

The [verifier](check.py) reads [the weights](weights.gz), using 3,352 regional tests and 42 strip averages in 41 comparisons. The [audit](audit.txt) covers 720 relative placements, 1,290,352 projected residues, 1,282 physical profiles and 365 complementary event calculations. The minimum normalized floors are 154205962 in [fast](fast.txt) and 154205963 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-023-013-010`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
