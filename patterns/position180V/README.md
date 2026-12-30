# Locating 180 and recounting the fourteen-label product

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional results

Assume [the frame for the twelve pairs represented by (10,6)](../finish1100/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Two restrictions hold across **all** the [35 geometries](../loss0100/README.md#geometry).

* [180 occurs and has a private point](../all180V/README.md#conditional-theorem), an integer that no other class covers. The proof covers all eight orientations and does not prescribe either witness set.
* If $k$ of 108, 270 and 540 are absent, [the private points](../all180V/README.md#three-lifts) of 180 occupy at least $k+1$ lifts modulo 540. At least one of the three moduli must occur.

For the next result impose [the additional hypotheses of the seven domains](../proper111/README.md#conditional-theorem). We are in geometry `555T`, orientation `111`, with 150 in the progression of 30 and 210 in the progression of 42 modulo 6, and the first set of witnessing quarters is proper. Write $a_m$ for the original residue at modulus $m$. Then

```math
a_{180}\equiv a_{30}\pmod 6,\qquad
a_{180}\equiv a_{28}\pmod 4.
```

This leaves **at most 1,344 groups** in the [fourteen-label projection](../proper111/README.md#counting-the-remaining-address-groups), 672 for each of the two regions of 270. The count is an upper bound on symbolic groups. The projection forgets many addresses and does not determine the existence of a cover.

## Proof of the location

Start with [the simultaneous placements](../proper111/README.md#conditional-theorem), including 270 in the region of 30 or that of 42. A [separate omission test](../absent180V/README.md) already gives privacy of 180 in `555T`.

1. If 180 were even, [one of its two possible exterior regions](../third180V/README.md) is excluded by a comparison retaining both positions of 270. [The other region](../fifth180V/README.md) is excluded by applying [a weighted test on the columns of the opposite region](../fifth180V/weighted3.md). Thus 180 lies with 30 or 42.
2. Suppose 180 and 270 both lie with 42. [The first comparison](../both180V/README.md) forces 180 to agree with 60 modulo 4. [Row deletions and empty grouped events](../bothDigitsV/README.md) then put the two classes in distinct thirds. [Seventeen comparisons](../closeBothV/README.md) exclude all such choices, using [the bound for 462](../charge462V/README.md) and, where needed, the relative positions of 198 and 396.
3. [The last comparison](../cross180V/README.md) excludes 180 with 42 and 270 with 30. Hence 180 lies with 30. [The previous half test](../half180V/README.md#excluding-one-half) puts it on the half of 28.

## Batch calculation

[The product script](product.py) starts with the 63 numerical comparisons of [the first](../batch111/README.md) and [second](../joint111/README.md) sets of lists. It appends four logical tests per domain using the results above. For each of these tests a Boolean gain of one records a specified choice. A threshold of one excludes a tuple meeting any of the listed conditions. A threshold of two excludes a tuple meeting both specified conditions. These tests are applications of the separate theorems. They do not turn an unsuccessful numerical comparison into a proof.

| After applying | Number of groups |
|---|---:|
| Initial seven products | 82,668,600 |
| 63 numerical comparisons | 3,953,585 |
| [Earlier placements](../proper111/README.md) | 4,032 |
| Exclusion of exterior 180 | 2,688 |
| Exclusion of 180 and 270 together with 42 | 2,016 |
| Exclusion of 180 with 42 and 270 with 30 | 1,344 |

Equivalently, each of the seven domains has two choices each for 112, 280, 240, 270, 336 and 600, and three choices for 420. The remaining labels each have one choice. This gives $7\cdot2^6\cdot3=1344$. The script compares the exact residual bitmaps against the full list of mixed-radix indices from the restricted product. It also checks that narrowing to 32 bits preserves the first match of every tuple for these data. See [the counts](product.txt) and [the first-match transcript](screen.txt).

Run one of the following commands with assertions enabled in this directory. The [launcher](run.sh) regenerates the logical tests in a temporary directory, builds the selected implementation and checks the answers. See [the requirements and integer arithmetic](../batch111/computing.md) for each platform. The CPU reference uses only standard Python. The three compiled backends also require NumPy.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 2
sh run.sh cuda --repeat 7
~~~

On one M2 Max run the sums of per-domain median evaluation times over seven repeats were 0.215 s for CPU bitsets and 0.081 s for Metal. This measures the screening loop, including the transfers on Metal. It excludes the generation of inequalities and the validations. The C++ host mode of [the CUDA source](../batch111/cuda.cu) also passed. The optional CUDA build defaults to `sm_89` for the RTX 4090. Device compilation and execution on NVIDIA hardware remain untested. The script starts no cloud resources.

## Reproduction

The [replay driver](replay.py) covers the eight tables in this section. The [summary](check.txt) includes 477 comparisons and 33,842 regional tests counted with multiplicity. There is overlap between the general proof of necessity and the separate omission check. The earlier dependencies have their own replay instructions.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B product.py | diff -u product.txt -
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The last command recomputes both arithmetic modes, the audits and the additional direct checks. It compares all 35 transcripts byte for byte. No GPU or optimizer is required.
