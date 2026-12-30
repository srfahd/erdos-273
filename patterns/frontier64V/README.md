# Two regions fixed and 48 representatives in the fourteen-label projection

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**All the following congruences are necessary** in original residues.
```math
\begin{aligned}
a_{240}&\equiv a_{180}\equiv a_{30}\pmod6,\\[1pt]
a_{336}&\equiv a_{42}\pmod6,\\[1pt]
a_{336}&\equiv a_{180}\equiv a_{28}\pmod4,\\[1pt]
a_{88}&\equiv a_{40}+4\pmod8.
\end{aligned}
```

* If 270 is in $R_0$, then also $a_{240}\equiv a_{28}\pmod4$.
* If 270 is in $R_1$, then 420 is in $R_0$ on the half of 28. Also 396 is in $R_1$ on the half of 60 and differs from 198 modulo 9. There is a private point of 198 on that half.

## Proof

Use [the simultaneous placements](../proper111/README.md), [the placement of 180](../position180V/README.md) and [the quarter of 88](../quarter88V/README.md). These leave just `012-3` and `013-3`, with the second witness set full, and give the last assertion when 270 lies in $R_1$.

* For 270 in $R_0$ use [the region of 240](../right240V/README.md) and then [the region of 336](../force336V/README.md). The [separate comparison of the eighths of 240](../half240V/README.md) gives its half.
* For 270 in $R_1$ use [the region of 240](../late240V/README.md) and then [the region of 336](../high336V/README.md).

The two cases exhaust the [positions of 270](../proper270T/README.md).

## Counting and symmetry

In the [fourteen-label projection](../proper111/README.md#counting-the-remaining-address-groups), the previous [160 groups](../quarter88V/README.md#batch-calculation) reduce to 128 by imposing the region of 240 in the second case, then to 64 by imposing the region of 336 in both cases. In each remaining domain one can read the bound directly from the free coordinates.

* The quarters of 112 and 280 each belong to $\lbrace 0,2\rbrace$.
* The region of 600 is 0 or 1.
* The region of 270 and the region and half of 420 give the pairs `(0,00)`, `(0,10)`, `(0,11)` and `(1,00)`.

This gives $2^3\cdot4=32$ address groups per domain. Restricting the half of 240 is additional information inside these groups.

In `012-3` we may also fix the quarter of 112 to 0. Take the [simultaneous exchange of quarters 0 and 2](../full420/README.md#proof) on all classes. More explicitly, on the normalized binary component in a common period, toggle the bit of value 4 exactly when the component is 0 modulo 4. Leave every odd prime component fixed. The involution respects reduction at every binary depth, carrying finer addresses along with their quarter. Thus it preserves all congruence partitions, coverage and the tests on the transported fibres. The frame and small regions are fixed, as are 40, 88, both specified halves and every ternary address. Both witness sets are invariant in `012-3`. Only the quarters of 112 and 280 change in this projection, and both change together. In `013-3` the exchange would also move the missing quarter, so we retain all 32 groups there.

| Domain | Groups before symmetry | Representatives with 270 in $R_0$ | Representatives with 270 in $R_1$ |
|---|---:|---:|---:|
| `012-3` | 32 | 12 | 4 |
| `013-3` | 32 | 24 | 8 |
| Total | 64 | 36 | 12 |

These are upper bounds. The exchange identifies equivalent choices and gives **48 representatives**. It does not need invariance of any particular list of weights. A group can contain many finer configurations. No surviving address has been shown to give a covering. This count excludes the full first witness set from its scope.

## Batch calculation

The [calculation](product.py) adds the two region tests to the [earlier rows](../quarter88V/product.py). It compares the product indices against a direct enumeration on the smaller domain and checks every first hit before and after the reduction to 32-bit integers. See [the counts](product.txt), [all 64 tuples](residual.txt) and [the complete first-hit totals](screen.txt). The [symmetry check](symmetry.py) reconstructs the product, checks binary reductions through depth eight and counts [the representatives](symmetry.txt).

Use the [backend requirements](../batch111/computing.md#quick-start) and one of the following commands in this directory.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 2
sh run.sh cuda --repeat 7
~~~

On an M2 Max the sums of per-domain median evaluation times over seven repeats were 0.251 s for CPU bitsets and 0.080 s for Metal. This measures screening given the inequalities. Generating them, building libraries and checking the output are excluded. The CPU, Metal and host build of the CUDA source agreed across all 82,668,600 addresses. The CUDA device path for an RTX 4090 is untested on NVIDIA hardware. These commands do not provision resources.

## Reproduction

The [summary](check.txt) covers 86 positive comparisons with 11,207 regional tests counting multiplicity. A [pair of negative tests](../limit336V/README.md) records limits of the method with 270 in $R_0$. Neither test gives an exclusion. Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
sh run.sh cpu
~~~

The full replay checks 17 transcripts including the two negative tests. The earlier [position of 180](../position180V/README.md#reproduction) and [quarter of 88](../quarter88V/README.md#reproduction) have separate replays.
