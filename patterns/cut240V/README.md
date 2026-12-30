# Locating 240 when 270 has the digit of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). Thus the geometry is `555T`, the word `0100100` and the orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose 270 is in $R_0$ with the digit of 40.

**Then 240 lies in $R_1$.** Both possible digits of 210 are covered together.

## Positions

The [class of 240](../batchDistinctV/README.md#conditional-theorem) is odd and has a private point, so it avoids the odd progression covered by 6. Suppose it is in $R_0$.

Use [quarter 3 for 88](../even88V/README.md#conditional-theorem) and [the same quarter for 352](../even88V/three.md). Put 112 on eighth 0 and 352 on sixteenth 3. Use the same binary tree permutations as there, interchanging sibling eighths and sixteenths in quarter 3 as needed to normalize 352. In region 0 put 270 on ninth 0. In region 1 put 126 on third 0. Keep 336 anywhere on the half of 28 in region 1.

Each tag specifies the eighth of 240, then its digit at 5. The [five distinct digits](../private32V/README.md#conditional-theorem) are those of 10, 30, 40, 60 and 150. The last three are denoted by D, S and F respectively. The digit F is shared with 100.

* On the half of 28, even eighths 0, 2 and 4 suffice. Sibling eighths 2 and 6 can be exchanged freely. The digits of 10 and 30 would give containment of 240, leaving D, S and F.
* In quarter 1 the siblings 1 and 5 are equivalent. Here 40 and 60 also give containment, leaving only F.
* In quarter 3 keep both eighths 3 and 7 since 352 is fixed. Here 60 gives containment, leaving D and F.

These exchanges move all finer unspecified positions with their parents. For eighth $e$ require the transformed residue of 240 to be $0\bmod6$ and $2e\bmod16$. At 352 use $6\bmod16$ for the mixed comparison. Add its condition at 11 in both large regions on the prescribed sixteenth. Keep [the previous comparison](../even88V/README.md#prices-and-physical-cells) elsewhere in region 1, using the union at 5 and the rectangle of 462. Keep the [weighted test in region 3](../fifth180V/weighted3.md).

## Physical comparison in region 0

Start with the nominal lengths in [the quarter theorem](../quarterDistinctV/README.md#proof). Add 200 thousandths at 5 on eighth $e$ for 240. The following deletions are measured in the same units.

* On quarter 1 of ninth 0 delete 200 for the repetition of 40 by 270.
* In D delete 200 on eighth $e$ of ninth 0, where 240 and 270 occupy the same row. This eighth is outside quarter 1.
* In F delete 40 on eighth $e$ throughout, since 240 covers the lift of 150. Delete another 40 there if $e$ is odd because 240 also covers the lift of 100.

Write $s$ for the sum deleted and $a$ for the remaining length in thousandths. At each cap $d/1000$ in region 0 we have $d\le448\le a$. Use the [duplicate comparison](../place240V/README.md#overlaps-on-the-ninth-of-270) with credit

$$
\frac{s+(a-1000)_+}{1000-d}
$$

per cell of measure $1/864$. Keep the nominal 5-singletons in mixed prefixes and disable the earlier pooled correction. At $a=1008$ all five full rows occur, so the high and pure terms are zero.

The [digit of 70](../cut40V/README.md#conditional-theorem) is S. Omit 70 wherever the class of 60 is active, and in case S also on eighth $e$ where 240 covers its entire trace. In these cells retain the ordinary separate high factors, and in the pure term use [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) $(1000-a)_+/(1000-d)$ at 5 multiplied by the two remaining widths at 7 and 11. In particular keep the contributions of 28 and 112 whenever active. Elsewhere use the ordinary single mark of 70 with the length at 5 capped at 800.

## Mixed prices of the shortened class at 70

Every test in region 0 lies in a single half. When the test misses the remaining support of 70, the order puts it last and its price is set to zero. A test contained in that support uses the ordinary prices. The only other possibilities occur in case S, inside the half of 28.

In the quarter containing $e$, the support after deletion has binary length $1/16$, so use binary depth 4 at 70 in [interval compression](../rederive339/README.md#compression-and-one-hand-calculation). In a test on the whole half, the support has length $3/16$. The compressed interval occupies all ranks at least 3 and half the strip of exact rank 2, the interval from $1/8$ to $1/4$. At each ternary rank every other compressed label has constant activity on this strip. Therefore, [as for three quarters](../sixQuarters/README.md#three-quarters-in-a-mixed-test), the cost of each prefix is the mean of the costs with 70 at binary depths 2 and 3. The discount at rank zero of 5 multiplies costs involving only labels prime to 5. These are identical on the two halves of the strip, since 70 is divisible by 5. The same strip average of the discount suffices in both computations.

Use the same order in both runs and average the integer upper prices of **every** label, rounding upwards. The projection of 70 to each test is still determined by its original parity. Only its local support changes. As in [the earlier single-eighth calculation](../spot240/README.md#comparison), use four binary strips in the fast evaluator. All fourteen comparisons are positive.

## Verification

The [verifier](check.py) uses 2,315 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur at `4S`. They are 5938209607 in [fast mode](fast.txt) and 5938209609 in [signed mode](signed.txt). The [audit](audit.txt) enumerates 288 placements before choosing the ninth and checks 440,608 projected residues and 45,486 physical cells with multiplicity. There are 25 tests using the two depths and ten using depth 4 for 70. A [direct calculation](split.py) places the interval boundary inside each binary rank and checks all 18,095 individual prices in these 35 tests. The rounded upper bounds exceed a single rounding after integration by one unit in [49 instances](split.txt), with equality in the rest.

With [the same inputs and accelerators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
