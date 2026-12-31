# Two live cases of orientation 101 on the CPU and GPU

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Running the experiment

From the repository root, use one of the following commands. The [driver](run.sh) rebuilds the compact table, checks both screens against integer bitsets, and compares both output files against direct sums before removing them. The [rank engine](../rankScreen/README.md) needs Python with NumPy and the platform compiler. The default CUDA architecture is `sm_89` for the RTX 4090. To run on NVIDIA hardware, use a CUDA development environment with `nvcc` and a working driver.

~~~sh
sh patterns/rank100W/run.sh metal
sh patterns/rank100W/run.sh cuda
sh patterns/rank100W/run.sh host
~~~

For repeated screening of just the compact input use the following command, changing `metal` to `cuda` for NVIDIA. The optional file must be new.

~~~sh
sh patterns/rankScreen/run.sh metal --input patterns/rank100W/compact.json --repeat 21 --save decisions.bin
~~~

The CUDA device run is still pending. The [host run](host.txt) exercises the non-device build of the same C++ comparison function. Neither command provisions a machine.

## Experimental scope

Use the hypotheses and notation of [the fifth digit calculation](../spare100W/README.md). In particular $A$ is proper and $G=d_{70}=d_{100}=d_{210}$. Use just **one** of its 35 combinations. The quarter of 88 is 3, the omitted quarter is 0, the ninth of 378 is 0 and the third of 198 is 1. Put 126 on third 0 of region 1 and 270 on ninth 0 of region 0.

The two rows of [the digit table](../choices101W/README.md) under consideration are UWU and FWF, in the order $G,d_{40},d_{100}$. With the [physical calculation at 198](../place100W/README.md#physical-counts) use the following trial inputs in the retained quarters of region 0.

* In UWU, tag `30G10`, 270 has digit U like 70 and 100. On its ninth count the covered lift of 100 where active, and keep one fifth of the usual event width available for 70.
* In FWF, tag `30U10`, 270 has digit U and 70 uses F. Use one forbidden lift from 150, and a second one where 100 is active.

The first list for each tag is its own [trial list](weights.gz). Its base in fast arithmetic at scale $10^{-15}$ is respectively −12517337805 and −39272509318. The other five lists reuse the opposite trial weights and four earlier lists from [spare100W](../spare100W/README.md), [place100W](../place100W/README.md) and [more100W](../more100W/README.md). The [exporter](export.py) recomputes all prices with each tag's own assumptions.

Use the [integer comparison](../batch101W/README.md#proof) with the aggregate physical credit floored separately at scale $10^{-15}$. Project the transformed residues of 112, 180, 240, 280, 336, 352, 396 and 420 onto the respective divisors $\gcd(48,m)$. Each coordinate uses the admissible maximum on its lifts modulo $\gcd(144,m)$. The grid includes nominal addresses for optional labels. The six inequalities are experimental filters. A tuple that passes them can still be impossible. Neither tuple counts nor timings measure progress on the full covering problem.

## Reduction before screening

For each row $r$, let $b_r$ be the integer base and $d_{r,m}(u)$ the nonnegative gain from address $u$ on axis $m$. A tuple is undecided if and only if

```math
 b_r+\sum_m d_{r,m}(u_m)\le 0 \quad\text{for all }r.
```

[The reduction](compact.py) first removes any coordinate choice with $b_r+d_{r,m}(u)>0$ for at least one row. Every tuple containing that choice already violates the displayed condition. On each axis, group the remaining choices by their complete vector of six gains. Substituting any member of such a group preserves every sum. Keep one representative for each vector and store [the original addresses of the group](groups.json). This equivalence is specific to these inequalities. A new inequality can distinguish members. Start again from the original addresses when adding rows.

| Case | Original tuples | After grouping and individual tests | Undecided groups | Undecided original tuples |
|---|---:|---:|---:|---:|
| UWU | 75,497,472 | 3,024 | 2,104 | 227,328 |
| FWF | 75,497,472 | 442,368 | 90,196 | 2,161,664 |
| Total | 150,994,944 | 445,392 | 92,300 | 2,388,992 |

The [direct check](verify.py) uses ordinary signed integer additions after bounding the sum of absolute values. It compares all first matches for the [fast](fast.json) and [signed](cuts.json) tables. It expands the zero decisions of [the reduced table](compact.json) across every group, taking individually removed choices to be rejected, and checks equality of the two undecided sets at **every original tuple**. The [transcript](verify.txt) also counts which rows contributed new rejections.

## Timing on M2 Max

| Input | CPU bitsets, ms | Metal ranks, ms | Repetitions per run |
|---|---:|---:|---:|
| [Original](metal.txt) | 82.535 / 82.942 | 25.700 / 26.388 | 7 |
| [Reduced](compact-metal.txt) | 2.312 / 2.320 | 0.586 / 0.579 | 21 |

Each pair shows the medians of two runs. Rank timings include preparation of the ranks, allocation, transfers and synchronization. Both methods time screening on their respective prepared input tables. They exclude compilation, file parsing, building the inequalities, grouping, expansion and validation. The verification command runs both methods and performs the extra checks even when only one backend is requested.

## Regenerating the tables

From this directory, with the [external inputs and compiled evaluators](../same60W/README.md#verification) prepared, run

~~~sh
python3 -B export.py "$NOTE25" "$UPDATE" --fast | diff -u fast.json -
python3 -B export.py "$NOTE25" "$UPDATE" --signed | diff -u cuts.json -
python3 -B verify.py | diff -u verify.txt -
~~~

To apply the same reduction to another rank table, pass its path and a new output directory to `compact.py`. If every domain was resolved by individual tests the resulting table is empty and no further screen is needed.

## Disjoint products of original addresses

[The partition](boxes.py) represents the undecided set by **four boxes for UWU and 156 for FWF**. Each [box](boxes.json) is a Cartesian product of lists of original addresses. Thus a new additive inequality can be tested on a whole box using just the minimum gain on each axis. If the base plus the sum of those minima is positive, the entire box is excluded. If the test fails, individual addresses may still be eliminated.

To produce the boxes, take an axis of the Boolean array of undecided tuples. Two choices with identical slices admit the same continuations. Merge them while retaining their original labels. For each distinct slice recurse on the remaining axes. An empty slice produces no box and an all-true slice produces one box. At a split, lift every child box by the entire class of choices producing that slice. The classes partition the axis, so induction gives a disjoint partition of the undecided set. The implementation tries different axis orders at each step and caches repeated subproblems.

To check the resulting partition, maximize each row on each box by taking its maximum on every axis. The sum plus the base must be nonpositive. Then mark the original tuples of each box, checking disjointness and comparing the union with direct integer additions on every original tuple. See [the counts](boxes.txt).

For UWU the number four is minimal even allowing overlapping Cartesian products. [Four explicit points](four.py) each pass all six inequalities. For every pair, choose on each axis the larger of the two gains for the row labelled `spare`. The resulting tuple lies in every box containing the pair and [violates the inequality](four.txt). Thus every box within the undecided set contains at most one of the four points. We have no such minimality result for FWF.

~~~sh
python3 -B boxes.py | diff -u boxes.txt -
python3 -B four.py | diff -u four.txt -
~~~

Use `--save` with a new filename to write the boxes. The driver also passes the compact output from the selected backend to `boxes.py` for verification.
