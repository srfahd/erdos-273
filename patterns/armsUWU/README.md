# Locating 420 and 280 after fixing 88 in UWU

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the placement of 88](../quarterUWU/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set $A$ is proper, and 70, 100 and 210 use the fifth digit $U$ modulo 5 outside those of 10, 30, 60 and 150.

**The class of 420 lies in region 1 on the half of 28, and 280 lies on that same half. In region 1 both 378 and 198 lie outside the third of 126.**

## Representatives

Use [the placement of 88](../quarterUWU/README.md) with $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on region $R_z$. The quarter $q$ of 88 is 3 with 40 on quarter 1. The omitted quarter $s$ of $A$ is 0 or 3 after the [allowed interchange](../proper100W/README.md#cases) of the even quarters. Place 126 on third 0 of region 1, and 270 on ninth 0 of region 0.

Use tags $qhyvwis$. As before $(h,y)$ gives the ninth of 378 and third of 198 in region 1. These take the [five values](../place100W/README.md#representatives) $(0,0),(0,1),(1,0),(1,1),(1,2)$. The pair $(v,w)$ specifies the region and half of 420. The index $i$ gives the quarter of 280 when prescribed, and is 9 when unrestricted.

* Whenever $(v,w)\ne(1,0)$, retain a single unrestricted case for 280.
* For $(v,w)=(1,0)$ with $h=1$ and $y\ne0$, test $i=1,3$. Leave $i=0,2$ for the conclusion.
* In the remaining cases with $(v,w)=(1,0)$, test all four quarters if $s=3$ and either $h=1$ or $y=1$. Otherwise leave 280 unrestricted.

The first line gives 30 comparisons. The second gives 8. In the third line there are two splits into four and four unrestricted cases, giving 12 more. The eight remaining tags are exactly $31y10is$ with $y=1,2$, $i=0,2$ and $s=0,3$. The [enumeration](audit.py) transports the quarter of 280 along with the omitted quarter and checks membership of every nominal assignment.

## Proof

Use [the same physical counts and prices](../quarterUWU/README.md#physical-counts-and-prices) with $q=3$. The calculation there retains the original positions on three quarters of region 0 and omits 150 on the fourth. It takes the saving for the lift of 100 covered by 270 only in the retained quarters. The marks at 70, 210 and 330 stay unchanged.

For $i\ne9$, use the transformed address $2i$ modulo 8 at 280. In the extra mark comparison take

```math
P=\max\left([z=v][t\bmod2=w],\ [i\ne9][t\bmod4=i]\right).
```

Choose 420 whenever active. Where 420 is inactive, choose 280 if its quarter is prescribed and active. This uses at most one extra event of type 35 on each fibre. The [extra mark bound](../cut100W/README.md#the-first-interval-and-the-extra-marks) depends only on the type and the presence of that event. The individual prices of both nominal labels stay in the mixed comparison. The rule applies also on the replaced quarter of region 0 without prescribing the digit there.

Every tested margin is positive. Thus the eight remaining tags contain every possible covering. In these tags $x$ for 420 equals 4 modulo 12 and $t$ for 280 is even. The two asserted distinctions at 3 follow from $h=1$ and $y\ne0$.

## Verification

The [verifier](check.py) uses [four new lists](weights.gz) indexed by $(v,s)$ when $h=w=0$. Otherwise it reuses [the fifth digit lists](../spare100W/README.md#verification) at $qh\mathrm{F}ys$. The 50 comparisons use 8,136 regional tests per arithmetic mode with multiplicity. The least margin at `3010193` is 177,495,934 units of $10^{-15}$ in [fast](fast.txt) and 177,495,935 in [signed](signed.txt) arithmetic.

The [audit](audit.txt) finds 3,672 nominal assignments covered by these comparisons and 216 left for the eight tags. It checks 1,573,600 projections and 133,416 physical cells with multiplicity. The [price review](review.txt) integrates 2,327,534 prices with multiplicity in 343 distinct profiles. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 3 | diff -u review.txt -
~~~
