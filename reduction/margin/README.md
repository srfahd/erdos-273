# The finite criterion at other placements

**22 December 2026** · written by Claude (Anthropic) at the author's request · no human review

**Status.** A numerical experiment on the [finite criterion](../README.md). The middle range is a statistical estimate and both searches are heuristic. Nothing here is a proof, an obstruction to the criterion, or evidence for a cover.

**Result.** The [placement tested so far](../rows/README.md) is on the favourable side. On the prefixes that were hardest for the [cutoff searches](../../cut/next/README.md) the margin of the criterion is close to zero, and negative for three of the six that were completed. The worst one found is about $-0.0016$ at its best. The tested placement has $+0.0033$. Choosing the multipliers at 11 to 37 separately for each placement [does not change this](#multipliers). It gains at most $0.0013$, the worst prefix stays at $-0.0013$, and the tested placement rises to $+0.0036$. [Fixing ten more classes](#more-fixed-classes) does: the worst prefix then has $+0.0020$ after an adversarial choice of those classes.

## What is computed

For a placement of the 28 small classes and weights $a_r$ on the rows modulo 6, the criterion needs

$$
\text{margin}=R-\sum_{11\le q\le97}D_q-\sum_{101\le q\le200000}D_q-0.000507>0 .
$$

The constant adds the truncation $0.000026$ and the tail $0.000481$ above 200000 from [the phase sieve](../tail/phase.md). The three variable terms are evaluated as follows.

* [small.py](small.py) is [small_exact.py](../rows/small_exact.py) written as a function of the placement and the weights. It returns $R$ exactly.
* [prices.cpp](prices.cpp) builds the price table of [table.py](../rows/table.py) or of [the twelve-row note](../twelve/prices.py) for any placement.
* [early.py](early.py) compiles [grid.cpp](../rows/grid.cpp) and [twelve.cpp](../twelve/twelve.cpp) with the weights read from the command line. The original `grid.cpp` assumes that row 1 has weight zero, in its row list and in the odd parity of large states. The copy removes that assumption. Each total is still a valid upper bound for its stages.
* [middle.py](middle.py) estimates the range 101 to 200000. The bound of [the test note](../test/README.md) is linear in the prices,
  $$
  C=\sum_g\beta(g)F(g)+(\alpha(g)-\beta(g))A(g),
  $$
  with $g$ over the 135 shells and $F,A$ independent of the placement. One sample is drawn with the sampler of [test_rows.py](../test/test_rows.py) at constant prices $1/16$, scored by the unchanged [score.cpp](../test/score.cpp), and reweighted for each price table. It has $2^{20}$ trials with at most 1536 sampled divisors.

[check.py](check.py) requires the pipeline to reproduce the recorded figures for the tested placement.

| Quantity | Recorded | Reproduced |
|---|---:|---|
| $R$ | $0.090806255066$ | equal as a fraction |
| Price tables, six and twelve rows | [prices.txt](../test/prices.txt) and the output of [prices.py](../twelve/prices.py) | identical |
| Stages 11 to 97, six rows | $11274135418847806/2^{57}$ | equal |
| Stages 11 to 37, twelve rows | $8622674315347804/2^{57}$ | equal on this machine |
| Middle range, second tape | $0.010677\pm0.000070$ | $0.010736\pm0.000027$ |

The combined estimate $0.010833$ of the test note averages two caps. Its first tape alone, with 384 sampled divisors, gives $0.010988$. The cap biases the estimate upwards.

## Weights for the tested placement

With six rows the recorded weights $(1,0,0.87,0.9784,0.957,0.8708)$ give margin $+0.001333$. Unit weights give $+0.002129$. With twelve rows in the stages 11 to 37 the two become $+0.003055$ and $+0.003293$. All terms except the constant are homogeneous in the weights, so a positive margin is largest on the boundary of the unit cube.

## Screening the hard prefixes

The cutoff searches leave [21 tuples](../../cut/next/phases.txt) of core, 180 and 210 unresolved at 127, and two earlier diagnostics at 97 and 109. Fix only those 18 classes and use unit weights. The criterion with fewer fixed classes is still a valid test, now for every completion of the prefix. The [screen](../../checks/margins-screen.txt) gives the following.

| Prefix family | Rows of `phases.txt` | Margin with 18 classes |
|---|---|---:|
| `0 1 0 9 2 5 6 29 22 46` | 15 | $-0.0129$ |
| `0 1 1 6 2 3 5 9 27 17 3` | 1, 6, 12, 17, 21 | $-0.0082$ to $-0.0055$ |
| `0 1 1 6 2 3 5 10 17 47` | 2, 11, 14 | $-0.0077$ |
| `0 1 1 6 2 5 15 10 17 27` (109) | | $-0.0076$ |
| `0 1 1 6 2 3 5 2 17 47` (97) | | $-0.0068$ |
| `0 1 1 6 2 3 5 9 27 17 2` | 4, 10, 16, 19 | $-0.0063$ to $-0.0055$ |
| `0 1 0 9 2 5 6 29 22 18` | 8, 20 | $-0.0052$, $-0.0041$ |
| `0 1 1 9 2 5 15 11 14 27` (tested placement) | | $-0.0023$ |
| `0 1 1 9 2 5 15` | 3, 5, 7, 9, 13, 18 | $-0.0016$ to $+0.0008$ |

The tested placement belongs to the easiest family.

## Completed placements

For seven prefixes [search.py](search.py) chooses the other ten classes to make the margin small, and then weights to make it large. A class is chosen among the residues of least $R$ by the value of $R$ minus the stages through 19 minus the middle range, with two passes of coordinate descent. The weights follow by coordinate ascent on the same objective. The final placements are then evaluated in full. The [search log](../../checks/margins-full.txt) and the [twelve-row table](../../checks/margins-twelve.txt) give the following margins.

| Prefix | Unit weights, six rows | Tuned weights, six rows | Best with twelve rows |
|---|---:|---:|---:|
| 127-15 | $-0.004140$ | $-0.002234$ | $-0.001562$ |
| 127-12 | $-0.002342$ | $-0.000591$ | $-0.000418$ |
| 127-16 | $-0.001436$ | $-0.000355$ | $-0.000355$ |
| 127-11 | $-0.001424$ | $+0.000391$ | $+0.000391$ |
| 109 | $-0.001237$ | $+0.000611$ | $+0.000611$ |
| 97 | $+0.000873$ | $+0.002429$ | $+0.002550$ |
| Tested prefix, completed by this search | $+0.003034$ | $+0.003227$ | $+0.004688$ |
| Tested placement as recorded | $+0.002129$ | | $+0.003293$ |

The last two rows calibrate the search. On the same prefix it finds a completion whose margin is $0.0009$ to $0.0014$ above that of the recorded placement, which came from simulated annealing. So the search is the weaker adversary, and the true minimum over completions of the other prefixes is probably lower than this table by a similar amount.

Tuning mostly lowers one weight by about six per cent, which equalizes the largest row prices. Twelve rows gain less at these prefixes than at the tested placement. At 127-16 they cost more than six rows, and the six-row value is kept.

## Multipliers

The multipliers at the primes 11 to 37 were fixed once, for the tested placement. Each placement is refuted separately, so they may depend on it. Both stage programs now read them from the command line. The middle range needs no new sample. Only the laws of the exponents at these eight primes change, so each draw is multiplied by the likelihood ratio of the exponents it contains. [check.py](check.py) compares this reweighting with a sample drawn directly under other multipliers. The truncation and tail constants are not recomputed. Raising a multiplier from $c$ to $c'$ raises every probability of the valuations by at most $c'/c$, and the constant $0.000507$ is multiplied by these factors.

`search.tune_multipliers` moves one multiplier at a time in steps of $0.08$, $0.04$ and $0.02$, alternating with the weights. The [log](../../checks/margins-multipliers.txt) gives the following margins, each with the better of six or twelve rows.

| Placement | Recorded multipliers | Tuned | Tuned multipliers |
|---|---:|---:|---|
| 127-15 | $-0.001562$ | $-0.001315$ | $1.42,1.49,1.46,1.47,1.61,1.55,1.49,1.56$ |
| 127-12 | $-0.000418$ | $-0.000011$ | $1.42,1.51,1.44,1.47,1.55,1.55,1.49,1.56$ |
| 127-16 | $-0.000355$ | $+0.000908$ | $1.42,1.49,1.44,1.47,1.55,1.49,1.49,1.54$ |
| Tested placement | $+0.003293$ | $+0.003643$ | $1.42,1.49,1.44,1.47,1.55,1.55,1.49,1.54$ |

Tuning gains between $0.0002$ and $0.0013$. The largest gain, at 127-16, comes with a further adjustment of two weights. The worst prefix stays negative, 127-12 reaches zero and 127-16 becomes positive. The tested placement keeps its lead. Moving all eight multipliers together shows how little room there is. For 127-15 with six rows the [margin](../../checks/margins-shifts.txt) is

| Shift of all eight | $-0.30$ | $-0.20$ | $-0.10$ | $0$ | $+0.10$ | $+0.25$ |
|---|---:|---:|---:|---:|---:|---:|
| Margin | $-0.0218$ | $-0.0101$ | $-0.0042$ | $-0.0022$ | $-0.0035$ | $-0.0087$ |

Lower multipliers make the middle range cheaper and the stages 11 to 37 dearer, and the recorded values sit at the bottom of the resulting bowl.

A [term by term comparison](../../checks/margins-stages.txt) locates the loss of 127-15. Its free mass is 3% above that of the tested placement and its middle range 2% above. Its stages cost 10% to 15% more at the primes 11 to 31, falling to 1% at 97.

## More fixed classes

The criterion fixes 28 classes and charges every other class by its maximum. Fixing a class instead uses its actual position, which can only help, at the price of more placements to treat. [small.py](small.py) now accepts further classes whose modulus divides the period 1058400. Over each residue modulo 5040 it keeps the set of free states of the four extra digits, so several fixed classes may share a digit. With the original 28 classes $R$ is unchanged as a fraction. [check.py](check.py) compares the free mass, and the gain of single residues of a new class, with a direct count on the whole period.

The next ten admissible moduli inside the period are $150,270,378,400,432,490,540,600,672,700$, with reciprocal sum $0.026$. `hard deeper` adds them in this order to a completed placement. Each takes the residue that makes the margin smallest by the rule used before, and two passes of coordinate descent over the ten follow. The recorded multipliers are used, and the weights are tuned again at the end. This changed them only at 127-12, where it added $0.0014$. The [log](../../checks/margins-deeper.txt) gives these margins, each with the better of six or twelve rows.

| Placement | 28 classes | 38 classes |
|---|---:|---:|
| 127-15 | $-0.001562$ | $+0.002267$ |
| 127-12 | $-0.000418$ | $+0.003327$ |
| 127-16 | $-0.000355$ | $+0.002883$ |
| Tested placement | $+0.003293$ | $+0.005007$ |

For 127-15 a further descent over all twenty classes other than 180 and 210 [changes five of them](../../checks/margins-harden.txt) and leaves $+0.002033$.

The shortfall at 28 classes is therefore not an obstruction to the method. It also shows what the method becomes. Each added class has between 60 and 672 distinct residues, and a placement of 38 classes is one leaf of a very large tree. These numbers follow one adversarial path through it, chosen by a heuristic. A proof would have to branch adaptively and prune, as the cutoff searches do.

## Reading the result

For the parameters of the criterion as stated, with 28 fixed classes, the multipliers of [the criterion](../README.md) and six or twelve rows, there is no uniform slack. A deterministic bound for the middle range at the tested placement would leave the other placements open, and some of them need more than certification. The shortfall is small against $R\approx0.1$, between two and four per cent. Multipliers chosen per placement recover part of it, and not at the worst prefix. Ten more fixed classes recover all of it on the placements tried, so the criterion should be read as the leaf test of a search over small classes and not as one finite check. The experiment did not test weights on finer rows, a sharper payment rule in the stages 11 to 31 where the loss sits, or a sharing rule in the middle range.

## Limits

* The middle range is an estimate with standard error near $0.00003$ and an upward bias from the cap.
* The adversarial search and the weight search are heuristic. Each margin is valid for its placement and weights, up to the sampling error. It is neither the minimum over completions nor the maximum over weights.
* The weights were tuned on the six-row stages through 19 only.
* Seven of the 25 prefixes were completed, and four placements were extended to 38 classes.
* The ten extra classes were chosen after the first 28, which stayed fixed except in the one joint descent.

## Reproduction

From the repository root, with Python 3.10+, C++17 and GMP as for [the test](../test/README.md). Set `EP273_CACHE` to choose where binaries and the sample are kept.

```sh
python3 -B -m reduction.margin.check
python3 -B -m reduction.margin.hard screen
python3 -B -m reduction.margin.hard full 127-15 127-12 127-11 127-16 97 109-18 base
python3 -B -m reduction.margin.hard twelve checks/margins-full.txt
python3 -B -m reduction.margin.hard multipliers checks/margins-full.txt 127-15 repo 127-12 127-16
python3 -B -m reduction.margin.hard shifts checks/margins-full.txt 127-15
python3 -B -m reduction.margin.hard stages checks/margins-full.txt 127-15
python3 -B -m reduction.margin.hard deeper checks/margins-full.txt 127-15 repo 127-12 127-16
python3 -B -m reduction.margin.hard harden checks/margins-deeper.txt "127-15 38"
```

The check takes about four minutes, the screen four, the full run half an hour, and the multipliers and the ten extra classes fifteen to twenty minutes per placement on ten cores. `EP273_JOBS` sets the number of workers of the search.
