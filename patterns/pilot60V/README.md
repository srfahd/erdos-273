# Diagnostic for the common digit of 60

Use [the two-digit setting](../leftCommon40V/README.md#conditional-theorem) with common digit that of 60. The [18 lists of weights](weights.gz) tested here give **zero positive margins**. They certify no exclusions. This experiment neither proves feasibility nor bounds the best possible result of a different search.

## What was tried

Retain the whole pair at 70 and 210 in the progression of 42. On the half where 60 is active in the progression of 30, it covers the trace of 70. Remove that trace. At a mixed test on this half place 70 last with zero charge. In a whole-region test compress its support to binary depth two. Keep all other mixed prices under [the earlier rules](../grouped40V/README.md#mixed-prices) with these changed supports. Both 112 and 250 have unrestricted positions.

The first character is the quarter of 88 up to symmetry. Use [the previous alternatives X, B and C](../grouped40V/README.md#cases) for 270 outside the progression of 30. For the other three trials place 270 in the progression of 30. Use [the earlier deletion table](../leftCommon40V/README.md#lengths-in-the-progression-of-30) in D and F for the digits of 40 and 100 respectively. In `6` take the digit of 60 and delete the repeated row in both odd quarters on the prescribed ninth.

The archived lists are integer weights from a six-iteration exploratory linear program. The [replay](check.py) recomputes 2,965 regional tests, independently of the search software. The nearest to zero in [signed arithmetic](signed.txt) is `16` with floor $-105784223491$ in units of $10^{-15}$. The [other evaluation](fast.txt) gives the same conclusion. To investigate the unresolved cases, separate the possible eighths of 112 and 240 while keeping the common row of 70 and 210 fixed.

## Replay

Use [the same inputs and evaluators](../grouped40V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
