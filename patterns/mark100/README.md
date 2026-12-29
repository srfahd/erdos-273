# The digit of 100 at orientation 1010Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **In orientation `1010Y` the residue of 100 differs modulo 5 from the common residue of 70 and 210.** This holds for all [nine remaining assignments](../thirds0103/status.md#counting-the-remaining-assignments). No additional restriction on the addresses of 180, 240 or 420 is needed.

Use [the transformed coordinates and digit restrictions](../fine70/README.md#conditional-theorem). Thus on the large parity $x=2q$ the class of 28 uses even $q$, 40 uses $q=1\bmod4$, and 100 uses odd $q$. The label 60 uses even $q$ in region 0, the region of 30. The ninth $Y$ of 270 lies in this region and 198 lies in region 1, the region of 42. The class of 112 is handled by the [three alternatives E, F and S](../extend355/README.md#proof-of-the-comparison). Keep the [support bound for unlisted moduli](../tail355/README.md) throughout.

Suppose 100 has the common digit $G$ of 70 and 210 modulo 5.

## A shorter event for both targets

Let $z=0,1$ be a large region. The physical singleton sum at 5, in thousandths, is at least

```math
208+240[z=0]+200[q\equiv1\pmod4]+40[q\text{ odd}]+200[z=0,\ q\text{ even}].
```

The terms come from 10 and 250, then 30 and 150, then 40, 100 and 60. Ignore 270 for this lower bound. Apply the refinement only when $1000\delta_5$ is at most the minimum of this expression over the test. Thus there is no [spare capacity](../rederive339/README.md#singleton-loss-and-spare-capacity) on the full physical list. In the small regions and on tests failing this check use the ordinary bounds.

In a test contained in the odd half, the singleton measure avoids the residue of 100 modulo 25. Thus the event $G$ has mass at most

```math
\gamma_5\left(\frac15-\frac1{25}\right)
=\frac34\frac{\gamma_5}{5}+\frac14\frac{\gamma_5}{25}.
```

In region 0 this shortens the contribution of 70 at 5. In region 1 **the two targets at 70 and 210 occur together on this event**. Each contributes an individual length $1/7$ there. After the initial interval inequality, all other events at positive depth at 5 have constant indicators on the interval between $\gamma_5/25$ and $\gamma_5/5$. Hence at rank one, with $C$ other targets of the same low type and with the other inputs fixed, the resulting upper bound for the pair loss in region 1 averages

```math
\frac34 f(C+2)+\frac14 f(C),
```

using the [notation of the double event](../join210/README.md#suppressing-two-targets-with-a-common-digit). At ranks two and higher both targets are present at either endpoint. At rank zero they are absent. This also follows by shortening both intervals in the [single-target argument](../fine70/README.md#when-100-and-150-have-digit-g).

Bound the two endpoints separately by binary and ternary compression and the stored order. At the long endpoint keep the original price, including the double event when its cap condition holds. At the short endpoint give 70 in region 0, or **both** 70 and 210 in region 1, depth two at 5 in the ordinary kernel. All these targets still have depth one at 7. Each endpoint uses its own rule for spare capacity on shorter lists. The absence of spare capacity was needed only for the interpolation before compression. The rank-zero correction involves neither label. The actual residues, the discounts on high and pure terms and the joint maximization over compatible addresses are unchanged.

## Two exceptional cases on 333T

For `333T-1010Y-ESL` and `333T-1010Y-ESS` distinguish the two alternatives of [the H1 comparison](../fine70/README.md#two-tests-for-overlap). On $Y$ restricted to quarter 1 of region 0, the whole digits are 10, 30, 40 and 270. The cylinders at depth two are 100 and 150.

* If any of these six restrictions overlap, save $1/25$ on this cell in the tests of the odd half and quarter 1. The nominal sum including 250 is at least $111/125$. The truncated construction still avoids 100, with total mass at most $19\gamma_5/125$. Thus the shorter event bound still holds.
* Otherwise the cylinders of 100 and 150 are disjoint inside the fifth digit, necessarily $G$. On all region 0 tests passing the cap check, shorten 70 by one more cylinder using 150. Use the short endpoint with weight $1/2$ on the odd half and its quarters and $1/4$ on other tests. The region 1 bounds stay unchanged.

The [finite check modulo 125](partition.py) fixes the distinct digits of 10, 30, 40 and $G$ by permuting the five first digits. It then considers all [78,125 choices](partition.txt) of 270, 100, 150 and 250 at 5. There are 75,625 with overlap among the six restrictions, leaving at least 19 units of length $1/125$ after including 250. The remaining 2,500 have disjoint cylinders at 100 and 150 in $G$.

## Verification

The [verifier](confirm.py) checks all twelve parity strings in each assignment, including short filenames that cover several strings. The [41 comparisons](replay.txt) use 16 files, 4,509 regional tests, 1,768 double events and 413 sets of widths. The smallest normalized margin multiplied by $10^{15}$ and rounded down is 10,918,766,330.

As a separate check, [recalculate the short endpoint in region 1](direct.py) by subtracting the two contributions at rank one as each enters the order, keeping the original depths. Across 976 tests the [80,652 prices](direct.txt) in 156 distinct requests agree exactly.

From this directory use the [two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional accelerators. Add `--cross` to recompute the short endpoints in Python.

~~~sh
python3 -Bu partition.py
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu direct.py "$NOTE25" "$UPDATE"
~~~
