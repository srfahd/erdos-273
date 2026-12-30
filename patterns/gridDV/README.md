# Projected addresses of private points and an exchange at 198

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Later result.** The [parity theorem for 250](../endD/README.md) excludes this entire branch. The table here records what the earlier inequalities and the free-grid restriction achieve by themselves.

## Conditional theorem

Assume [the frame and estimates in the comparison at twelve moduli](../batchSmallDV/README.md#conditional-theorem). Thus the word is `0100100`, geometry `555T`, orientation `111`, 150 is in the progression of 30, 210 is in that of 42 and 250 has even residue or is absent. Use the transformed coordinates below. For every label $m$ in the [39 placements](../markSmall60V/README.md#conditional-theorem), its residue modulo $g_m=\gcd(144,m)$ must belong to the [projected table](addresses.txt).

Three consequences at the divisors used in [the combined comparison](../blendDV/README.md) are

| Modulus | Address divisor | Permitted residues |
|---:|---:|---|
| 180 | 12 | 0, 4, 10, 11 |
| 396 | 12 | 0, 3, 4, 10, 11 |
| 448 | 8 | 0, 3, 4, 6, 7 |

**If 396 is in region 3 then 198 lies in a large region and has a private point in each half there.** In particular one cannot have address 5 modulo 6 at 198 and address 3 modulo 12 at 396.

## The small parity

In the [twelve original pairs](../routes389/README.md#conditional-theorem) remove just the seven frame classes at 4, 6, 12, 16, 18, 36 and 72. Translate by one. On the transformed odd parity choose a permutation of the first ternary digit and, in each resulting progression, a permutation of the second ternary digit to obtain the following free grid modulo 144. The [finite check](grid.py) tries all $6^4$ maps per pair. For every pair exactly twelve realize the displayed grid.

* Both large regions are full. They consist of all transformed even addresses with first ternary digit 0 or 1 respectively.
* Region 3 consists of the odd addresses with first ternary digit 0 remaining at 39, 75, 111 and 123.
* Region 5 consists of the odd addresses with first ternary digit 2 remaining at 23, 59, 71, 95, 107 and 143.

Here the region number is $3(x\bmod 2)+(x\bmod 3)$. In particular region 5 has columns 7, 11 and 15 modulo 16 on each of the two rows 5 and 8 modulo 9. Its original progression is 4 modulo 6 for $a_{72}=6,30$ and 0 modulo 6 for $a_{72}=22,46,70$. The two live small regions are distinguished by their numbers of points. These statements agree with the [independent transport to the representative](../routes389/audit.py).

Fix this small-side map once. The interchange placing 30 in region 0 acts only on the transformed even parity. So do the binary digit changes locating 28, 40, 88 and 112, and the ternary digit changes locating the third of 126 and the ninth of 270. Exchange siblings in the corresponding prefix trees and carry finer positions together. The [normalization check](grid.txt) verifies the large-side quarter and eighth choices and the two possibilities for 270 in the region of 126. The ternary permutations act independently on the two large regions. A change at 5 or 7 does not affect a projection modulo 144. All moduli are even, so these changes can be made separately on the two parities. They preserve every congruence partition used for the remaining labels, by extending each permutation of prefixes to its descendants and keeping the other prime coordinates fixed.

In `555T` the row reservations for 108, 162 and 486 concern region 5. The column reservations for 96 and 192 concern region 3, and 256 has small parity. These [reservations](../columns1100/README.md#simultaneous-rows-and-columns) and any sorting or trimming within a price comparison do not relocate a physical address. The same applies to the [weighted test in region 3](../fifth180V/weighted3.md). Only the free grid before all six reservations is needed here.

Each of the 39 classes has a private point. The address of that point belongs to the free grid. Project the entire grid modulo $g_m$, intersect with the previously proved allowed set for $m$ and apply [the exclusion of region 3 for 198](../batchSmallDV/README.md#deductions-and-checks). This gives the table. In particular every small-side private point is 3 modulo 4 in these coordinates.

## Exchanging 198 and 396

Suppose 396 lies in region 3. In the original coordinates every free even integer is 2 modulo 4 because the class at 4 contains the multiples of 4. Thus if 198 is also on the small side, all its private points agree modulo 4. Suppose more generally that all private points of 198 agree modulo 4, on either parity.

Put 198 on the projection of the old class of 396. Put 396 on the old class of 198 restricted to the common residue of its private points modulo 4. This is one class modulo $\operatorname{lcm}(198,4)=396$. The new 198 covers the entire old 396. Each old nonprivate point of 198 is still covered, either by an unchanged label or by the new 198 if it belonged to the old 396. All old private points of 198 belong to the new 396.

The frame, word, geometry, orientation, classes of 150 and 210 and hypothesis at 250 are unchanged. Keep the same normalization on the small parity. The new 198 is in region 3, contrary to the earlier restriction. Therefore both halves contain private points of 198, which must be on the large parity. The [audit](audit.py) also checks the small-side exchange directly for the 5,808 choices of the frame and the two original residues meeting the specified regions.

## Counts and scope

Reusing the [integer inequalities](../blendDV/cuts.json), discard the forbidden addresses at 180, 396 and 448. On the remaining product replace the two axes of 198 and 396 by their ordered pair, omitting `5/3` and adding their two gains in each row. Neither the price maxima nor the three underlying comparisons are optimized again.

| Stage | Projected tuples | Undecided |
|---|---:|---:|
| Original comparison | 71,124,480 | 1,408,846 |
| Projected table | 21,772,800 | 677,832 |
| Exchange included | 20,321,280 | 673,180 |

These counts concern the stated product of projections. The [score calculation](check.py) counts tuples by their vectors of partial scores and discards a partial vector as soon as one score is positive. All remaining gains are nonnegative. The [independent audit](audit.txt) enumerates the full original arrays and checks the filtered result against the [smaller arrays](cuts.json). The [bitset screen](screen.txt) gives the same residual count.

The original [price witnesses](../batch420DV/vectors.md) put 432, 576, 1008, 1152, 1296, 2016, 2160 and 2592 on empty projections in every tag. Those labels have private points. Consequently the original witnesses cannot be the projected addresses of such a cover. Their role in testing the three price inequalities is unaffected.

The [repair](repair.py) replaces empty projections on the small parity by free projections compatible with the table, retaining the region for multiples of 3 and the parity otherwise. In particular it uses five distinct projections for 432, 576, 1152, 1296 and 2592. Neither the physical marks nor the price charged to any label in these tests changes, since small-side tests charge the entire region. The [new vectors](vectors.json) obey the table and exchange restriction and reproduce the same [36 strictly negative ceilings](../batch420DV/replayVectors.txt). These projections do not assert simultaneous feasibility of all physical placements or existence of a cover.

## Reproduction

Run in this directory with assertions enabled after reproducing [the combined comparison](../blendDV/README.md#reproduction). The independent audit uses NumPy. The last two replays use the same external inputs and evaluators as that comparison.

~~~sh
python3 -B grid.py | diff -u grid.txt -
python3 -B grid.py --table | diff -u addresses.txt -
python3 -B check.py | diff -u check.txt -
python3 -B check.py --export | diff -u cuts.json -
python3 -B audit.py | diff -u audit.txt -
sh run.sh cpu
python3 -B repair.py | diff -u repair.txt -
python3 -B repair.py --export | cmp vectors.json -
for mode in fast signed
do
    python3 -Bu replay.py "$NOTE25" "$UPDATE" "--$mode" | diff -u ../batch420DV/replayVectors.txt -
done
~~~

### Checking the same table on a GPU

The [screening backends](../batch111/computing.md) accept this table without modifying the mathematical inputs. Run in this directory.

~~~sh
sh run.sh metal --repeat 7
sh run.sh host --repeat 3
sh run.sh cuda --repeat 7
~~~

In one run on the M2 Max during parallel certificate verification, Metal and the exact CPU bitsets agreed on all 20,321,280 first-match decisions, including the 673,180 residuals. The sums of per-domain medians were 0.0241 s and 0.0398 s respectively. These numbers exclude compilation, table construction and independent validation. The separate host build of the CUDA arithmetic also matched. It does not test NVIDIA device compilation or execution. The later proof of the parity theorem uses the exact regional verifiers independently of this timing experiment.
