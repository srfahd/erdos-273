# Two possible digits of 270 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../moreRightT/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `111`, the witness sets are `023` and `0123`, and 270 lies in the progression $R_1$ of 42.

**The digit of 270 differs from 40 modulo 5. Consequently it is either the digit of 30 or that of 100.**

## Proof

Suppose 270 has the digit of 40. Use the same [placements and mixed supports](../meet270T/README.md#proof) with the three representative quarters of 88. Write $Y$ for the ninth of 270 in region 1. In that region the two classes at 270 and 40 both act on quarter 1 of $Y$. On each such fibre they exclude the same row at 5. Keep the original digits in this region.

Use the physical lengths in [the common digit comparison](../meet270T/README.md#proof) before any shortening. Mark 70 throughout, and 210 and 330 in region 1. Apply [the ordinary joint bounds](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$. The only change is on the fibres where the two rows coincide.

### Counting the duplicated row once

On these fibres let $A$ be the sum of singleton lengths at 5 in the complete physical list, counting both rows and including optional labels. Its compulsory part is $a=648/1000$. In the physical construction use
```math
A'=A-1/5,\qquad a'=a-1/5=448/1000,
```
since dropping one copy leaves the forbidden set unchanged. Use $a'$ in every physical calculation including the bands of $H_5$, the event widths, the high and pure bounds and the mixed intersection credit. In particular the band at rank zero uses $H_5(a')$ even if the change crosses the cap.

In the algebraic mixed bound on prefixes keep both original labels. To justify this, compare the complete physical list after the removal and before binary and ternary compression. First use the ordinary mixed bound and intersection credit for the shortened list. Every suppressed width $w_i(A')$ is at most $w_i(A)$ by [the suppression formula](../six/events.md#suppression-order-and-events). Returning the pair comparison intervals to the original lengths can only increase the pair charge. The rank-zero term independent of labels divisible by 5 keeps the physical discount computed using $a'$. Thus restoration incurs no decrease of the pair bound and preserves the credit already taken.

For the singleton term the difference is at least
```math
h_5(A)-h_5(A')\ \ge\ h_5(a)-h_5(a'),
\qquad h_5(x)=\gamma_5(x-\delta_5)_+,
```
by convexity and $A'\ge a'$. Add the right-hand side to the mixed credit. This is a comparison on the complete list. It does not assert duplication on a prefix that lacks one of the two labels.

Use [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378, performing all changes before sorting. The bands at 5 are independent of the representative since 270 singles out just one ninth there. Take the extrema separately in each test. The three positive margins exclude agreement with 40. The [previous restriction](../meet270T/README.md#conditional-theorem) now leaves the two stated digits.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 351 regional tests including 79 grouped tests. The minimum floor in units of $10^{-15}$ is 208823826 at quarter 3 of 88 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the singleton credit.

Use the [same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
