# The final sixteenth in 553T for orientation 101

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, [geometry `553T`](../loss0100/README.md#geometry) and [orientation `101`](../traceOneFull/README.md#proof). **Then 70 has a private point in each of the progressions of 30 and 42 modulo 6.**

## Proof

Write $R_0,R_1$ for these progressions respectively. The [private point in $R_1$](../near0100/README.md) is known. Suppose there is none in $R_0$. Use [agreement at 5](../other553T/README.md), [the placement of 270 in $R_0$](../side101/README.md) and [the binary reduction](../right101/README.md). In the remaining case `Q3A3` both large diagrams still have 81 full rows. Apply the [ten comparisons for this sixteenth](../finish101/README.md) with the same normalizations, mandatory labels and addresses. The intersection credit in region 1 uses these same physical bounds.

The [verifier](check.py) uses the actual [small-region diagrams for `553T`](../other553T/README.md#proof), recomputing all charges and masses. Reuse seven multiplier files from `555T` with three new files for G, `02` and `12`. The [audit](audit.txt) checks 56 nominal placements, 314,720 projections and 20,034 physical cells with multiplicity. There are 1,225 tests, including 286 local omissions of 70 in region 0 and 310 grouped prices in region 1. Both the [fast replay](fast.txt) and the [signed replay](signed.txt) give a least normalized floor of 11326059533 in units of $10^{-15}$ in case `11`. The positivity contradicts the nonpositive comparison required for a cover and proves the private point in $R_0$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). In this directory run with assertions enabled. Omit `--paired` to use the Python grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~

The independent [integral calculation](integral.py) evaluates the two enlarged target lengths on each subinterval where the indicators are constant. It checks all twenty intersection credits, including those for `555T`, using rational arithmetic and only the local weights and tables.

~~~sh
python3 -B integral.py | diff -u integral.txt -
~~~
