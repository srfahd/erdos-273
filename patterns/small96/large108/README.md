# Two compulsory classes in the small regions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [transformed regions](../../routes389/README.md#proof). **Each of 96 and 108 occurs in region 3 or 5 and has a private point.** This holds in the entire remaining word `0100103`, without specifying the destinations of 162, 486, 192 or 256.

When 162 is small, [LSX](../../by112/LSX/README.md) forces 108 small. The [comparison for two small assignments](../README.md) then forces 96 small. When 162 is large, the [00](../../by112/00/README.md) and [01](../../by112/01/README.md) comparisons leave only the four grids below. In each, we exclude a large placement of 96 with 108 unrestricted, and a large placement of 108 with 96 unrestricted. A missing class could have been charged to a large destination. Removing a redundant class would give this impossible absence.

There are two consequences by exchange. For $(m,M)=(96,192)$ or $(108,432)$, if $M$ is absent or in a large region, the private points of $m$ occupy at least two lifts modulo $M$. Indeed, otherwise put $M$ on the only lift containing private points and put $m$ over the old $M$, omitting $m$ if $M$ was absent. The old classes were disjoint by parity. Every nonprivate point of $m$ therefore remains covered. Since $6\mid m\mid M$ and both larger labels are permitted, this contradicts the theorem.

## Calculation

In `0S` and `1S` remove the three rows of 162 in the indicated large region and keep 486 in the price list, restricted to the small regions. In `10` and `11` remove the three rows in region 1 and one row for 486 in the region given by the second digit. If the latter is nested in an already removed row, one more row may be discarded. Apply the [comparison with deleted rows](../../more210/README.md#changes-when-a-large-region-loses-rows) and the [additional discount](../../full331/README.md#an-additional-discount-off-the-common-digit), keeping every charge of 70. All [fourteen orientations](../../more70/README.md#comparison) are used on each grid. No restriction on 112 is needed.

Both 96 and 108 are retained. For the one assumed large the [verifier](../../join210/check.py) maximizes its combined charge over addresses $r$ modulo $\gcd(m,24)$ with $3(r\bmod 2)+(r\bmod 3)$ equal to 0 or 1. For 96 these are $6k,6k+4$ with $0\le k<4$. For 108 they are $0,4,6,10$. The other label keeps all addresses. The [audit](../audit.py) checks these counts, the retained labels, row counts and large-region width comparisons. The minima below are normalized, multiplied by $10^{15}$ and rounded down.

| Assumed large | Grid | Tests | Double events | Sets of widths | Minimum | Case |
|---|---|---:|---:|---:|---:|---|
| 96 | [0S](../0S/replay.txt) | 1,205 | 441 | [660](../0S/audit.txt) | 163,410,756,057 | `1010Y` |
| 96 | [10](../10/replay.txt) | 1,151 | 419 | [629](../10/audit.txt) | 203,572,041,743 | `1010Y` |
| 96 | [11](../11/replay.txt) | 1,168 | 430 | [640](../11/audit.txt) | 124,558,872,249 | `1011` |
| 96 | [1S](../1S/replay.txt) | 1,220 | 445 | [682](../1S/audit.txt) | 51,943,347,182 | `1010Y` |
| 108 | [0S](0S/replay.txt) | 1,129 | 401 | [599](0S/audit.txt) | 390,822,493,801 | `0102` |
| 108 | [10](10/replay.txt) | 1,112 | 388 | [590](10/audit.txt) | 377,093,371,056 | `0102` |
| 108 | [11](11/replay.txt) | 1,143 | 406 | [599](11/audit.txt) | 200,169,809,677 | `0002` |
| 108 | [1S](1S/replay.txt) | 1,187 | 409 | [637](1S/audit.txt) | 146,004,864,887 | `0002` |

These grids contain $256+128+128+256=768$ nominal assignments of the six labels. Each restriction excludes 384 and their intersection has size 192. The union thus excludes **576** and leaves 192 here. Another 192 have 162 small after the preceding comparisons.

## Reproduction

From this directory use the [two external inputs](../../choice389/README.md#replay). The first command inside the loop also accepts `--fast --paired` for the [optional integer accelerators](../../digit210/README.md#exact-checks).

~~~sh
for grid in 0S 10 11 1S
do
  for option in '' --108
  do
    python3 -Bu ../check.py "$NOTE25" "$UPDATE" "$grid" $option
    python3 -Bu ../audit.py "$grid" $option
  done
done
~~~
