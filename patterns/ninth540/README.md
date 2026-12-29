# The ninth of 540 in the last sixteen positions on 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4 and 270 lies in the progression of 42 modulo 6. Then **`333T` is impossible**.

By [the comparison in the region of 42](../oddTwins1111/README.md#conditional-theorem), 180 lies in the progression of 30 and agrees with 28 modulo 4. Thus [the last address restrictions](../evenTwins333/README.md#conditional-theorem) apply. Retain the same region labels, physical sums, discounts, grouped event in region 1, tail estimate and comparison F. On the transformed large parity $x=2q$ the position of 180 is `000` and the parity string is ESL. In particular 750 lies in region 0, 196 is on even $q$ and 396 is in region 1 on odd $q$. The remaining sixteen pairs consist of an even octant $v$ at 336 in region 1 and an odd octant $j$ at 400.

## Placing 540

The factorization $540=4\cdot27\cdot5$ specifies one half $h$ of $q$ and one ternary ninth $Y$ in a large region. The compatible price address is a residue $r$ modulo $\gcd(24,540)=12$. Take one common address across all tests.

* In region 0, $r=6h$. For each half distinguish $Y$ inside or outside the third of 180. Normalize that third to zero, then use ninth 0 or 1 respectively. All other retained physical sums in region 0 are independent of the ninth.
* If $j=1$ or $5$, group all addresses outside region 0. Take the maximum charge over $r=3,4,5,9,10,11$ without adding a length from 540.
* If $j=3$ or $7$, distinguish the small regions together, $r=3,5,9,11$, from region 1. In region 1, $r=4+6h$. For each half distinguish equality or inequality of $Y$ with the ninth $X$ of 270.

Absence or a class hitting no retained region may be assigned the outside or small alternative. This places 540 in five cases per pair for $j=1,5$ and nine for $j=3,7$. The [verifier](verify.py) checks exhaustion modulo 108, including both the binary and ternary components.

## Physical calculation

Where a large position is marked, add $200$ to the sum at 5 in thousandths precisely on its half and ninth. The term is an individual length even when digits coincide. Use this addition in both the [mixed discount and excess](../double1111/README.md#widths-for-the-two-ternary-marks) and the high and pure terms. The [count of forbidden children off the common digit](../twins1111/README.md#the-last-comparisons) continues to use the previous labels only.

In region 0 the resulting sum in thousandths is

$$
456+240[q\text{ odd}]+200[q\equiv1\bmod4]+40[q\equiv j\bmod8]
+200[q\text{ even},\,y\equiv0\bmod3]
+200[\text{540 marked here},\,q\equiv h\bmod2,\,y=Y].
$$

In the marked odd half the two octants $q=1,5\bmod8$ have excess 96 on $Y$, raised to 136 in the one that contains 400 if $j=1$ or $5$. There is no other excess. These terms enter the demand with the same cap denominator as before. For the high and pure coefficients sort the binary values within each ninth, compute the mean on the indicated binary ranks and sort the nine means. Each ninth comprises nine rows, so the pure average uses all nine values and the outer high average uses the smallest six. The inner bound uses the maximum.

In region 1 the mixed sum at 5 depends on the two ninths only through equality or inequality, so take $X=0$ and $Y=0$ or $1$ in the mixed calculation. For high and pure bounds maximize each coefficient over **all** compatible $X,Y$, independently placing 378 on any ninth, and 198 and 396 on any thirds. The [width computation](../odd1111T/verify.py) uses `ninth=True` only for 540 in region 1. This marks one ninth instead of one third, with no length for 180 in this region. At $X=Y$ both 270 and 540 contribute in the marked half. The sum is at most 888 in thousandths.

## Verification

The [transcript](replay.txt) uses 18 vectors in 112 comparisons. The 14,492 tests include 3,618 double events. The smallest scaled margin is **395,332,662**. Every comparison contradicts the required nonpositive margin for a cover, proving the exclusion.

Each reuse recomputes the charges and physical bounds. The output starts with $j$, then the group, half and ninth flag at 540. The triple $(0,-1,-1)$ denotes the unsplit outside case and $(3,-1,-1)$ the small regions. Otherwise the group is the large region and the flag is zero for membership in the third of 180 or equality with the ninth of 270, according to region. Each row then gives the tuple, string, method, $v$, number of tests, number of double events and normalized margin multiplied by $10^{15}$ and rounded down.

Run here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators. Add `--cross` to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

See the [independent expansion](audit.md) for a separate check of the physical calculations.
