# A necessary small placement of 96

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Use the [transformed regions](../routes389/README.md#proof). The large regions 0 and 1 are the images of the progressions of 30 and 42 modulo 6 respectively. The small regions are 3 and 5.

**If 108 and 162 are both assigned small regions, then 96 lies in a small region and has a private point, regardless of the location of 486.** Missing classes at 108 or 162 may be assigned nominally.

If the two assignments coincide at $x$, the [preceding theorem](../by112/README.md#conditional-theorem) already forces 96 into the opposite region $8-x$. Here we treat opposite assignments. We exclude precisely the parts of [geometries](../loss0100/README.md#geometry) `35X` and `53X` where 96 is assigned to a large region. If 96 is absent, give it a nominal large destination and pay its full nonnegative price. A redundant 96 can be removed to reach this contradiction. On either grid, rows can be discarded even if the corresponding class at 108 or 162 is absent.

**If in addition 192 is absent or in a large region, private points of 96 occupy both lifts modulo 192.** Otherwise use 192 on the sole occupied lift and put 96 over the old 192, omitting 96 if 192 was absent. The old 192 was disjoint from 96 since the two regions differed. The nonprivate points of 96 therefore remain covered. This gives a cover with 96 large or missing, contradicting the theorem.

## Calculation

Apply the [row choice](../rows103/README.md#the-remaining-word) for opposite assignments. Remove 108 and 162 in their respective small regions. Keep 96 and 486 in the price list. All 81 rows remain in each large region. Use the [fourteen cases](../more70/README.md#comparison) on each grid and the [full comparison](../full331/README.md#an-additional-discount-off-the-common-digit), keeping every charge of 70 in region 0. No parity split at 112 is used.

The only extra restriction in the [price calculation](../join210/check.py) is on 96. After weighting, maximize over its compatible addresses modulo $\gcd(96,24)=24$. The transformed region of an address $r$ is $3(r\bmod 2)+(r\bmod 3)$. Membership in region 0 or 1 gives exactly the eight addresses $6k$ and $6k+4$ for $0\le k<4$.

The [audit](audit.py) enumerates the 2,048 tuples of assignments to 108, 162, 486, 96, 192 and 256. For each of the two opposite assignments the last four labels have $4\cdot2\cdot4\cdot2=64$ choices under the large restriction on 96. The 128 exclusions are disjoint from the 192 for coincident small assignments in the preceding theorem.

The [verifier](check.py) requires exactly 14 certificates per grid. Each minimum is normalized by total weight, multiplied by $10^{15}$ and rounded down.

| Scope | Tests | Double-event tests | Sets of widths | Minimum | Case |
|---|---:|---:|---:|---:|---|
| [35X with 96 large](35X/replay.txt) | 1,284 | 467 | [682](35X/audit.txt) | 3,961,967,598 | `1010Y` |
| [53X with 96 large](53X/replay.txt) | 1,175 | 448 | [648](53X/audit.txt) | 6,723,955,811 | `1010Y` |

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast --paired` at the end for the [optional integer accelerators](../digit210/README.md#exact-checks).

~~~sh
for grid in 35X 53X
do
  python3 -Bu check.py "$NOTE25" "$UPDATE" "$grid"
  python3 -Bu audit.py "$grid"
done
~~~

The [extension to large destinations of 162](large108/README.md) removes the two small-placement assumptions and also forces 108 to have a private point in a small region.
