# The residue of 88 and a count in two domains

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`. Put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**In original residues the following three congruences are necessary.**

```math
a_{180}\equiv a_{30}\pmod6,\qquad
a_{180}\equiv a_{28}\pmod4,\qquad
a_{88}\equiv a_{40}+4\pmod8.
```

Only `012-3` and `013-3` remain in the seven domains. There are also restrictions in each region of 270.

| Position of 270 | Necessary placements |
|---|---|
| $R_0$ | 240 is in $R_0$ |
| $R_1$ | 420 is in $R_0$ on the half of 28. The class at 396 lies on the half of 60 and differs from 198 modulo 9. There is a private point of 198 on that half. |

## Proof

Use [the position of 180](../position180V/README.md#proof-of-the-location) and [the two possible progressions for 270](../proper270T/README.md#conditional-theorem). As before, 40 occupies quarter 1 and 28 the even-numbered quarters. The half of 60 consists of quarters 1 and 3. The second field in each domain is the quarter of 88.

* If 270 lies in $R_0$, the [first two quarter exclusions](../low88V/README.md) leave `012-3`, `013-2` and `013-3`. [The remaining comparison](../quarter2V/README.md) excludes `013-2`. Independently, [splitting the eighths of 240](../right240V/README.md) puts 240 in $R_0$.
* If 270 lies in $R_1$, [the simultaneous comparisons](../meet180V/README.md) force quarter 3 of 88 and the placements in the second row. The private point follows by exchanging 198 and 396.

Thus in both branches 88 occupies the other quarter on the half of 40. Exchanging quarters 0 and 2 in the normalization preserves this conclusion. All the previous placement restrictions still hold. [The lift exchanges at 180 and 270](../exchange540V/README.md) give additional necessary conditions beyond these addresses.

## Batch calculation

Start with [the previous product](../position180V/README.md#batch-calculation). The 1,344 groups remaining there are evenly distributed over seven domains. The common quarter restriction leaves $1344\cdot2/7=384$. Requiring 420 to be with 30 on the half of 28 when 270 lies with 42 leaves $192+192/3=256$. Requiring 240 to be with 30 when 270 is there leaves $192/2+64=160$.

| Domain | With 30 | With 42 | Total |
|---|---:|---:|---:|
| `012-3` | 48 | 32 | 80 |
| `013-3` | 48 | 32 | 80 |
| Both | 96 | 64 | 160 |

The columns refer to the region of 270. These are **upper bounds for groups of addresses** in the [fourteen-label projection](../proper111/README.md#counting-the-remaining-address-groups). No assertion of existence is made. Neither the full first witness set nor the other geometries are covered by this count.

The [product script](product.py) appends three logical tests to the first lists. A domain missing the required quarter fails as a whole, encoded by a constant gain of one on every value of the first axis. The other tests require both a particular region of 270 and a conflicting address of 420 or 240 respectively. We check the resulting indices against direct enumeration on the smaller product and compare the first hits for all 82,668,600 groups before and after the integer narrowing. See [the counts](product.txt) and [the complete first-hit totals](screen.txt).

Run one of the following in this directory with the [requirements for the chosen backend](../batch111/computing.md#quick-start). These commands do not rent hardware.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 2
sh run.sh cuda --repeat 7
~~~

For this table, the sums of per-domain median evaluation times on an M2 Max over seven repeats were 0.245 s for CPU bitsets and 0.084 s for Metal. Timings exclude generating the comparisons, building the libraries and validating the output. The host mode of the CUDA source passed. The optional CUDA build for the RTX 4090 remains untested on NVIDIA hardware. Device results are checked against the exact CPU computation.

## Repricing experiment

[An experiment](reprice.py) applies four lists from `013-2` to both remaining domains, recalculating prices at the new positions. For each eighth of 112 represented by 0 or 2, take the following lists.

* [With 30](probe0.txt), use `D0` and `1C` in the [quarter 2 comparison](../quarter2V/README.md), so 270 has one of the four row digits, its ninth lies in the third of 180, and 126, 198 and 396 have distinct thirds, with 396 on half 1.
* [With 42](probe1.txt), use `E009` in [the simultaneous comparison](../meet180V/README.md), keeping distinct thirds for 198 and 396, 420 in $R_0$ on half 0 and 280 on its prescribed half.

In each test take the unrounded difference including intersection credit. Replace the maximum fee for each of the six variable labels 112, 240, 280, 336, 420 and 600 by its maximum on the specified group. The resulting scores use exact arithmetic in the fast implementation, floored at scale $10^{15}$. All 160 are negative. Thus even the indicated more specific choices in the first branch receive no exclusion from this transfer. This is a limitation of the selected lists. The experiment is not used in the proof.

## Reproduction

The [summary](check.txt) covers 234 additional comparisons, totalling 25,901 regional tests with multiplicity. Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B product.py | diff -u product.txt -
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
for side in 0 1
do
    python3 -B reprice.py "$NOTE25" "$UPDATE" --fast "$side" | diff -u "probe$side.txt" -
done
~~~

The full replay checks 19 transcripts including the exchange audit. The final loop runs the separate repricing experiment.
