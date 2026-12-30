# Trials with 270 on the row of 100 in the progression of 30

Assume [the two-digit setting](../leftCommon40V/README.md#conditional-theorem). Take the digit of 100 and 150 for all three classes at 70, 210 and 270. Put 270 in the progression of 30. This is still possible after the [placement of 270](../exteriorFV/README.md). The following six searches gave **no exclusion**. These trials overlap and do not exhaust the placements. A [subsequent split on 250](../left250FV/README.md) excludes A using different weights. [Counting residues modulo 125](../even250FV/README.md) subsequently excludes B through F together, without specifying the locations of 112, 240, 336 or 352. The [clipping comparison](../roofFV/README.md) gives another proof for F using the original weights.

## Positions

Trial A takes 88 in quarter 1, with 112 and 250 unrestricted. Trials B through F put 88 in quarter 3, 250 in the large regions and 112 on eighth 0. Use the same [binary numbering and individual lengths](../exteriorFV/README.md#comparison). The table records the additional positions. A dash means no restriction.

| Trial | Eighth of 240 with 30 | Eighth of 336 with 42 | Sixteenth of 352 |
|---|---:|---:|---:|
| A | — | — | — |
| B | — | 2 | — |
| C | — | — | 3 |
| D | 4 | — | — |
| E | 3 | — | — |
| F | 3 | 2 | 3 |

## Diagnostic

On the ninth of 270 in region 0 remove the trace of 70. There is also a repeated lift of 150, and on odd quarters a second one from 100. Count their lengths as in [the singleton savings](../leftCommon40V/README.md#lengths-in-the-progression-of-30), using zero high and pure terms at length at least one. Keep the pair at 70 and 210 active in region 1. In region 0 use [the shortened ternary interval](../ninthFV/README.md#ternary-compression-and-prices) on 70 alone. Apply the lift reduction only when the cap at 5 is no greater than the baseline length on the whole half. Use [four binary bands](../spot240/four.py) in fast mode since a specified eighth of 240 can distinguish the last two bands.

The [integer lists](weights.gz) come from four rounds of exploratory linear programming. The [replay](check.py) recomputes 1,198 tests with multiplicity. For A, a preliminary experiment used a lift reduction even where the cap was 248 thousandths and the baseline was only 240. The positive floating point result of that experiment was discarded. With the cap restriction the [signed floor](signed.txt) for A is $-6205608887$ in units of $10^{-15}$. Even combining all three positions in F leaves a negative margin. See also [the second evaluator](fast.txt). A negative value for a trial list gives no lower bound on what another choice of weights can achieve.

Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
