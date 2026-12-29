# Locating 270 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 28 agree modulo 4. Then **270 lies in the progression of 30 modulo 6**. Its digit modulo 5 differs from those of 10 and 30.

## Proof

By [the first restriction on 270](../small270F/README.md), it has a private point and lies in the progression of either 30 or 42 modulo 6. By [the location of 198](../one198F/README.md), 198 belongs to the latter progression, region 1.

Apply the same physical bounds and prices as in that calculation, now with both 198 and 270 in region 1. In each of the nine tuples the two possible halves of 100 give keys `0101Y` and `0111Y`. The suffix `Y` restricts the address of 198 to region 1. Include the length of 270 on its ninth in region 1 and maximize the high and pure bounds over its relative positions with respect to the third of 126. Leave the address of 112 unrestricted on its large parity and those of 352 and 448 entirely unrestricted. No physical length of 112 or 198 is used.

All 18 margins are positive, contradicting the nonpositive bound required of a cover. This proves the claimed progression. Agreement of 270 with 10 or 30 modulo 5 would now imply containment and contradict its private point.

The remaining keys when 40 agrees with 28 modulo 4 are **`0100Y` and `0110Y`**. This calculation makes no claim that either is attainable.

## Consequences for private points

Write $P$ for the private points of 270. Take $m=540$ or $810$. If $m$ is absent or outside region 0, $P$ must occupy at least two lifts modulo $m$. Otherwise put $m$ on the sole occupied lift and extend its former class to 270, dropping 270 if $m$ was absent. The old class at $m$ was disjoint from 270. This preserves the hypotheses and contradicts the proved location or necessity of 270.

Suppose further that the present classes among 540 and 810, if any, project modulo 270 to a common residue outside region 0. Then **each of the two lifts modulo 540 contains private points of 270 in at least two different lifts modulo 810**. Indeed, otherwise put 540 on the other lift and 810 on a lift containing all private points in the first. Extend both former classes to their common residue at 270, or remove 270 if both were absent. This covers $P$ and leaves every other point of the old class of 270 covered by unchanged labels. Again the hypotheses are preserved. In particular at least four distinct residues modulo $\operatorname{lcm}(540,810)=1620$ are occupied by $P$ in this situation.

## Reproduction

The [verifier](verify.py) uses 18 vectors and 1,219 regional tests, including 507 grouped events. The [transcript](replay.txt) reports the tuple, key, regional test count, grouped event count and normalized margin scaled by $10^{15}$ and rounded down. The minimum is **11,517,900,000**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
