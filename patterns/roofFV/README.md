# Clipping every optional price on a nearly covered fibre

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional example

Assume [trial F](../pilotLeftFV/README.md) with all its hypotheses and the external estimates used there. In particular 70, 210 and 270 have the digit of 150 at 5. The class of 270 lies in the progression $R_0$ of 30. On the large parity 88 is in quarter 3, 250 is present and 112 occupies eighth zero. In addition, 240 occupies eighth 3 of $R_0$, 336 occupies eighth 2 of $R_1$ and 352 occupies sixteenth 3. **This configuration is impossible.**

This is an alternative comparison for a subcase. It uses precisely the [integer list of the negative trial](../pilotLeftFV/weights.gz). Its purpose is to show a pricing rule that also applies to other placements.

## Clipping lemma

Consider a large-region test with full binary and ternary support within its prescribed binary prefix and region. Fix the low primes 5, 7 and 11. The singleton at 5 is chosen first. A compulsory collection of singleton labels active throughout the test has length $A$ at 5, counted with multiplicity. Suppose

```math
\delta_5\le A,\qquad 1/25\le 1-A\le 1/5 .
```

Write $\gamma_p=1/(1-\delta_p)$ and $m=\gamma_5(1-A)$. A whole ninth $Y$ of the ternary direction may be removed from all optional labels if an additional compulsory singleton of length $1/5$ is active there. In that case include this additional label in the compulsory prefix after the others and take the excess credit $\gamma_5(A+1/5-1)$ on $Y$ exactly once. Without such a ninth omit both this extra label and this credit.

On the test outside $Y$, choose selected mass at 5 equal to

```math
M=\gamma_5\left(1-A-\sum_{i\in I} 5^{-h_i}\right)_+ ,
```

where $I$ is the list of active optional singletons at 5 and $h_i$ their exponents. The union bound leaves enough capacity, even if some singleton sets overlap. There is no need to suppress targets on the full list. The total singleton loss is the compulsory charge $\gamma_5(A-\delta_5)$ plus at most

```math
\sum_{i\in I}\min(m,\gamma_5/5^{h_i}).
```

Indeed the additional loss is $\min(m,\sum_{i\in I}\gamma_5/5^{h_i})$. On $Y$ take zero measure. The compulsory charge there after credit is one.

