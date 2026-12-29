# Excluding 331B, 551B, 331O and 551O in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../trim88/README.md#conditional-theorem). A covering with word `0101100` admits **none of the four geometries `331B`, `551B`, `331O`, `551O`**. Together these geometries account for 60 nominal choices of the six labels defining the [partition](../loss0100/README.md#geometry).

## Domains and cases

Write $a=3$ or $5$ for the common small region of 108 and 162, and $`a'=8-a`$. Remove twelve of the widest rows in $a$. The label 486 removes one row of region 1, so that the large regions 0 and 1 retain 81 and 80 rows respectively, all of width 128. Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) with their rule for a miss or overlap.

* For B keep the price of 96, restricting it to $0,1,a$, and leave 192 unrestricted.
* For O deduct eight columns from every row of $`a'`$ for 96 and restrict the price of 192 to $0,1,a$.

The location of 256 is free in both cases. Every retained label pays the maximum of its total weighted price over its allowed projected addresses.

Use the [common digit theorem after row deletions](../unionLossR1/README.md) for 70 and 210. Apply the [binary orientations](../common555D/README.md#proof) directly in these four geometries. Use one comparison for each of the seven orientations other than 111. In 111 the labels A, B and C denote respectively a small 250, a large 250 with 126 outside region 1, and a large 250 with 126 in region 1 and 198 outside region 1. In the remaining cases charge 126 and 198 in region 1. Use the first third for 126. Leave the third of 198 free and omit its physical length throughout.

* S places 270 on the small parity.
* L0, L1 and L2 place 270 in region 1 on ninth 0, 1 or 2. Within each third its three ninths may be exchanged. Each comparison remains valid for any deleted row.
* For 270 in region 0 put it on ninth zero and use the [seven cases at 112 and 88](../finish555D/README.md#the-last-seven-comparisons), prefixed by `b`.

These give $7+3+1+3+7=21$ comparisons per geometry. A missing label may be assigned nominally on the small side. No conclusion specific to another geometry enters the case split.

## Prices with one row missing

Use the [sixteenths and eighths](../octQ0/README.md#tests-at-depth-four) on the large parity. In the notation of the binary orientations write $s,h,p$ for the quarter of 40 and the halves of 60 and 100. Write $q$ for the eighth, $j$ for the ninth, and $I_m$ for the indicator at the specified address of $m$ in the current physical cell. Set $I_m=0$ when that address is left open, or when no individual length at $m$ is used. At 250 use the contribution precisely in the cases with 250 on the large parity. At 126 use it precisely when required on third zero of region 1. Then

```math
\begin{aligned}
1000A &=200+240[z=0]+8I_{250}+40[q\bmod2=p]+200[q\bmod4=s]+200z[q\bmod2=h]+200I_{270},\\[1pt]
7B &=[q\text{ even}]+z+I_{126}+I_{112},\\[1pt]
11C &=1+z+I_{88}.
\end{aligned}
```

For $I_{112}$ use its eighth when prescribed in a large region. For $I_{88}$ use its quarter only in the four `bQ` cases. In each region add the $1+z$ targets of 70 and 210 at their common digit at five, using the [enlarged event bound](../six/events.md) with no marked targets from 330 or 420. The grouped price is used in region 1 if $2\gamma_7/7\le1$. All base margins are positive before adding any mixed intersection credit.

The [row deletion argument](../other210L/README.md#deletions) applies after binary sorting. In any band let $v_1\le\cdots\le v_9$ be the nine high factors before deletion, repeated nine times each. With $d=z$ deleted rows, bound the inner 27 rows by $v_9$ and the remaining $54-d$ rows by the mean

```math
\frac{9\sum_{i=1}^{6}v_i-dv_1}{54-d}.
```

Deleting the smallest entries maximizes this ordered upper list. The outer compressed charge is constant at ternary rank one. For the mixed discount at five reverse the inequalities, using the minimum inside and the largest six ninths with $d$ copies of the maximum removed outside. For pure charges use the maximum when 9 divides the modulus. Otherwise average the largest $81-d$ entries. Each estimate may choose the worst deletion separately.

## Verification

The [verifier](check.py) reuses the weights in [fourB](../fourB/README.md) and [fourO](../fourO/README.md) with every price recalculated for its actual geometry. It needs three local files for `331O` in 111C, bQ0 and bQ2. For `551O` use the 555O weights in bS, bQ0 and bQ2 and the 553O weights in the other cases.

The [audit](audit.txt) enumerates the placements, checks 2,651,040 projected residues, reconstructs the physical lengths from congruences in 6,048 cells and verifies 599 distinct profiles by sorting explicit lists of 81 rows. The [fast](fast.txt) and [signed](signed.txt) runs each use 7,589 regional tests with multiplicity, including 1,762 grouped tests. The minima below are normalized margins rounded down at scale $10^{15}$.

| Geometry | Case | Fast | Signed |
|---|---|---:|---:|
| 331B | bS | 67559117813 | 67559117813 |
| 551B | bS | 61576494468 | 61576494468 |
| 331O | 110 | 4659576438 | 4659576439 |
| 551O | 111C | 11854956082 | 11854956083 |

All 84 margins are positive. Each contradicts the nonpositive comparison required for a covering.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). The saved runs use the optional [grouped evaluator](../pairedFast/README.md). Omit `--paired` to use the original integer calculation for grouped prices. The last two commands independently replay the minimum with that original method.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
