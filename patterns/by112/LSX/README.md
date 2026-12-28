# Excluding geometry LSX

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [transformed regions](../../routes389/README.md#proof). **It is impossible to assign 108 to a large region and 162 to a small one.** The [geometry `LSX`](../../rows103/README.md#the-remaining-word) comprises $2\cdot2\cdot4^3\cdot2=512$ nominal assignments. The two large regions are 0 and 1, the small ones 3 and 5. The destinations of 486, 96 and 192 and the parity of 256 are unrestricted.

## Comparison

Keep the full [domain after the frame deletions](../../columns1100/confirm.py). In particular all 81 rows have width 128 in each large region. Both 108 and 162 stay in the price sum, as do 486, 96, 192 and 256. The [price calculation](../../join210/check.py) maximizes the weighted charge of a label $m$ over a single compatible residue modulo $\gcd(24,m)$. For 108 and 162 these moduli are 12 and 6. Keep the four residues $0,4,6,10$ modulo 12 for 108 and the two residues $3,5$ modulo 6 for 162. In these transformed coordinates the allowed small residues modulo 6 are 3 and 5. This enumeration combines contributions to a label from all tests before maximization.

Use the [full comparison with the additional discount at 7](../../full331/README.md#an-additional-discount-off-the-common-digit). In the [fourteen cases](../../more70/README.md#comparison) split `0102`, `0112` and `1010Y` by the [parity of 112](../README.md#calculation), keeping 112 unrestricted elsewhere. This is a restriction on the price maximum alone. It uses no compulsory length from 112. In particular all choices of 198 and 270 remain allowed in `0102` and `0112`. Case `1010Y` places 198 in region 1 and 270 in region 0.

The [replay](replay.txt) covers 1,382 tests in 17 certificates. The [audit](audit.txt) covers 723 sets of coefficients and counts 526 tests using the double event. The minimum normalized lower bound is 1,674,361,134 in units of $10^{-15}$ in `1110Y`. The next smallest is 1,705,467,506 in `0102-L`. All cases give contradictions.

## Consequences

* **If 162 is small or absent, 108 is small with a private point.** A missing 108 can be assigned a large destination. Removing a redundant 108 produces the excluded absence. By the [comparison at 96](../../small96/README.md), 96 is then also small with a private point.
* **If 108 is large or absent, 162 is large with a private point.** The same removal argument applies. If it lies in region 0, [486 is small with a private point](../01/README.md).

The two private-point assertions give exchanges. In the first situation, if 432 is absent or large, private points of 108 occupy at least two lifts modulo 432. In the second situation, if 486 is absent or small, private points of 162 occupy at least two lifts modulo 486. Indeed let $(m,M)$ be $(108,432)$ or $(162,486)$. Both larger moduli are permitted since 433 and 487 are prime. The old classes, when both present, are disjoint by parity. If the private points of $m$ lie on a single lift, put $M$ there and place $m$ over the old $M$, omitting $m$ when $M$ was absent. All nonprivate points in the old class of $m$ remain covered. This gives a cover contradicting the corresponding assertion since $6\mid m\mid M$.

## Reproduction

Use the [two external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by appending `--fast --paired` to the first command.

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" LSX
python3 -Bu ../audit.py LSX
~~~