For every other optional label use the interval length $\min(m,\gamma_5/5^h)$ at 5, including $h=0$. This is valid for the [pair loss at 7 and 11](../rederive339/README.md#pair-loss), since $M\le m$ and every cylinder has at most its density cap. Any enlargement of marked events for another part of the proof must respect the same interval lengths. The resulting comparison uses [initial intervals](../rederive339/README.md#singleton-loss-and-spare-capacity) by increasing differences.

On the strip from $\gamma_5/25$ to $\gamma_5/5$ all optional labels of exponent zero or one have identical truncated support. Every other optional label is absent from that strip. Consequently the entire comparison, including the linear optional singleton charges, is obtained by replacing **every optional exponent** $h$ at 5 by $\max(h,1)$ or $\max(h,2)$ with respective weights

```math
\theta=\frac{1-A-1/25}{1/5-1/25},\qquad 1-\theta .
```

Apply [binary and ternary compression](../rederive339/README.md#compression-and-one-hand-calculation) to the optional labels. With $Y$ deleted, their ternary widths are at most $\min(8/27,3^{-j})$ for original ternary exponent $j$. For any fixed binary rank, the new endpoint $8/27$ occupies fraction $5/6$ of the strip $[1/9,1/3]$. Every label with $j\ge2$ is absent on this strip. Thus use $\max(j,1)$ and $\max(j,2)$ with weights $5/6$ and $1/6$ respectively, simultaneously for all optional labels. Without $Y$ use the original ternary exponents.

The two interpolations act on different coordinates. Multiply their weights and keep the order of the optional labels identical. On each component use the ordinary mixed kernel with no rank-zero discount at 5. All optional labels now have a positive exponent at 5. On every compressed position the first compulsory collection is present, so the cap is already attained by the time the optional labels are inserted. The extra compulsory singleton on $Y$ also has its ordinary linear charge after the first collection. Its price depends only on its own compressed length. Optional singleton increments are linear and all pair increments use increasing differences with no suppression. This proves that each component can be priced by telescoping in the proposed order. The exponents in this construction change only the comparison. The actual residue assignments used in maximizing total prices stay unchanged.

## Application to trial F

Change only the tests contained in quarter 1 of $R_0$ or in eighth 3 of $R_0$. Use the compulsory prefix

```math
10,\ 30,\ x,\ 60,\ 100,\ 150,\ 250,\ 270 ,
```

with $x=40$ in the quarter and $x=240$ in the eighth. Before 270 the length at 5 is $A=888/1000$. The ordinary excess on the ninth of 270 is $88/1000$ before multiplication by $\gamma_5$. This is exactly the credit already counted by the trial, with $a=1008$ and $s=80$ in thousandths. No further credit is used. Even if 240 repeats a row, zero measure on this ninth is permissible because the nominal singleton loss covers it. The two weights at 5 are $9/20$ and $11/20$. Round each component price upwards, then round the weighted mean upwards.

Keep the [physical factors and other rules](../left250FV/README.md#split-at-250) with the extra counts in trial F. In $R_1$, 336 contributes one column on its eighth. In both regions 112 contributes one column on eighth zero and 352 contributes one condition at 11 on its sixteenth. At 7 the count including 70 and 210 is at most six. In $R_0$ on eighth 3 the extra singleton of 240 raises the physical length by 200. This is the only additional singleton. On eighth 4 the trial D change is absent. All tested caps at 5 on the changed tests are strictly less than $800/1000$.

For the previously marked event of 70 outside $Y$, its actual mass is at most $M\le m=112\gamma_5/1000$. We may enlarge it to the whole selected measure. The new comparison permits that enlargement. In particular the pure bound from the trial remains valid. There are no other compulsory columns at 7 on the changed tests. For high charges use one column throughout the selected mass. Equivalently, writing $e=1000\delta_7$, multiply the former positive-rank weight at 5 when the indicator at 7 vanishes by

```math
1-\frac{(1000-7e)_+}{6000-7e}.
```

Zero measure on $Y$ gives zero high weight there. The column multiplier is constant on the test and therefore commutes with sorting.

Use the [retained rank-one saving](../more198Z/README.md#retaining-part-of-the-saving-at-rank-one). At exact rank one of 5 multiply the new positive-rank weight by $9/20$, leaving it unchanged at higher ranks. All these weights are nonnegative and may be compressed before taking a difference. At fixed other ranks the resulting binary bounds satisfy $B_1\ge B_0$. Hence replace the missing width $88\gamma_5/1000$ times $B_1$ in the subtraction by the same width times $B_0$. The former rank-zero coefficient was zero. In the verifier the new relative coefficient for rank zero is the new positive-rank weight times

```math
-\frac{88}{800-d},\qquad d=1000\delta_5 ,
```

because the ordinary rank-zero width is $(800-d)/(1000-d)$. This signed coefficient is applied only to the binary bound after the nonnegative comparisons. The pooling of the high bounds and the unlisted prices are unchanged.

## Verification

The [verifier](check.py) reuses the 173 tests of F. It changes 16 of them. The normalized floors in units of $10^{-15}$ are 1904068872 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [physical audit](audit.py) checks [31,472 projected residues and 2,916 physical cells](audit.txt) with multiplicity, including the signed coefficients. The [direct integration](review.py) evaluates every clipped rectangle and the two-axis maximum without interpolation or either mixed kernel. It checks [8,272 individual prices](review.txt) with 5,238 exact matches and 3,034 excesses by one unit from rounding.

With [the external files and evaluators](../grouped40V/README.md#verification) and assertions enabled, run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
