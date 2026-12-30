# The parity of 280 when the common digit is that of 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the location of 420](../even420V/README.md#conditional-theorem). Thus the word is `0100100`, geometry `555T` and orientation `111`. The progression $R_0$ of 30 modulo 6 contains 150, the progression $R_1$ of 42 contains 210 and the classes of 70, 210 and 60 agree modulo 5.

**Then 280 has odd residue and a private point.** No restriction on the positions of 112, 240, 250, 270, 330, 378 or 420 is needed initially.

## Cases and individual counts

Suppose 280 is even or absent. Give it a small address, of odd [transformed parity](../routes389/README.md#proof). Leave 420 free. Use the [same normalizations of 88, 126 and 270](../even420V/README.md#reduction). The first character of a tag is the quarter of 88 up to symmetry. The second specifies the case for 270.

| Case | Location of 270 |
|---|---|
| X | Small, absent or discarded |
| B | In $R_1$ on the third of 126 |
| C | In $R_1$ on a different third |
| D | In $R_0$ on the digit of 40 or 60 |
| F | In $R_0$ on the digit of 100 and 150 |

The third character is S for a small or absent 250 and L for a large one, originally odd. In `0DL` also specify 112. Use suffix 9 if small or absent. Otherwise use its eighth after interchanging the two eighths within its quarter if necessary. This gives suffix 0, 1, 2 or 3, with transformed address twice that number modulo 16. Transport all finer placements simultaneously. These interchanges preserve the previously specified quarters. Together there are $3\cdot5\cdot2+4=34$ cases.

Use [the physical comparison](../even420V/README.md#physical-comparison) with the following conventions.

* For either choice in D, delete 270 in quarter 1 on its ninth in region 0. Both 40 and 60 are active there. In quarter 3 keep the nominal sum even if 270 repeats the row of 60. The nominal sum is an upper bound on the forbidden length, so one may choose the smaller selected mass corresponding to this sum.
* In L add eight thousandths to the individual length at 5 in both regions without any further deletion. This includes case F on the ninth of 270 in quarter 1, where the nominal length is 1088 thousandths. At length at least 1000 choose zero mass, taking the excess above 1000 as a credit just once. At 808, 880 and 888 there is no mark. Use the high coefficient with length capped at 800 and the pure coefficient with the selected mass bounded by $(1000-a)/(1000-d)$ at length $a$ and cap $d$ in thousandths.
* For a prescribed large 112 count one extra column at 7 on its eighth in both large regions. The total including marks is at most six. Keep 70 on the half of 28 in $R_0$ and omit it on the half of 60. Keep 70 and 210 as a pair throughout $R_1$.

## Clipping on quarter 1 of region 0

Change only tests entirely in this quarter. Apply [the clipping lemma](../roofFV/README.md#clipping-lemma), using the compulsory prefix

```math
10,\ 30,\ 40,\ 60,\ 100,\ 150,\ [250],\ [270].
```

Include 250 only in L and 270 only in D and F. Before 270 the nominal length at 5 is $A=880$ in S and $A=888$ in L, in thousandths. The verifier checks $d<800$. Write $w=1000-A$. In D the nominal increment for 270 on its ninth is canceled by the deletion credit. In F on this ninth choose zero mass. The nominal increment of 200 thousandths, less the credit of $A+200-1000$, then uses exactly the remaining width $w$. These are the credits of the physical comparison above.

Thus everywhere on the test the selected mass at 5 is at most $w/(1000-d)$. As in the clipping lemma, for all optional labels simultaneously replace the exponent $h$ at 5 by $\max(h,1)$ and $\max(h,2)$ with respective weights $(w-40)/160$ and $(200-w)/160$. Retain the original ternary exponents even in F. On the ninth with zero mass every optional event can be enlarged to its original support in the upper bound. The compulsory prefix already attains the cap everywhere, so there is no rank-zero discount in this mixed calculation. Keep 70 last at zero charge. Round both endpoints and their weighted mean upwards.

Keep the pure factors. For the [high comparison](../roofFV/README.md#application-to-trial-f) there is no added column at 7 from 70 because 60 covers it. The original positive-rank weights at 5 already take account of the prescribed 112 when present. The missing width on the rank-one interval at 5 is $(200-w)/(1000-d)$. Applying the [rank-one saving](../more198Z/README.md#retaining-part-of-the-saving-at-rank-one) to the sorted nonnegative bounds gives the relative coefficient at rank zero

```math
-\frac{200-w}{800-d}
```

times the positive-rank coefficient at the same remaining ranks. The old rank-zero coefficient was zero. In F the physical weights on the deleted ninth are already zero at every rank. The signed difference is applied only after sorting.

Every margin is positive, excluding an even or absent 280. Removing a redundant 280 preserves the hypotheses, giving privacy as well.

## Verification

The [verifier](check.py) uses [fifteen integer lists](weights.gz) for 5,587 regional tests with multiplicity. It reuses lists between cases, recalculating prices and physical counts. Both minimum normalized floors, in units of $10^{-15}$, occur in `0DL3`. They are 1592079296 in [fast mode](fast.txt) and 1592079297 in [signed mode](signed.txt). The [audit](audit.py) checks [1,070,048 projected residues and 123,210 physical cells](audit.txt), including the signed factors on 232 clipped tests. The [direct integration](review.py) checks [the individual prices on those tests](review.txt) without the endpoint interpolation.

With the [preceding inputs and evaluators](../even420V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
