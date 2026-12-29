# Location of 126 when 150 and 210 lie in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **If 150 and 210 both lie in $R_1$, then 126 lies in $R_1$ and has a private point there.** In particular its digit modulo 7 differs from that of 42.

## Proof

Suppose 126 is absent or outside $R_1$. Charge it in one of regions 0, 3 or 5, allowing a small region if absent. In the [transformed coordinates](../routes389/README.md#proof) this amounts to forbidding residue 4 modulo 6 for 126 and requiring that residue for 150 and 210. The combined price of 126 is maximized over all allowed residues modulo 18. Keep both 70 and 210 in the mixed list and charge 70 in both large regions regardless of where its private points lie. No location is prescribed for 198, 250, 270, 330, 396 or 420.

Use the [eight orientations and physical lengths](../even210/README.md#physical-lengths) with one change. At every physical position of region 1 add $1/25$ at 5 from 150, before marking the targets. In region 0 there is [one marked event from 70](../even210/README.md#a-single-marked-event). In region 1 apply the [two separate event argument](../twoWeak/README.md#two-ordinary-targets) to 70 and 210. Both impose one digit condition at 7 on the event containing their own digit at 5. Their digits at 5 can be equal or different. Use ordinary mixed prices throughout.

Specifically, in region 1 let $a,b,c$ be these compulsory individual lengths. Write $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ and use the [event widths](../six/events.md#suppression-order-and-events) $w_1(a),w_2(a)$, suppressing 70 and then 210. Since $b\le 2/7$, the cap does not truncate even after imposing both extra conditions. Convexity on this interval permits an additive deduction on the intersection. Put

```math
J=(w_1(a)+w_2(a))\big(H_7(b+1/7)-H_7(b)\big).
```

Use the pure coefficient $(UV-J)W$. For joint rank zero at 5 and 7 use the [signed bound for short parts](../six/events.md#high-and-pure-bounds) to obtain the coefficient

```math
\max\big(0,(U-v_5)(V-v_7)-J\big)
```

before the factor at 11. Keep separate discounts at the other ranks and when a reference width vanishes. No mixed credit or overlap correction is required. The physical data are independent of the ternary position, so use the [same compression and binary comparisons](../even210/README.md#a-single-marked-event).

The [computation](check.py) uses 481 tests over eight orientations. The smallest normalized floors at scale $10^{15}$ are 7,759,668,084 (fast) and 7,759,668,086 (signed), both in `010`. The positive margins contradict the nonpositive bound required of a cover. Removing a redundant class at 126 would leave the frame, word, geometry and placements of 150 and 210 unchanged. This proves necessity. Agreement with 42 modulo 7 would give containment in 42.

## Finding the weights

The exploratory linear program started from the active tests of the [small-150 comparisons](../odd150all/README.md), separately for each orientation. We changed the supports and the physical lengths, keeping the cap triples as initial candidates. For 001 we used a fresh solution of the small-150 comparison, though the proof there already worked with inherited weights. At each iteration we solved the current finite problem, sorted the mixed labels by decreasing fractional occupancy at each binary address and added violated tests for the available cap triples and this order. The first run allowed 126 in any region for up to four iterations. Keeping the generated tests, we then excluded region 1 for 126. Six orientations gave candidate weights within four more iterations. For 101 and 111 we restarted with the active tests from both runs and the initial candidates. Three additional solves in each orientation sufficed.

The floating-point optimizer only proposed weights. We rounded its dual coefficients to integers and retained the nonzero terms. Reproduction starts from those integers. The verifier computes the maximum over eligible addresses after combining the tests, independently of any proposed fractional placement.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
