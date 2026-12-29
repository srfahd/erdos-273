# Free thirds and ninths in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, and no private point of 70 in the progression of 30. Use [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../traceOneFull/README.md#proof). In transformed coordinates let $z=0,1$ label the two large regions, $q=\lfloor x/2\rfloor\bmod8$ the eighth and $j=\lfloor x/3\rfloor\bmod9$ the ninth. Assume the following placements.

* The class at 250 occurs on the large parity. The class at 180 occurs in region 0 in the half opposite 60.
* The classes at 198, 330 and 378 occur in region 1.
* The class at 270 occurs in a large region $r$. **Only if $r=0$**, assume the ninth of 378 lies in the third of 126.

**Then 70 and 210 agree modulo 5 and differ modulo 7.** There is no constraint on the third of 198 or on the ninth of 270 within its region. The statement imposes no extra locations on 396, 420 or 462. It does not force any of the assumed placements.

## Physical lengths

Suppose 70 and 210 differ modulo 5. Use the [two-digit comparison for this word](../frontier70L/README.md#conditional-result-with-distinct-digits), including its prerequisites. In particular 210 lies in region 1, 150 in region 0, and 126 in region 1. Omit 70 in region 0 and use the union of the two digits in region 1. Keep all mixed charges as in that comparison.

Put 270 in ninth zero. Write $a,b$ for the thirds of 180 and 126 in their respective regions and $k$ for the ninth of 378 in region 1. Use lengths $L/1000,B/7,C/11$ with

```math
\begin{aligned}
L&=208+240[z=0]+40[q\text{ odd}]+200[q\equiv1\pmod4]\\[1pt]
 &\quad +200[z=0,\ q\text{ odd}]+200[z=0,\ q\text{ even},\ j\equiv a\pmod3]+200[z=r,\ j=0],\\[1pt]
B&=[q\text{ even}]+[z=1](1+[j\equiv b\pmod3]+[j=k]),\\[1pt]
C&=1+[z=1].
\end{aligned}
```

At 11 take just 22 and 66. The 37 region 1 tests in `0.gz` and 31 in `1.gz` have caps at 11 of at least $273/1000>3/11$. Hence the discount at 11 is zero with or without the contribution of 198 on its third. This uses the union calculation without a separate intersection credit. The mixed prices still include 198, with all its addresses in region 1 allowed.

The table gives representatives $(a,b,k)$. Permute thirds and then ninths within thirds independently in each large region. Each label divisible by 3 lives in only one region, and labels prime to 3 have no ternary restriction. These permutations preserve congruence partitions. Both large regions retain all 81 rows.

| $r$ | $a$ | $b$ | $k$ |
|---|---|---|---|
| 0 | 0 or 1 | 0 | 0 |
| 1 | 0 | 0 | 0, 1 or 3 |
| 1 | 0 | 1 | 0, 1, 2 or 3 |

For $r=0$ put 378 on ninth zero in region 1. Its third contains 126 by hypothesis. In region 0 distinguish whether 180 shares the third of 270. For $r=1$ the third of 126 can coincide with that of 270 or be a different third. Distinguish the ninth of 270 itself, another ninth of its third, and a ninth in each inequivalent remaining third.

## Sorting and corrections

In region 0 at most four ninths have extra lengths, those from 180 and 270. In region 1 at most five have extra lengths, those from 126, 378 and 270. Thus **at least four of the nine entries agree at the favorable end of the sorted list for a charge**, as follows.

In a fixed eighth the high and pure upper weights can only decrease when these lengths increase. To see the joint term in region 1, use the [union notation](../unionR1L/README.md#physical-bounds) with $U=1-H_5$, $v=v_5$, $T=\min(U,2v)$, $V=1-H_7(B/7)$ and $V'=1-H_7((B+1)/7)$. The joint zero width and pure width before the factor at 11 are respectively

```math
(T-v)(V-v_7)+(U-T)(V'-v_7),\qquad TV+(U-T)V'.
```

All factors are nonnegative. Increasing a length decreases or preserves every factor. The two mixed coefficients $T-v$ and $U-T$ also cannot increase. In region 0 the ordinary mixed coefficient decreases with $L$. The extra rank-one discount used there for $r=1$ is constant along each ternary column.

Sorting the binary values within each ninth preserves pointwise domination by an unmarked ninth. After taking any binary band average, at least four largest upper weights therefore agree. For a discount, at least four smallest values agree. This suffices for the [ternary rank comparison](../more198Z/README.md#row-deletions-and-compression). On the inside use the maximum upper weight, and on the outside use the mean of the six smallest. For discounts reverse the order. The pure charges take the maximum or full average after the binary comparison.

For $r=0$ the [overlap correction](../more198Z/README.md#the-overlap-correction) uses only the half of 60, disjoint from 180. Even if $a=1$, the ninth of 270 supplies 200 on all eighths there and dominates the contribution of 180 in any other ninth. For $r=1$ the [rank-one correction](../more198Z/README.md#retaining-part-of-the-saving-at-rank-one) still has length 888 throughout the quarter of 40. The length in the opposite half is at most 648.

## Verification

The [verifier](check.py) reuses the two [weight files](../frontier70L/) and the two mixed kernels. The [audit](audit.txt) groups 2,916 nominal assignments of the thirds of 180, 126 and 198 and the ninths of 270 and 378. It recomputes the physical factors and checks the four equal extreme entries in the sorted ninths on 744 large-region tests with 17,982 physical cells. The [fast](fast.txt) and [signed](signed.txt) runs use 1,669 regional tests counting repetitions. Their minimum normalized floors are 11010377637 and 11010377640 in units of $10^{-15}$. The strict positivity contradicts the comparison required of a cover. Finally 70 and 210 [differ modulo 70](../near0100/README.md#consequences-at-210). Their common parity and agreement modulo 5 force disagreement modulo 7.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
