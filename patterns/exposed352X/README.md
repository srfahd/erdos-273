# Private residues at 198, 396 and 660 and a simultaneous deletion

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the support theorem](../supportX60V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

Let $M=15840=2^5\cdot3^2\cdot5\cdot11$. Take the admissible multiples of 11 dividing $M$,

```math
J=\{22,66,88,198,330,352,396,660,880,990,1320,3168,5280\}.
```

* **Deleting the classes at all labels in $J$ exposes at least 141 residues modulo $M$.** A residue counts if at least one integer in it loses coverage.
* **The classes at 198, 396 and 660 have private points in at least 12, 10 and 6 residues modulo $M$ respectively.** The three counts sum to at least 29. A private point belongs only to its own class in the full cover.

The first bound includes shared points. The private counts come from separate deletions. They do not add to the first bound.

## How to charge an exposed residue

Use the [eight comparisons](../supportX60V/README.md#proof) with the placements, normalizations and price restrictions of that proof. These restrictions apply to the **original** cover. The permutations of digits transport residues modulo $M$ bijectively and preserve membership in every class after corresponding transport. We use the same test domains. No member of $J$ occurs in the frame, the row or column deletions, or the pure, unlisted or high charges. The high-stage bounds are those of the original cover.

Let $S\subseteq J$ be the labels to omit. At each test retain the [loss inequality](../rederive339/README.md#2-a-test-and-its-loss-inequality) on the remaining classes with one additional term, the mass still carried by uncovered points. Indeed the measure avoiding the remaining mixed classes is supported on the union of the pure, unlisted and later classes together with the exceptional set. This uses the same higher stages and reference bounds, now with the low test law appropriate to the remaining list.

Write $w_i$ for the weight of regional test $i$, and $d_i,e_i,f_i$ for its caps in thousandths. At fixed binary and ternary coordinates the singleton construction gives marginal density at 5 bounded by $1000/(1000-d_i)$. Conditional on 5 the pair construction gives [marginal density at 11](../rederive339/README.md#pair-loss) bounded by $1000/(1000-f_i)$. Later stages preserve these earlier marginals. Thus even a whole residue modulo $M$ has mass at most

```math
\frac1M\frac{1000^2}{(1000-d_i)(1000-f_i)}.
```

The starting law has full-period normalization. All restrictions to a domain decrease this upper bound. In particular the [weighted test in region 3](../fifth180V/weighted3.md) has pointwise weights at most one.

Since $144\mid M$, a residue fixes $x$ modulo 144 in transformed coordinates. Call a test compatible with $x$ if the region agrees and, on the large parity, its binary restriction holds. Use the entire corresponding region for either small region, even in the weighted test. Thus

```math
L=\max_{x\bmod144}\ \sum_{i\text{ compatible with }x}
w_i\,\frac{1000^2}{(1000-d_i)(1000-f_i)}
```

bounds the combined cost of one residue after multiplication by $M$. Let $G_S$ be weighted demand less all upper charges after omitting $S$, before paying for exceptions. If $N_S$ residues are exposed, then

```math
G_S\le N_S L/M,\qquad
N_S\ge \left\lceil M G_S/L\right\rceil.
```

Each exposed residue is paid for just once in this sum, even if several omitted labels covered it.

## Two choices of deletion

For a single label $m$ among 198, 396 and 660, use the unmodified orders, physical counts and coefficients of the support theorem. None of these three labels enters a compulsory physical count or mark there. The [mixed telescope](../rederive339/README.md#compression-and-one-hand-calculation) bounds every sublist, so the charge for $m$ may be dropped. Add its maximum cumulative price in mass units to the original gap. The points exposed by this deletion are exactly its private points. Take the ceiling separately for each label within each comparison. The minimum of the sums of the three ceilings is 29. The private residues are disjoint between labels since their moduli divide $M$.

For $S=J$ move all thirteen labels in increasing order to the end of each mixed order, just before 70 if that label is omitted on the test. Keep the other relative orders, including the prescription for the [clipped quarter](../small280V/README.md#clipping-on-quarter-1-of-region-0). Recompute prices with these orders and charge zero for every label of $J$. Neither 70 nor 210 is deleted. Keep all the compulsory lengths at 5 and counts at 7. The individual count $c$ at 11 becomes zero on every physical cell because 22, 66 and 88 are removed. Omit also the [mark from 330](../exterior60V/README.md#two-steps), using the unmarked formula of stage A for the physical coefficients while retaining the other address restrictions of the support theorem. No other member of $J$ has a mark there. Recompute the pure and high coefficients with these changes.

## Consequences in the progression of 42

Under the [additional location result for 198 and 396](../nextX/README.md), **each of these two classes has private points in at least three distinct residues modulo 32**. Indeed fixing a residue modulo 32 in either class fixes every coordinate of $M$ except 5. Their odd parity agrees with 10 in the original coordinates, so the digit of 10 at 5 cannot be private. Each such column therefore contributes at most four residues modulo $M$. Also 396 has private points in at least two residues modulo 5, since one digit allows only eight columns in that class.

## Verification

The [verifier](check.py) reuses the [four weight lists](../supportX60V/weights.gz) and checks $J$ by trial division. There are 1,298 regional tests with multiplicity for each calculation. The transcripts display the gap rounded down and $L$ rounded up, both divided by total test weight and scaled by $10^{15}$. The private transcripts display the original gap before adding back each individual price. All counts use exact fractions.

| Calculation | Fast | Signed | Minimum |
|---|---|---|---|
| All thirteen labels | [Joint](fast-joint.txt) | [Joint](signed-joint.txt) | 141 |
| One label at a time | [Private](fast-private.txt) | [Private](signed-private.txt) | 12, 10, 6 |

The [audit](audit.py) checks the changed orders, the [22,320 physical cells and 126,720 residue capacities](audit.txt) with multiplicity. The [price review](review.py) checks [34,122 prices on 66 clipped tests](review.txt) by direct integration. The private comparisons use the [original price review](../supportX60V/review.txt).

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory. Run each comparison in a fresh process.

~~~sh
for mode in fast signed
do
    for stage in joint private
    do
        python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" "--$stage" | diff -u "$mode-$stage.txt" -
    done
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
