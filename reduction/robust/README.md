# Row-dependent distortion on the fixed 127-15 placement

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider just the 28 small classes of placement 127-15 in [the search log](../../checks/margins-full.txt). Their phases are specified in [check.py](check.py). Its last four input residues are projections. The full residues at 96, 108, 100 and 196 are 15, 35, 54 and 6 respectively, as recovered by `Placement.full()`. Allow every other admissible class up to largest prime factor 97, with arbitrary residues. For every choice of the additional classes, one of four explicit weighted measures gives escape mass **above 0.01287** through 97. The test stops at that prime. It leaves both the higher primes and other small placements open.

From the repository root, use Python 3.10+ and a C++17 compiler supporting signed 128-bit integers and signed overflow trapping.

    python3 -B reduction/robust/check.py

The [replay](runlog) uses exact fractions for the final comparisons. Floating point suggests payments in the C++ steps. Every choice is assessed with integers, so different proposals may change the final fraction.

## Two extra freedoms

Start from the [six-row argument](../rows/README.md). Hold the residue $r$ modulo 6 fixed when constructing the measure at subsequent primes. Thus both the test weight $`a_r`$ and the distortion multipliers $`c_{p,r}`$ can depend on that residue. This works by applying the distortion comparison separately in each row, then summing. The choice of an address by an actual class stays the same across all tests. The small-prime subtraction $R$ uses [the forest computation](../margin/small.py) with these weights and no distortion through 7.

Use the reference multipliers of the six-row argument. In rows 3 and 5, replace the five multipliers at 11, 13, 17, 19, 23 by the values in `PROFILES` divided by 100. Use weights $(1,0,1,x/10000,1,y/10000)$ for the first two entries $x,y$ of the selected profile. The valuation product $T$ of the six-row argument then has a law depending on the row. Its probability at $T$ divided by its reference probability is a product over earlier primes $p$ with modified multipliers. Each factor is
```math
 \frac{c_{p,r}}{c_p}\quad(p\mid T),\qquad
 \frac{p-c_{p,r}}{p-c_p}\quad(p\nmid T).
```

For the specific moduli $66,78,102$, fix the residue modulo 6, with arbitrary choices for absent classes. The checker covers the $6^3$ combinations and can choose any one of the four profiles independently for each combination. No further digits are prescribed. At the corresponding stage $q=11,13,17$ the term $1/q$ from $6q$ is active in its designated row at every $T$. Higher powers of $q$ have free addresses.

## Prices through 37

The [stage calculation](early.cpp) uses the cofactor types $A=2i$ with $3\nmid i$ and $B=6i$. The sieve and the cutoff $N=10^{10}$ are those of the six-row proof. Candidates without a proof of compositeness stay in the sum. For each type, pool powers as in that proof, except that a prescribed term $1/q$ is kept apart. The weighted shell probabilities are computed by [prices.cpp](../margin/prices.cpp) and multiplied by the row likelihood ratio with upward rounding.

For $T\le J$ use $J=500000$ through 19 and $350000$ thereafter. Let $Z$ be the sum of all free weights, plus $1/q$ if this row has the prescribed term. Set $`L=(1+c_{q,r}(Z-1))_+`$. A free cofactor with weight $w$ has budget at most $`c_{q,r} w`$. Pay any integer amounts within these budgets and pay any shortfall to $L$ unconditionally. Indeed deleting incompatible free terms can decrease the payments by at most $`c_{q,r}`$ times the deleted weight. The sum of surviving payments and unconditional shortfall is nonnegative, so it still covers the positive part. This remains true if the prescribed term itself requires an unconditional payment. Round weighted targets up and capacities down in units $2^{-57}$. As in the six-row proof, sum each cofactor's payments across all states before maximizing over addresses for $i\le2000$. Pool larger $i$ separately by type at each state. Proportional division of a free column's payment over its powers is valid because their relative weights are fixed in the column.

For $J<T\le N$ allow new free addresses at every state. The total weighted cost is convex in the distributions of the free weights of types A and B over the two parities and the six rows respectively. It is bounded by the maximum over vertices of these two simplices. Try each parity for A, then add the largest row increment for B. Keep any prescribed term in place. For $T>N$ compute the two omitted first moments under the reference law, exactly as in the six-row proof. Multiply each by the maximum over rows of $`c_{q,r}`$ times the product of the larger of the two likelihood ratios for each modified earlier prime. Divide by two for A and by six for B, since each address affects at most that fraction of all rows.

