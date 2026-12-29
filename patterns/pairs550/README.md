# Two more exclusions when 108 and 162 occupy region 5

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [two pairs theorem](../extend355/pairs.md). If 108 and 162 occupy region 5, **486 has a private point outside the region of 30**. If it occupies the region of 42, then **256 has a private point and even original residue**.

Indeed the two [six-coordinate assignments](../opposite/coverage.txt) excluded here are

| Name | 108 | 162 | 486 | 96 | 192 | Parity of 256 |
|---|---:|---:|---:|---:|---:|---:|
| `550T` | 5 | 5 | 0 | 3 | 3 | 3 |
| `551D` | 5 | 5 | 1 | 3 | 3 | 0 |

Together with the [exclusion of `550D`](../fine70/short.md), this rules out region 0 for 486 regardless of 256. A redundant class at 486 could be removed and assigned that nominal location. In region 1 for 486 the excluded parity 0 for 256 means odd original residue. A missing or redundant class at 256 could receive that parity too.

## First partition

Use [the fourteen orientation keys and three parity letters](../extend355/README.md#proof-of-the-comparison). A missing 112 may receive code S. The other missing classes may be assigned nominal positions. In these comparisons use the [support bound for unlisted moduli](../tail355/README.md). Use the same binary and ternary deletions as in the [width calculation](../extend355/confirm.py). At resolution $256\cdot243$ the retained widths are as follows. Multiplicity precedes width.

| Tuple | Region 0 | Region 1 | Region 3 | Region 5 |
|---|---|---|---|---|
| `550T` | 80 × 128 | 81 × 128 | 27 × 35 and 27 × 3 | 42 × 47 |
| `551D` | 81 × 128 | 80 × 128 | 27 × 36 and 27 × 4 | 42 × 48 |

The [first verifier](plain.py) checks that the stored files cover each of the 168 cells once except the following. On `551D` it takes the [44-unit correction](../t355/joint.md) for whole and half tests of `1110` containing the quarter of 40. On `550T` only the original excess is used.

| Tuple | Cells excluded at first | Cells still to check | Remaining comparisons |
|---|---:|---|---|
| [551D](551D/replay.txt) | 162 | `1010Y-E`, all four suffixes | [Thirds of 180](../third180/README.md) |
| | | `1111-ELL`, `1111-ESL` | [Thirds relative to 270](../double1111/README.md) |
| [550T](550T/replay.txt) | 156 | `1010Y-E`, all four suffixes | [ESS](../odd180/README.md) and [the other three](../extra180/README.md) |
| | | `1111-ELL`, `1111-ESL` | [Thirds relative to 270](../double1111/README.md) |
| | | `1102-ELL`, `1102-ESL` | [The three alternatives below](#key-1102) |
| | | `1110Y-E`, all four suffixes | [The quarter comparisons below](#key-1110y) |

Every remaining cell has 112 on the large parity in the half of 28. Use [the normalization at 112](../t355/aligned/README.md). In the large coordinate $x=2q$ the class of 112 has $q=0\bmod8$. In keys `1102` and `1110Y`, both 40 and 60 are active on quarter $q=1\bmod4$ of region 0.

## Key 1102

The class of 100 lies in the even half. We do not prescribe any location for 270. On quarter 1 of region 0, the classes at 10, 30, 40 and 60 occupy whole digits modulo 5. The classes at 150 and 250 occupy lengths $1/25$ and $1/125$. Thus the nominal sum is $848/1000$.

* H. If the four whole digits repeat or any covers 150, the overlap is at least $1/25$. Take the [truncated saving](../t355/joint.md#recovering-the-overlap-at-5) of $40/1000$ on just 71 of the 80 rows in the quarter, in the odd half and quarter 1 tests. The remaining length is at least $4/5$.
* Otherwise the four digits and that of 150 exhaust the five possibilities. The [common digit](../full331/README.md#an-additional-discount-off-the-common-digit) $G$ of 70 and 210 differs from the digits of 10, 30 and 40. If 150 has digit $G$ use J, the [shorter interval at 5](../fine70/short.md#the-even-half-of-60). As before only 150 is used to shorten it. The calculation takes weight $1/4$ at depth two for caps at most $448/1000$, supported by 10, 30, 150 and 250.
* If 60 has digit $G$ use G. In region 0, 60 then covers every point of 70 on odd $q$. For the mixed loss omit 70 on that half. This is valid for the physical measure since that digit has zero mass there. The high and pure bounds and the mixed discount on terms prime to 5 are unchanged. In a whole test compress the shortened binary support to depth two, keeping the full ternary support. In an odd half or odd quarter test remove 70 entirely, and in an even test leave it unchanged. The ordinary increasing-differences argument applies to the resulting lists. This changes neither the true address of 70 nor its price in region 1.

## Key 1110Y

Apply [H1, Q1 and Q3](../fine70/short.md#the-odd-half-of-60). Let $Y$ be the ninth of 270 in region 0. H1 saves 40 thousandths off $Y$ on quarter 1 if the four whole digits and the two cylinders of 100 and 150 there overlap. Its 71 retained rows are disjoint from the 8 used for the ordinary excess on $Y$. Otherwise the four digits are distinct and the two cylinders are disjoint in the missing digit. A repetition by 270 gives Q1, with overlap at least 200 thousandths on quarter 1 of $Y$. The missing digit gives Q3, with overlap at least 80 thousandths on quarter 3 of $Y$.

In some Q1 and Q3 cases we use the [physical refinement](mark.py). Partition 180 into either small region or one of the eight choices of a large region, half and third relative to 270 or 126, as in [the nine positions](../third180/README.md#the-nine-positions). In `ESL` with Q3 and 180 in the even half of region 0 in the third containing 270, further distinguish whether 240 is in a small region or at one of the [five normalized octants](../oct240/README.md#addresses) in each large region. Add the compulsory length $1/5$ for each marked label on its specified support, before sorting the discounts, high and pure coefficients. Keep one low address per label across all tests.

In thousandths let $A$ be the new nominal sum at 5 and $s$ the above Q1 or Q3 overlap on its indicated cell, zero elsewhere. Use the saving

```math
 \max(0,A-1000,s).
```

The old overlap persists when adding a label. The total union has length at most one. These two lower bounds can be used by taking the larger. There is no separate excess correction in this version. Whenever the saving is positive, the adjusted nominal length is at least $800/1000$, since Q1 starts at 1088 and Q3 at 888. Thus the same truncation, density and off-digit bounds still apply. The verifier takes the 80 smallest row savings and checks the calculation by a separate expansion. In region 1 there is no such quarter correction. An ordinary positive excess would be treated by the same formula.

## Reproduction

Use the [two external inputs](../choice389/README.md#replay). From this directory run

~~~sh
python3 -Bu plain.py "$NOTE25" "$UPDATE" 551D
python3 -Bu plain.py "$NOTE25" "$UPDATE" 550T
python3 -Bu finish.py "$NOTE25" "$UPDATE"
~~~

The [optional integer accelerators](../digit210/README.md#exact-checks) use `--fast --paired`. Add `--cross` to the accelerated third command to compare the changed mixed prices against Python. The [last calculation](finish.txt) covers 13,824 combinations including the choice of overlap case and addresses before normalization. It checks 48 comparisons with 6,033 regional tests, including 2,220 double events. Its minimum normalized margin times $10^{15}$ rounded down is **1,276,202,193**. The first two runs use 42 and 41 certificates, respectively. The other rows of the partition have their own verifiers linked above.

The [three further exclusions](others.md) force 486 into the region of 108 whenever 256 is absent or odd.
