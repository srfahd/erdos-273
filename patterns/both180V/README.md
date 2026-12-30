# The half of 180 when both 180 and 270 lie with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the region of 30 and 210 in the region of 42.

**If 180 and 270 both lie in the region of 42 then 180 agrees with 60 modulo 4.**

## Proof

Suppose 180 lies in region 1 on the half of 28. Take the [same seven domains and mixed restrictions](../half180V/README.md#excluding-one-half) with residue 4 modulo 12 at 180 and residue 4 modulo 6 at 270 in the transformed addresses. Keep only the half restriction for 112. Use the same mixed support of 70 and 150 in region 0 and the same grouping of 70 and 210 in region 1.

Apply the [same physical counts](../half180V/README.md#physical-counts), with no contribution of 112. For region $z$, binary eighth $t$ and ternary ninth $j$ replace the two supports by

```math
I_{180}=[z=1][t\text{ even}][j\equiv h\pmod3],\qquad
I_{270}=[z=1][j=y].
```

Put 126 on third 0 of region 1 and take $y=0,1$. Use `S` for $h=y$ and `D` for either of the other two thirds. Take ninth $v=0,1,2,y+3$ of 378. These positions represent every possibility by permutations of the thirds and of the three ninths inside each third. In particular $v=y+3$ covers a different ninth of the same third as 270. No other physical contribution distinguishes these ninths. The ternary restrictions beyond the region are used only for the physical counts.

Within each case the sorted discount bands at 5 are independent of these choices. Indeed only the third of 180 and the ninth of 270 matter there, and their relation is fixed. Take maxima for the high and pure bounds and a minimum for the intersection credit separately in each test. At 7 there are at most four compulsory singletons before marking. The only length at 5 over 800 thousandths is 888 on quarter 1 of region 0. Use the factor $112/200$ on its pure term as in the earlier calculation. Both cases give positive margins in every domain. This excludes the half of 28, proving the assertion since 60 occupies the other half.

## Verification

The [verifier](check.py) uses seven [lists of integer weights](weights.gz), each tested in both cases. There are 1,302 regional tests with multiplicity, including 322 grouped tests. At `012-3-D` the minimum floors are 105,069,248,016 in [fast](fast.txt) and 105,069,248,017 in [signed](signed.txt) arithmetic, in units of $10^{-15}$. The [audit](audit.py) checks 440,608 projected residues, transport of the ternary positions, 56,448 physical positions, sorted profiles and grouped and averaged prices. See [the audit transcript](audit.txt). A [separate transport test](transport.py) uses the 729 unnormalized choices for 126, 180, 270 and 378, moving each of the nine rows explicitly. It checks [367,416 cells](transport.txt) across the seven domains.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B transport.py | diff -u transport.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
