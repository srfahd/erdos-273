# Private halves at 270 and two necessary moduli

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively. Write $H_0$ for the half of 28 modulo 4 and $H_1$ for the opposite half.

**There is a private point of 270 in $H_0$. If 270 lies in $R_1$, it also has one in $H_1$. Both 180 and 540 must occur.**

## Proof

Use [the placement of 270](../even270T/README.md), [odd 280](../even280T/README.md) and [the half restriction on 420](../half420T/README.md). In either region of 270 we may use odd 250 and 198 and 330 in region 1. This follows from [250](../left250T/README.md), [330](../left330T/README.md) and [198](../left198T/README.md) if 270 is in region 0 and [the three placements together](../right270T/README.md) otherwise.

Suppose 270 has no private point on a half claimed in the theorem. Retain its trace only on the opposite half. All removed points are still covered by the original classes. Write $w$ for the region of 270 and $y$ for its **retained** half. Use the three possibilities $wy=01,10,11$. In all three, the omitted part is disjoint from quarter 1 of region 0. Thus the original [first grid test](../liftR1/README.md#two-tests-on-the-same-grid) still permits omission of 150 there by local choices. This argument makes no simultaneous deletion of two overlapping redundant traces.

Use quarter $r=0,1,3$ of 88 and region and half $vh=00,10,11$ of 420, since the exchange of quarters 0 and 2 preserves every prescribed half. The tag is $r$, then $vh$, then $wy$. In the mixed prices use [the same placements as for 280 and 420](../half420T/README.md#proof) with the additional restrictions above. Keep the underlying transformed address of 270 at $4w$ modulo 6. In region $w$ change its binary depth to two in the entire price order, keeping the ternary depth three. Clip to the test width. If the test misses $H_y$, move 270 behind the retained labels and charge zero. This applies also to the grouped computation when $w=1$. The [three-quarter support of 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) is unchanged. The new support of 270 has constant indicator on the strip of exact binary rank one after compression, so it leaves the two-price average valid.

Use [the physical comparison at 280](../even280T/README.md#proof). Keep the marks for 70, 210 and 420 where active, and mark 330 at 11 in region 1. Include 198 only in the mixed prices. On binary eighth $q$ and ternary ninth $j$ in region $z$ add to $1000a$ the term

```math
8+200[z=w][q\bmod2=y][j=k].
```

Here $k=0$ if $w=0$. Otherwise use the [comparison over ninths](../right270T/README.md#proof) with 126 in third zero. As before, only 270 at 5 varies with the ninth. Use maxima for high and pure bounds and minima for mixed savings. All 27 floors are positive even using only the [excess of 48](../left330T/README.md#proof) when $w=0$ in quarter 1 of ninth zero, with no excess for $w=1$.

## Inserting 180 or 540

The trace of 270 on $H_0$ is one class modulo $\operatorname{lcm}(270,4)=540$. If either 180 or 540 is absent, insert a class at that modulus containing the trace. This is possible since 180 divides 540 and both 181 and 541 are prime. The frame, geometry, orientation, regions of 150 and 210 and position of 270 are unchanged.

Each addition is of type 5 in [the grid tests](../liftR1/README.md#two-tests-on-the-same-grid). It can only increase the number of available rows, so no new witness appears. The [three-quarter theorem](../closeCross/README.md) keeps the first set at size at least three, hence still `023`. The [full-set theorem](../oneFull/README.md) therefore keeps the second set full. Now the inserted class prevents every private point of 270 in $H_0$, contradicting the result just proved.

If either 180 or 540 is redundant, deleting that class preserves every old witness by decreasing the available row count. The first set must then gain quarter 1, since otherwise the absence just proved impossible would result. Thus a redundant class at either modulus must lie in $R_0$ on $H_1$, and the [new witness in quarter 1](../liftR1/README.md#conditional-theorem) forces both 100 and 150 to use the fifth digit modulo 5. This is a necessary condition for redundancy.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,975 regional tests, including 630 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `3-00-01` and is 17136525482 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 849,744 projected residues, physical and rank profiles and the shortened supports, including 291 tests missing the retained trace in the region of 270. It checks all 220 grouped requests and 27 averages and recomputes the smaller sufficient correction separately.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