## A uniform continuation price

Write $b=(1,0,1,0.94,1,1)$. For every profile the checker verifies
```math
 a_r\prod_{p=11,13,17,19,23}\max(1,c_{p,r}/c_p)\le b_r.
```
For each later stage beginning at 41, condition on all compressed digits at the small primes through 7. Hold each address fixed. The stage hinge is increasing in every earlier valuation from 11 onward, by divisibility, and the survivor indicator of the fixed 28 classes is independent of these valuations. Raise each changed multiplier to $`\max(c_{p,r},c_p)`$, increasing the corresponding valuation in stochastic order. Under this enlarged law every point probability is at most the reference probability times the product in the display. Thus one may pay the reference-law price with weights $b$ for every profile. This comparison precedes the maximization over addresses and preserves the single choice of address across states.

The checker evaluates [grid.cpp](../rows/grid.cpp) with just two substitutions, the weights $b$ and the starting prime 41. The worst margin after maximizing over the four profiles for each triple through 37 is above $0.03102145$. The common price at 41 through 97 is below $0.01815003$ in the recorded run, giving the stated result.

## Separate statistical diagnostic

This step uses the [same Monte Carlo estimator](../margin/README.md#what-is-computed) for primes from 101 to 200000 as the earlier six-row experiment. It requires GMP and the C++ bindings. Run it separately after checking the exact early bound.

    python3 -B reduction/robust/diagnostic.py

The diagnostic reads the recorded early fraction from [runlog](runlog), reloads the same 28 classes from [the old experiment](../../checks/margins-full.txt), recalculates the old six-row price through 97 and compares both margins on one fresh sample. The comparison uses the original weight vector $b$ and reference multipliers throughout the continuation, justified by the preceding pointwise comparison. The four profiles and three prescribed terms change the early bound only. No extra small classes are fixed.

The two margins subtract the same $0.000026$ for truncation and $0.000481$ for the [tail above 200000](../tail/phase.md), as in the earlier experiment. The middle estimate already targets an expression with unrestricted states, so keeping the truncation allowance is conservative. For the scalar tail one can drop the remaining weights and survivor masks after the comparison with the reference law. To see the scalar reduction, let $`A_s`$ denote the active type A load assigned to parity $s$ and $`B_r`$ the type B load assigned to row $r$. Write $`A=\sum_s A_s`$, $`B=\sum_r B_r`$ and $g$ for the stage hinge. By convexity and $g(0)=0$,
```math
 \sum_r g(A_{r\bmod2}+B_r)\le 2g(A)+g(A+B).
```
Indeed the common terms contribute at most $3g(A)$. Add the $`B_r`$ successively starting at $A$ to bound the sum of their increments by $g(A+B)-g(A)$. Dividing by six recovers the scalar comparison, with all addresses aligned at zero.

The [diagnostic output](diagnostic.txt) uses $2^{20}$ trials with seed 12715, one worker and at most 1536 sampled divisors per trial. The printed standard error concerns sampling variation in a dominating estimate. The estimate can have an upward bias from the cap and its sampling error can have either sign. An estimated positive margin leaves the deterministic middle bound open even for this one placement.

On this sample the middle estimate is $0.011119626$ with standard error $0.000027581$. The fixed charges total $0.000507$. The comparison of the two six-row calculations is

| Early bound | Escape through 97 | Estimated final margin |
|---|---:|---:|
| Reference multipliers | 0.009430172 | −0.002196454 |
| Row-dependent multipliers and three prescribed terms | 0.012871432 | +0.001244806 |

The earlier [sample](../../checks/margins-full.txt) gave $0.011157$ for the middle range. Substituting that value instead gives approximately $+0.001207$ here. The change between the two early bounds on a common sample is $+0.003441260$ to nine decimal places.

## Two deterministic obstructions

For this placement, the exact recorded early fraction minus the fixed charges leaves less than 0.012364431626 for the continuation. [Trial division through 997](screen.md) makes the six-row program too expensive even on a subset of the stages. A different [Jensen estimate separating divisors](partition.md) also exceeds the budget, even if it is tested only on certified primes. Both conclusions concern specified upper bounds. Neither gives a lower bound for the cost of the best possible argument.
