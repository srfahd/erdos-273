# Witnesses in each third for three quarters on each side

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Let $A,B$ be the [sets of witnessing quarters](../sixQuarters/README.md#conditional-theorem) and suppose that each has exactly three elements. A third of either progression is a residue class modulo 18 inside it.

**Each third of $R_0$ contains a fibre passing the first test, and each third of $R_1$ contains a fibre passing the second test.** Here the tests are [those on the grid modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid). The witnessing quarters need not be the same in different thirds.

In particular, on one fibre of the [third of 126](../force126T/README.md), **42, 70, 126 and 210 have simultaneous private points**, as do 280 and 420 whenever active on that fibre. Thus 126 differs from 70 and 210 modulo 7. The private points lie on the same binary and ternary fibre and are distinct integers. This conclusion does not assert that the fibre is in the ninth of 378.

## Removing a third

Suppose a third has no witness for its progression. Call this progression $R_d$ and normalize that third to zero by relabelling the ternary branches within it. Keep 150 on $A$ in region 0 and 210 on $B$ in region 1, removing the specified third as well in region $d$. On every fibre with an omission use the corresponding failing test to supply [local choices](../cellGrid/README.md#local-replacement). These replacements require at most one omission per fibre. The other supports are unchanged. Neither the location of 126 nor a digit relation is needed in this comparison.

Use [the physical bounds for six quarters](../sixQuarters/README.md#physical-lengths) with two changes. In region 0 keep the $1/25$ at 5 from 150 only on its retained support. In region 1 mark 210 only on its retained support. Mark 70 everywhere in the two large regions, using ordinary mixed prices throughout. With $j$ the ternary ninth, $q$ the binary eighth and $z$ the region, this multiplies the indicated term for the shortened label by $[z\ne d\text{ or }3\nmid j]$. Sort the eight binary entries within each ninth as in the [rank comparison](../octQ0/README.md#tests-at-depth-four). The three copies of each third coincide. For the mixed discount at each binary rank put the smallest third on the inner ternary strip and the average of the other two on exact rank one. For high charges use the largest third and the average of the two smaller thirds respectively. For pure charges use the largest third or the full mean according to the ternary depth. Take no additional credit.

## Two independent cuts in the mixed comparison

The support of the shortened position in the tested region is a product of a binary set and a ternary set. This remains true on intersecting a binary test with it. Both large regions have full rows, and their projections onto the ternary axis each have length $1/3$. Thus [compression to initial intervals](../rederive339/README.md#compression-and-one-hand-calculation) uses the binary length from the [quarter comparison](../sixQuarters/README.md#three-quarters-in-a-mixed-test) and, when $z=d$, ternary length $2/9$.

On the ternary axis, $2/9$ fills the inner interval of length $1/9$ and exactly half the strip of rank one. In a whole binary test the length $3/8$ similarly fills all ranks at least two and half of binary rank one. The list of other labels is constant in each product of exact rank strips. The shortened position enters on the corresponding fraction of the rectangle, a quarter when both halves are required. For every prefix its ordinary cost is therefore the equal-weight mean over depths one and two on the axes with an intermediate cut. This gives either two or four evaluations, always using the same order.

The discount on the mixed term can vary inside a rectangle. The cost it multiplies uses only the labels coprime to 5. Since both shortened labels are divisible by 5, this cost is identical on every piece. Consequently the same physical average of the discount suffices in every evaluation. Taking differences between successive prefixes gives the same mean for the marginal prices. Round every mean upwards. If a shortened label is absent from the test, move it last and give it price zero.

There are four choices for each omitted quarter and two choices each for the orientation and the omitted third's region. Swapping the binary subtrees at quarters 0 and 2 preserves the hypotheses. The [audit](audit.txt) enumerates 64 choices and 40 representatives. Each has a strictly positive margin, contradicting coverage. The private points follow by applying the [second test](../liftR1/README.md#private-lifts-in-the-progression-of-42) to the witness in the third of 126.

## Verification

A tag such as `111-013-013-1` specifies the orientation, $A$, $B$ and $d$. The [verifier](check.py) uses 6,401 tests in 40 comparisons. There are 1,545 ternary averages, including 138 joint averages. The minimum normalized floors are 2069092748 in [fast](fast.txt) and 2069092749 in [signed](signed.txt) arithmetic, in units of $10^{-15}$, both at `111-013-013-1`. The [independent split](split.py) inserts actual intermediate thresholds into the signed calculation on both axes. It checks 470 different requests. Of 242,990 individual integer prices, [242,872 agree and 118 are rounded upwards by one more unit](split.txt).

Use the [external inputs](../choice389/README.md#replay) and [ordinary evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
