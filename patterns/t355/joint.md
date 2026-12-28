# Closing 355T with the original 155 tests

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The six-coordinate tuple `355T` is impossible.** The [first comparison](README.md) reduces this to `1110Y-LSL`. We retain the [155 original tests and all their weights](failed/355T-1110Y-LSL.json). Only the lower bound on demand changes. A [second proof](aligned/README.md) instead uses the position of 112.

## Recovering the overlap at 5

The region of 30 has all 81 rows. In a whole-region test there or a test of the half containing 40, replace the earlier 22 units of saving by 44. Use the same 22 as before when testing the quarter containing 40 alone. The following is the [truncated overlap argument](../quarters1103/octaves.md#how-much-can-enter-a-certificate) in the present setting.

The labels 10, 30, 40, 60 and 270 occupy whole first digits at 5. They are present by the [private-point comparisons](../thirds0103/status.md#restrictions-throughout-f1). On the binary half of 40 the three finer labels 100, 150 and 250 have total length $11/125$. Use eighths of the binary coordinate and ninths of the ternary coordinate. A unit is $1/125$ of the 5-axis in one of these 72 cells. The five whole digits are simultaneously active on both eighths of 40 in the ninth of 270.

* If any whole digits repeat, each of these two cells wastes at least 25 units. Both cells allow this saving since the sum of lengths is 136 units and the truncation threshold is 100.
* Otherwise those two cells waste at least 11 units each. In the other two eighths of the same half and the same ninth, four whole digits remain, missing only the digit of 40. In the two eighths of 40 and any other fixed ninth, four whole digits remain, missing only the digit of 270. Each fine label overlaps the whole digits on at least one of these two pairs of cells. Their base length of 100 units allows at least 11 further units in each cell before the truncation is exhausted. This gives another 22 in total.

In either case we have 44 units for the half and hence for the full region. The proof uses the sum of individual lengths minus the length of their union, so coincidences of the finer labels do not invalidate the lower bound.

To check compatibility with the other prices, let $A$ be the compulsory singleton sum, $O$ its overlap and $a$ the full singleton sum at 5. Write $\gamma=1/(1-\delta_5)$ with $\delta_5\le4/5$. Use the saving $`u=\min(O,(A-4/5)_+)`$. Where $u>0$, the surviving mass $`\gamma(1-a+u)_+`$ is feasible since the union has length at most $a-O$. Its mass is at most $\gamma/5$. The loss is at most $\gamma(a-\delta_5)-\gamma u$. No suppression of a target is needed at such a point. The [additional discount at 7](../full331/README.md#an-additional-discount-off-the-common-digit) has zero bonus there since the outside bound is at least $\gamma/5$. Hence we may subtract this physical saving before compression while retaining the previous high, pure and mixed bounds.

The [verifier](../join210/check.py) doubles only the relevant excess correction. The increment per unit of test weight is

```math
 \frac{22\gamma}{6\cdot72\cdot125}.
```

This is exactly $88\cdot9/(24\cdot81\cdot(1000-i))$ for cap $i=1000\delta_5$. All other tests retain the previous demand.

## Joint check of 240, 420, 88 and 352

The [calculation](joint.py) first computes the new margin even with independent maxima for the four labels. Then it checks the actual joint addresses. Use the transformed addresses of 240 and 420 modulo 24 and 12, respectively, including addresses with no active region. These are the greatest common divisors with 24. Sum the charge of a label over all tests meeting the chosen address before comparing different choices.

For 88 and 352 use original residues $r,s$. The [private points](README.md#conditional-theorem) are even and outside the frame class 0 modulo 4. Thus both residues are 2 modulo 4. Also $s$ cannot be 2 modulo 16. The classes are disjoint, so $s$ cannot equal $r$ modulo 88. There are 66 choices for $s$ and 21 remaining choices for $r$. Their transformed binary addresses modulo 8 are $r+1$ and $s+1$, since the ternary relabeling preserves these binary digits.

There are $24\cdot12\cdot66\cdot21=399168$ combinations. The [exact check](joint.txt) finds positive margins for 374,220 before the correction and all 399,168 afterwards. The compatible pairs for 88 and 352 all have the same joint price in these tests because the small regions are tested whole. Their incompatibility by itself yields no saving here. The decisive gain comes from the overlap at 5. With the original weights the normalized margin, multiplied by $10^{15}$ and rounded down, changes from $-4457855630$ to **72,223,360,562**. This contradicts the assumed cover.

## Reproduction

Use the [two external inputs](../choice389/README.md#replay) and run from this directory. The first command checks the 31 earlier certificates. The next two compare the identical weights before and after the correction. The last checks the [independent binary split](aligned/README.md). Each also accepts `--fast --paired` for the optional integer accelerators.

~~~sh
python3 -Bu check355.py "$NOTE25" "$UPDATE"
python3 -Bu probe.py "$NOTE25" "$UPDATE"
python3 -Bu joint.py "$NOTE25" "$UPDATE"
python3 -Bu aligned/align.py "$NOTE25" "$UPDATE"
~~~
