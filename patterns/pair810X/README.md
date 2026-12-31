# Two possible digits of 810 and a restriction in each ternary branch

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the location of 810](../outer810X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The class at 810 lies in $R_1$. Its digit modulo 5 is that of 30 or that of 100. It cannot agree with 378 modulo 27. If it has the digit of 100, it cannot agree with 126 modulo 9.**

## Bounding the exceptional mass by a conditional measure

Use [the seven placements](../supportDKX/README.md#normalization) and write $i=0,\ldots,7$ for a binary eighth with transformed residue $2i$ modulo 16. In cases `0XL219` and `3XL017` append $r=0,2,4,6$ for the [eighth of 336](../half336X/README.md), at transformed residue $2r$ modulo 16. As in [the location calculation](../outer810X/README.md#comparisons), restrict its price and add one condition at 7 there in $R_1$, truncating the individual count at five in the physical coefficients. In all other cases append 9 and leave this eighth unspecified. Let $s$ be the eighth of 112.

By [the location theorem](../outer810X/README.md), 810 has a private point and lies in $R_1$. Remove 810 just in the calculation. Keep the original mixed prices for the remaining labels since every sublist satisfies the telescope. As in that argument the gap with 810 removed is bounded above by the cost of the private points of 810.

Fix one test in $R_1$ with caps $d/1000,e/1000,f/1000$ at 5, 7 and 11. At fixed binary and ternary coordinates and a value of 5, suppose there are at least $b$ active individual requirements of exponent one at 7, with $b\le 7$. In the [pair construction](../rederive339/README.md#pair-loss), take the forbidden set at 7 enlarged to the sum of all individual lengths there, capped at one. This is possible even for coincidences, as the actual union has at most that length. The sum is the quantity used in the loss bound. The [intersection improvement](../pair555T/product.md#local-bound) allows the same enlargement. The [enlarged event construction](../six/events.md#suppression-order-and-events) retains every original requirement, and [the trimming for 462](../charge462V/README.md#a-nonnegative-cap-on-pair-mass) only reduces the measure. Thus the conditional mass on the whole pair is at most

```math
L_e(b)=\min\left(1,\frac{1000(7-b)}{7(1000-e)}\right).
```

Indeed the surviving rows have uniform length at most $(7-b)/7$ and their marginal density is bounded by $1000/(1000-e)$. This bound precedes averaging out any auxiliary variables. It also holds for the measure of the exceptions. If the individual sum reaches one we may use the zero measure on the pair, as the pair loss bound is then at least one. The statement concerns the mass paid by this calculation. No distinctness of the physical digits at 7 is needed.

At eighth $i$ we may always count the following number of individual requirements in $R_1$.

```math
q_i=1+[i\equiv0\bmod2]+[i=s]+[i=r].
```

They come from 42, 28, 112 and, when marked, 336. We will count at most two further requirements on the relevant exceptional set. These are counts in the full conditional measure. The truncation at five concerns only the coefficients and credit, and does not limit the individual contributions to this separate bound. In particular if $s=r$, on this eighth and the ninth of 378 the six conditions from 42, 28, 112, 336, 126 and 378 all enter the mixed comparison. We keep all six for the enlargement, using the weaker count of five only in the coefficients and credit by monotonicity.

## Three charges for 810

Use $P=\operatorname{lcm}(810,16,125)=162000$. Each compatible eighth allows 25 lifts of 810 to $P$. For a test with binary parameters $(l,u)$ and weight $w$ in $R_1$ bound the exceptional cost by

```math
\frac{1000w}{P(1000-d)}\sum_{\substack{0\le i<8\\ i\equiv u\bmod 2^{l-1}}}n_i L_e(b_i).
```

The first factor uses the marginal at 5. Here $n_i$ bounds the number of available lifts and $b_i$ is a lower bound for individual requirements at 7 on those lifts. All other regions have zero exceptional cost.

* **Digit of 40.** The two eighths 1 and 5 are covered by 40. Use $n_1=n_5=0$ and $n_i=25$ elsewhere, with $b_i=q_i$.
* **Two further requirements.** Use $n_i=25$ and $b_i=q_i+2$. This applies if 810 has the digit of 60, since [70 and 210 both use this digit](../markLeftFV/README.md) and their binary and ternary conditions hold throughout $R_1$. The enlarged event at 7 for the common digit contains the actual event in the selected measure. It also applies if 810 is in the ninth of 378. Indeed [126 and 378 occupy the same third](../ninthX/README.md) and impose their individual requirements throughout that ninth.
* **One further requirement and the common digit $F$ of 100, 150 and 250.** If 810 has this digit and is in the third of 126, use $b_i=q_i+1$ for 126. Use $n_i=24$ on the even eighths and 19 on the odd ones. On all eighths 250 removes one lift. On odd eighths 100 removes five more by [the distinct lifts at 5](../traces250X/README.md).

Each of the three upper bounds falls strictly below the deletion gap for each placement. This excludes every hypothesis in the three cases. Privacy also excludes the digit of 10 throughout $R_1$. The [five distinct digits](../locate270T/quarter.md) now give the conclusion.

## Verification

The [verifier](check.py) uses [eleven new lists](weights.gz) and two lists from the [support calculation](../supportDKX/weights.gz). There are thirteen comparisons with 1,945 regional tests per mode. The margins are rounded down after subtracting the costs and dividing by total test weight, in units of $10^{-15}$.

| Exceptional case | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|
| Digit of 40 | 4127044812 | 4127044812 |
| Two further requirements | 9715268370 | 9715268370 |
| One further requirement and $F$ | 410993118 | 410993118 |

The [audit](audit.py) checks [409,136 address projections and 34,290 physical cells](audit.txt) and reconstructs the capacities from the 135 possible residues modulo 810 within $R_1$. It recomputes the deletion gap by zeroing the price of 810 in each test. The [direct integration](review.py) checks [14,993 prices on 29 distinct clipped tests](review.txt).

Reproduce [the location theorem](../outer810X/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for script in audit review
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
