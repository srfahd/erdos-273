# The class at 126 must lie with 42 in 555T

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the remaining word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively.

**The class at 126 occurs in $R_1$, has a private point there and differs from 42 modulo 7.** This holds for every orientation and requires no hypotheses about 150 or 210.

## Reduction

The classes at [150](../odd150all/README.md) and [210](../even210/README.md) occur and each lies in one of these two progressions. If 210 lies with 30 apply [the result for region 0](../jointR0/README.md). If both lie with 42 apply [the result for region 1](../bothR1/README.md).

It remains to put 150 in $R_0$ and 210 in $R_1$. Suppose that 126 is absent or outside $R_1$.

1. By [the placement alternative](../pairSmall/README.md) both 280 and 420 are odd and have private points. In particular 420 avoids the progression covered by 6.
2. By [the comparison with distinct digits](../union126/README.md), 70 and 210 agree modulo 5. They differ modulo 7 since 210 has a private point and 70 would otherwise cover it.
3. By [the next two locations](../sameSmall/README.md), 250 is odd and 270 lies in $R_0$.

Thus in the [transformed coordinates](../routes389/README.md#proof) impose residues 0 modulo 6 on 150 and 270, 4 on 210, either 0 or 4 on 420, and anything except 4 on 126, including a nominal small address if absent. Require even parity on 250 and 280.

## Final comparisons

Use the [orientation bits](../even210/README.md#physical-lengths) $s,h,p$ of 40, 60 and 100 relative to 28. For `000`, `001`, `100` and `110` leave 88 at its required parity and use $r=4$ as a sentinel. In the other orientations fix the quarter $r$ of 88. We can interchange the two quarters in the half opposite to 40 by permuting their binary subtrees and carrying along all finer addresses. This fixes the displayed orientations and preserves the geometry since in `555T` the six auxiliary labels are on the small side. Test $r=s,s+2,1-s$. In particular both `101` and `111` use representatives $0,1,3$.

Use binary eighths $q$, ternary ninths $j$ and large regions $z=0,1$. Normalize 270 to $j=0$ in region 0. No other detailed ternary address in that region is prescribed. Use the following lower bounds before marking 70 and 210.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\bmod2=p]+200[q\bmod4=s]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+200[z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

These count 10 and 250, 30 and 150, 100, 40, 60 and 270 at 5, then 28 and 42 at 7 and 22, 66 and possibly 88 at 11. Use [the same grouped calculation](../sameSmall/README.md#comparison) with $g=1+z$ targets on one digit. In region 1 use grouped mixed prices when $2v_7\le1$ and ordinary prices otherwise. Retain the ternary rank averages in region 0. Maximize the combined price of each label at a single projected address.

When $s=h$ take [the overlap correction](../more198Z/README.md#the-overlap-correction) with $d=48+40[s=p]$ from 150, 250 and possibly 100. The five singleton rows there are 10, 30, 40, 60 and 270. No rows are removed, so the correction is $dA+\min\lbrace (200-d)A,dB\rbrace$ in that notation. It already includes the excess over one. When $s\ne h$ we have $1000a\le888$ and take no correction. No further credit is used.

The positive margins contradict the nonpositive bound required of a cover. Deleting a redundant 126 would leave the frame, word and geometry unchanged, so 126 has a private point. Agreement modulo 7 with 42 would put the entire class inside 42, as claimed.

## Verification

The [verifier](check.py) uses 2,012 regional tests in 16 comparisons, 441 with grouped prices. The [audit](audit.txt) checks the reduction of 32 addresses, projected supports, regional prices of pure labels and the physical factors for 378 profiles. The minimum normalized floor in [fast](fast.txt) and [signed](signed.txt) arithmetic is $10669198701$ in units of $10^{-15}$ at `1010`. The smallest floor for `111` is $10898668433$ at `1110` in fast arithmetic.

The weights came from a finite linear program refined with mixed orders from fractional placements. Only the integer weights enter verification. Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [grouped accelerator](../pairedFast/README.md). In this directory run with assertions enabled. Omit `--paired` to evaluate grouped prices in Python.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
