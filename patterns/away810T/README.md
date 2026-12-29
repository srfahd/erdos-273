# Locating 810 when 540 lies in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` suppose 180 and 540 lie in region 0, the progression of 30 modulo 6, and 280 uses the common digit $G$ of 70 and 210. Then **810 has a private point in region 0**.

## Proof

Use [the position of 540](../g540T/README.md). Write $T$ for the third of 180, $Y$ for the ninth of 270 and $W$ for the ninth of 540. These are disjoint. The last label is active at odd $q$ in $x=2q$ with 28 at even $q$. Place $W$ at ninth 2 in the numbering there. All choices of a ninth outside $T\cup Y$ give the same multiset of rows, and no other mark in this region distinguishes their ternary positions. Use the same physical sums including 540, and keep 400 unrestricted. Use the joint shortening of 70 and 280 on $Y$ and the further omission of 70 on $T$ for odd-half and odd-quarter tests. No omission on $W$ and no overlap credit are needed.

For $540$ charge the residue $x=6\bmod12$. For $810$ consider both possibilities outside region 0. In S take the maximum price for $x=3,5\bmod6$ on the small parity, allowing absence. In R take $x=4\bmod6$ in region 1. In R add $1/5$ to the sum of singleton lengths at 5 on the twenty-seventh of 810 in region 1. Use [the sorted comparison for 27 bands](../bands810T/README.md), setting the half parameter of 540 to $-1$ so that it has no support in this region. The mixed discount sees no other ternary variation at 5 there, so fix the twenty-seventh at zero. For the other bounds maximize after sorting over its positions relative to 126 and 378, together with the four even octants at 336. The three twenty-sevenths within any one ninth are interchangeable.

Each comparison contradicts the necessary nonpositive margin. Deleting a redundant 810 would preserve the hypotheses and allow S.

## Verification

The [verifier](verify.py) checks [eight positive comparisons](replay.txt) with 697 tests, including 257 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **10,449,589,356**. Use [the external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check virtual prices against the direct Python implementation.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
