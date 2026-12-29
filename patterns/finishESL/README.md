# Exclusion of 333T-1110Y-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In [tuple `333T`](../thirds0103/status.md#counting-the-remaining-assignments) **either 352 has an odd residue and a private point, or 448 has an even residue and a private point**.

In particular `333T-1110Y-ESL` is impossible. The tuple records the destinations of 108, 162, 486, 96, 192 and 256 as $(3,3,3,5,5,3)$, where the last coordinate specifies the small parity. In ESL the class at 112 is in the half of 28, 352 is on the small parity and 448 on the large parity. An absent class at either of the last two labels can be assigned the indicated parity.

## Proof

Assume ESL. The [orientation theorem](../loc1110Y/README.md) gives `1110Y`. Call the progressions of 30 and 42 modulo 6 regions 0 and 1, respectively. On the transformed large parity $x=2q$ use even $q$ for the half of 28, quarter 1 for 40 and octant zero for 112. By the [first union comparison](../next180Y/transfer.md) code `000` is impossible. Thus either

* `001` holds, with 180 in region 0 on even $q$ and its third missing the ninth of 270, or
* `110` holds, with 180 in region 1 on odd $q$.

In both codes [750 lies in region 0](../away750Y/README.md). Of the two leaves at 250 and 750, at least one lies in a child modulo 25 of the digit of 100 distinct from the children of 100 and 150. The [large parity calculation](../large600Y/README.md) puts 400 and 600 on the large parity. Their [joint residue comparison with both leaves](../leaves600Y/README.md) will be used in `110`. By [the location calculation for `110`](../move600Y/README.md) and [the one for `001`](../first600Y/README.md), 400 occupies an odd octant and 600 lies in region 0. Moreover [the half at 196](../next196Y/README.md) is even, and 396 occupies odd $q$ in `110`.

### Code 001

The [outside comparison](../out240Y/README.md) and [even octant comparison](../short240Y/README.md) put 240 in region 0 at odd $q$. The [quarter restrictions](../quarter001Y/README.md) force quarter 3 at 240 and allow just quarters 0, 2 and 3 at 600. The [final comparisons](../opposite810Y/README.md) exclude all three, using the charge and additional coverage of 810 in the cases specified there.

### Code 110

The [quarter restrictions](../quarter600Y/README.md) put 600 in quarter 2 or 3 of region 0 and 240 in that region. If 240 is in an odd octant, it and 400 must be in opposite octants of quarter 3. This is [excluded by the ninth of 540 and the twenty-seventh of 810](../odd540Y/README.md). For an even octant, [the comparison away from the digit of 70](../even240Y/README.md) and [the remaining comparisons](../short240Y/README.md) exclude both possible quarters of 600.

### Consequence for private points

This contradicts ESL. If neither private-point alternative in the theorem holds, delete 352 if it is odd and 448 if it is even. Each such class was redundant. When both are deleted, they are disjoint by parity, so these deletions preserve coverage. They also preserve the frame, tuple and hypotheses on 88, 40 and 100. In the resulting cover the surviving or absent labels at 352 and 448 admit the ESL assignment, since [112 must agree with 28](../allT/README.md). This is impossible.

## Index audit

After the shared reductions, take the three pairs of code and half at 396, four even octants at 336, four odd octants at 400 and four quarters at 600. For 240 take one small alternative, eight octants of region 1 and eight of region 0, separating the digit of 70 from its complement in the four even octants of region 0. This gives 21 alternatives. Allow the nine cases of 540 and the two regions inside or outside region 0 at 810 even when their positions are unused.

The [index audit](coverage.py) checks all $3\cdot4^3\cdot21\cdot9\cdot2=72576$ nominal positions against the seven final transcripts. For a test split by digits or children it requires the corresponding complementary comparisons as well. It verifies that every indexed margin is positive and every row is used. It relies on the mathematical reductions above and on reproducing the price calculations. The count concerns this partition alone.

The [audit output](coverage.txt) covers 762 comparisons and 86,698 regional tests including 26,634 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **130,771,994**. After reproducing the linked calculations run `python3 -Bu coverage.py` here.
