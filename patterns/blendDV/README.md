# Common addresses across three inequalities

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope and result

Under [the hypotheses of the four-position comparison](../batch420DV/README.md#conditional-theorem), each of the 544 price labels has a single transformed address across the three lists, or the class is absent. Keeping this fact for the 532 labels outside the twelve displayed axes rules out **714 additional tuples**. The [screen](screen.txt) leaves 1,408,846 of the 71,124,480 projected tuples undecided. These counts concern the normalized product of choices in that comparison alone.

The [twelve vectors](../batch420DV/vectors.md) show that no nonnegative linear combination of these **fixed** price inequalities can finish even one of the twelve tags by splitting these price addresses alone. They give a concrete test for proposed stronger inequalities.

## Proof of the additional bound

Fix a tag and one of the 54 joint coordinates $u$ of 280, 336, 420 and 462. Keep it fixed throughout the next calculation. Write $b_j(x)$ for the integer score of [row](../batch420DV/cuts.json) $j$ on the projected tuple $x$, including its joint gain. The three rows in order are `placements`, `p` and `q`. Their coefficients are evaluated in fast mode. The normalizing weight $w_j$ is the sum of regional test weights in row $j$.

For a remaining label $m$ let $A_m$ be its current set of permitted addresses modulo $\gcd(m,144)$. Let $f_{jm}(s)$ denote the full cumulative price at address $s$ and $M_{jm}$ its maximum over $A_m$. Use the same price scale $S=10^{16}$ and floor scale $L=10^{13}$. Put

```math
 d_{jm}(s)=\left\lfloor\frac{L(M_{jm}-f_{jm}(s))}{w_j S}\right\rfloor .
```

There are 505 remaining mixed labels and 27 pure labels. Both use the same physical address in the three lists. In particular sorting an upper bound for a pure charge does not change the congruence test for which regional tests bill that class. The pure price itself may depend on $u$. In the [weighted test](../fifth180V/weighted3.py) for region 3 the last parameter 3 is a selector for the whole region. A class which is absent contributes zero price. Every permitted address gives nonnegative price in all three lists, so assigning the same arbitrary permitted address to an absent label is conservative.

By [individual price recovery](../moreRightFV/README.md#recovering-placements), for the same actual addresses $s_m$ in each row, a cover requires

```math
 b_j(x)+\sum_m d_{jm}(s_m)\le0 .
```

For any triple of nonnegative integer weights $t$, multiplication and summation now give the necessary inequality

```math
 \sum_{j=1}^3 t_j b_j(x)
 +\sum_m\min_{s\in A_m}\sum_{j=1}^3 t_jd_{jm}(s)\le0 .
```

The minimum for each label is taken **after** summing over the three rows. Thus a gain can be positive even when every individual minimum is zero. No address gain from the original twelve labels is counted in this extra term. The additional sum is stored in the joint gain at $u$.

The [exporter](export.py) tries all 52 primitive triples of weight sum 2 through 6 in order of sum and then lexicographically. The three original rows come first. A new row is kept if it is the first successful row for at least one tuple. In the [archived table](cuts.json) the three digits of each added row name are its three weights. Fourteen added rows suffice for exactly the same residual masks as the entire search. The 32-bit conversion is checked against every first match in arbitrary precision.

## Limitation of this approach

For each tag the [fixed vector replay](../batch420DV/replayVectors.txt) gives three strictly negative gaps when **all** price addresses are specified. At that tuple the displayed bound is at most the weighted sum of those exact normalized gaps. Indeed all floors are downward and all minima admit the vector. Every nonzero nonnegative weighting therefore fails to exclude the tuple. This obstruction also holds without flooring. It applies to the three fixed comparisons, with their physical coefficients and remaining bounds unchanged. The price vectors do not demonstrate the existence of a covering system.

The [independent audit](audit.py) rebuilds the mixed and pure price vectors using the binary and ternary congruences at one such assignment per tag. It checks [1,028,736 mixed entries, 104,256 pure entries and 7,448 weighted minima](audit.txt) with multiplicity. For the minima it explicitly allows absence. The signs use exact arithmetic.

A [second check](compareMasks.py) recomputes 505 mixed price vectors by congruence at the permitted physical choice `26/10/4`. It evaluates the three original rows by direct sums on the full product, applies all 52 weight triples to the remaining tuples, and compares [every first-match mask](compareMasks.txt) with the bitset implementation. This optional check uses NumPy.

## Reproduction

Use [the external inputs and evaluators](../grouped40V/README.md#verification) and first reproduce [the preceding table](../batch420DV/README.md#reproduction). In this directory, with assertions enabled, run

~~~sh
python3 -Bu export.py "$NOTE25" "$UPDATE" --fast 6 | diff -u cuts.json -
python3 -Bu quick.py "$NOTE25" "$UPDATE" --fast 6 | diff -u cuts.json -
python3 -Bu audit.py "$NOTE25" "$UPDATE" --fast cuts.json ../batch420DV/vectors.json | diff -u audit.txt -
python3 -Bu compareMasks.py "$NOTE25" "$UPDATE" --fast | diff -u compareMasks.txt -
~~~

The [shorter calculation](quick.py) drops all extra pure gains and evaluates mixed prices on one physical choice per tag. The new physical marks at 7 and 11 leave the individual length at 5 and its compressed bands unchanged. The mixed requests depend on those bands, the price order, the geometry and the clipping rule, all fixed for a given test. The choice `04/0/0` is permitted in all tags. The two exports give byte-identical integer rows for this data. Equality after flooring does not imply equality of the unrounded price maxima. Compare both exports again when changing the lists. On an M2 Max the full and shorter calculations starting from the preceding table took 76.39 and 5.71 seconds respectively with six processes.

Choose one [backend](../batch111/computing.md) for the archived table. The CPU check uses only the Python standard library. The other options also use NumPy.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host
sh run.sh cuda --repeat 7
~~~

For the final screen the sums of per-tag medians over seven runs were 0.085591 seconds for CPU bitsets and 0.054072 seconds for Metal on the M2 Max, excluding setup, table generation and validation. The host build of the CUDA arithmetic passed. The CUDA device path targets `sm_89` by default and has not been tested on an NVIDIA device here. Add `--save-residual /path/to/output` to write the exact residual bitmaps and coordinate descriptions.
