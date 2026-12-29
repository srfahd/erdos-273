# Reaching region zero for 270 in 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `333T`](../loss0100/README.md#geometry). Then **the orientation is 111, 250 has the large parity, 126 and 198 are in region 1, and 270 is in region 0**. Each of these four labels is needed. By the [previous implications](../expand333T/README.md#conditional-theorem), 112 must also be present on the large parity.

## Proof

Use [the seven orientations and A through E](../unionR1L/README.md#locations) and [the S, L, R split](../common555D/README.md#proof). These partitions only describe the positions of the labels. The comparisons here use the [small-region diagrams for 333T](../expand333T/README.md#comparison).

Six of the new comparisons exclude orientations 000 through 101. Orientation 110 is [already excluded](../expand333T/README.md#cases-and-exact-signs). In 111 we exclude A (250 on the small parity) and B (250 on the large parity with 126 outside region 1). The earlier comparisons exclude C (198 outside region 1 with 126 in it) and L (270 in region 1 when 126 and 198 are there). Finally S excludes 270 on the small parity under the remaining assumptions. A missing label may be placed nominally on the small parity when it is first tested. Thus only R remains.

For $s,h,p$ the three orientation bits, use [the transformed coordinates](../octQ0/README.md#physical-data). Choose the first third for 126 when it is in region 1. In S we use only the region restriction for 198, so that one calculation suffices for both possible thirds of 198 relative to 126. With brackets denoting indicators, the compulsory lengths before the common digit satisfy the following lower bounds.

```math
\begin{aligned}
1000a &= 200 + 240[z=0] + 8[\mathrm{B\ or\ S}]
        + 40[q\bmod 2=p] + 200[q\bmod4=s] + 200z[q\bmod2=h],\\[1pt]
7b &= [q\text{ even}] + z(1+[\mathrm{S}][j\bmod3=0]),\\[1pt]
11c &= 1+z.
\end{aligned}
```

Here the suffix indicators are zero in all six three-bit cases. The terms at 5 use the same labels as [the orientation calculation](../unionR1L/README.md#physical-bounds). The lengths at 7 use 28, 42 and, when specified, 126. Those at 11 use 22 and 66. The other locations are left free subject to the known address restrictions. In particular 88 contributes on the large parity without specifying a quarter.

By [agreement at 5](../unionPortfolio/README.md), 70 and 210 impose $1+z$ targets on one digit. Use the [enlarged event](../six/events.md) with both optional targets switched off. Group 70 and 210 at mixed prices in region 1 when $2v_7\le1$. The physical lengths have $7b+1+z\le5$. Use the [tests on single eighths](../octQ0/README.md#tests-at-depth-four) together with the coarser tests. Each comparison gives a strictly positive floor, contradicting a necessary nonpositive bound for a cover.

## Verification

The [verifier](check.py) uses 853 regional tests, three of them at depth four. The [audit](audit.py) checks the split of 46,080 nominal placements. Of these, 6,804 are covered by the earlier exclusions and 38,952 by the nine comparisons above. The other 324 are in R. The audit checks 283,248 address projections and reconstructs 34,830 physical cells with multiplicity using the [independent coefficient audit](../octQ0/audit.py). See the [fast](fast.txt) and [signed](signed.txt) floors in units of $10^{-15}$.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
