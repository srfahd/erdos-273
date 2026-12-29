# Exclusion of Q0 in 333T by tests on single eighths

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `333T`](../loss0100/README.md#geometry). Use [orientation 111](../unionR1L/README.md#locations), with 250 on the large parity, 126 in region 1 and 270 in region 0. Then **112 and 88 cannot occupy the same binary quarter in the half of 28.**

Indeed [the preceding implications](../expand333T/README.md#conditional-theorem) put 198 in region 1 and require 112 on the large parity. Use the [normalization of the last seven cases](../finish555D/README.md#the-last-seven-comparisons) without importing any exclusion for `555D`. The claimed obstruction is precisely case Q0. We do not restrict 180, 330, 336, 378, 396 or 420.

## Physical data

Use the [coordinates and sixteenth calculation](../six/README.md#coordinates). Put 112 on eighth 0 and suppose 88 occupies quarter 0. Choose third 0 for 126 in region 1 and ninth 0 for 270 in region 0. Keep only the region restriction for 198. For 352 use case S if absent or on the small parity and otherwise choose a representative sixteenth $s$. Exchanges within each quarter fixing eighth 0 as a set give the following orbits. Here the local labels Q0 through Q4 index **352**, all within the same branch Q0 for **88**.

| Local case | Sixteenths of 352 | Fast floor | Signed floor |
|---|---|---:|---:|
| S | None on the large parity | 16066542549 | 16066542550 |
| Q0 | 0, 8 | 21754523936 | 21754523937 |
| Q1 | 1, 5, 9, 13 | 27212949920 | 27212949920 |
| Q2 | 2, 6, 10, 14 | 26851238972 | 26851238973 |
| Q3 | 3, 7, 11, 15 | 22900730775 | 22900730776 |
| Q4 | 4, 12 | 611233465 | 611233465 |

Let $I=[t=s]$ in the five large cases and zero in S. Before the common digit of 70 and 210, take the following lower bounds on the individual lengths at 5, 7 and 11.

```math
\begin{aligned}
1000a &=208+240[z=0]+(40+200z)[q\text{ odd}]+200[q\bmod4=1]+200[z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\\[1pt]
11c &=1+z+[q\bmod4=0]+I.
\end{aligned}
```

Here $q=t\bmod8$. For mixed charges use the projection of $2s$ modulo 16 when 352 lies on the large parity. Retain all compatible projected residues on the small parity in S. An absent label can be priced at any such position. The contributions from a label in both large regions are added at the **same** address before maximizing. For the other labels use [the Q0 projections](../q0333T/README.md). In particular the mixed calculation does not require the exact ninth of 270.

Apply the [enlarged event bound](../six/events.md) with $p=r=0$. There is just the common digit with $g=1+z$ targets. The high and pure correction is determined by $J=w_1(B_g-B_0)$ since $7b+g\le6$. For the mixed price, group the two targets in region 1 when $2v_7\le1$. All six base floors are already positive before any additional mixed intersection saving.

## Tests at depth four

Keep [the same deletions in the small regions](../expand333T/README.md#comparison). In a large region we can test the single eighth $q=u$ for any $0\le u<8$. Its binary depth is four, including the parity digit. There are 81 rows of width 16 on the grid of size $256\cdot243$. For an individual label $m$ the count of compatible grid cells is at most

```math
\min(81,243/\gcd(243,m))\,\min(16,256/\gcd(256,m)).
```

Divide by $\operatorname{lcm}(m,256\cdot243)$ before the pure discount. At this depth the two eligible sixteenths have equal length at 5. For high charges use the larger of their two factors, and for pure charges use the maximum as in [the sixteenth compression](../six/README.md#compression-and-verification). The mixed rank band at exact binary rank 3 is empty. The fast price evaluator merges it with the band at ranks at least 4. The verifier checks the histogram before assigning the latter coefficient to both.

For completeness, in the [binary increment argument](../quarter389/README.md#high-charges-on-a-binary-tree) group the terms of valuation exactly 2 by half, exactly 3 by quarter, and at least 4 by eighth. Retain the full conditional rank in the last block and introduce only terms whose valuation has been reached. Use the same order of the eight blocks for all cells and both regions. Their increments are nonnegative, are nondecreasing in the other ranks by increasing differences of the common supermodular functional, and telescope to the difference of the whole charges at ranks 4 and 3. In a single eighth, only its own last block can contribute after the compatible half and quarter. Omitting other blocks decreases the preceding argument of every retained increment, hence gives the required upper bound when replaced by the corresponding whole-list increments. For a shallower test sum over all descendant blocks compatible with its prefix. This gives exactly the address sets in `core.check` and the [weighted elimination](../quarter70/README.md#weighted-comparisons). No independence of the eight high charges is assumed.

## Verification

The [verifier](check.py) uses 795 regional tests, including 175 on individual eighths and 222 with grouped prices. The [independent audit](audit.py) checks all 32 residues of 352 modulo 32, the binary permutations, 188,832 projected residues and 18,486 physical cells with multiplicity. The [fast](fast.txt) and [signed](signed.txt) floors in the table are in units of $10^{-15}$. Each contradicts the nonpositive comparison required for a cover. This excludes the entire branch.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
