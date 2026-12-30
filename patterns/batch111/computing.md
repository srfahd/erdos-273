# Screening many placements at once

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Quick start

Run in this directory with Python 3.10 or later and assertions enabled. The [reference data](cuts.json) are integer coefficients. Screening on the CPU needs only the Python standard library. The optional libraries also need NumPy on the Python side. The [launcher](run.sh) builds in a temporary directory, tests the selected backend, checks each output against the reference algorithm and compares the totals with [the transcript](check.txt). Use one command for the desired platform.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 3
sh run.sh cuda --repeat 7
~~~

* `cpu` uses exact Python integers and bitsets.
* `metal` requires macOS, Metal and the Apple command line tools. The [Metal kernel](metal.mm) ran on an M2 Max.
* `host` compiles the row evaluation logic of [cuda.cu](cuda.cu) as ordinary C++17 without CUDA.
* `cuda` requires a working NVIDIA GPU, driver and CUDA toolkit with `nvcc`. The default [architecture](https://developer.nvidia.com/cuda/gpus) is `sm_89` for the RTX 4090. Override with `CUDA_ARCH` if appropriate. **The CUDA device build and launch have not been tested on NVIDIA hardware.** The host path does not exercise device compilation, transfers or launch.

The GPU paths and host path run a [separate comparison with plain 64-bit sums](selftest.hpp), covering 143,210 synthetic states including zero thresholds and boundary values. A failed runtime call aborts the comparison. The script does not provision hardware or submit work to a service.

## Two ways of evaluating the cuts

Fix a parent and a row of [the mathematical comparison](README.md#integer-cuts). Let $b$ be the base and let $g_i$ be the nonnegative integer saving selected on axis $i$. The row disposes of a tuple exactly when
```math
\sum_i g_i\ge T,\qquad T=\max(0,1-b).
```
An output of zero means none of the supplied rows succeeded. The positive outputs name the first successful row, starting at one. Rows are never combined by selecting the best contribution separately for each axis.

**CPU.** The [reference implementation](screen.py) splits the product into 4,050 assignments of the first seven coordinates and 2,916 assignments of the rest. For each row sort the left sums in decreasing order. Store the bitset of original indices for each prefix. Given a right sum $y$, binary search for the prefix with left sums at least $T-y$. Remove those bits from the still undecided indices for that right assignment. All operations on these sums and bitsets use Python integers. The split is selected by minimizing the sum of the two product sizes. The bitset method uses memory quadratic in the left size in bits and is intended for bounded blocks.

**GPU.** Each thread evaluates one tuple. In a row use
```math
d=\max(1,\lceil T/(2^{32}-1)\rceil),\quad
T'=\lceil T/d\rceil,\quad
g_i'=\min(T',\lfloor g_i/d\rfloor).
```
Subtract each contribution from the remaining threshold, saturating at zero. Thus every intermediate value fits in an unsigned 32-bit word. Reaching zero proves $`\sum_i g_i\ge dT'\ge T`$. Narrowing can miss a positive result on other inputs. For the supplied table the code checks equality of **all first-row assignments** and of the undecided set with the unscaled integer reference. Neither the proof nor the residual data rely on trusting a device result.

## Reusing the residual

To keep only undecided positions for a later pass, run

~~~sh
python3 -B screen.py --save-residual /tmp/ep273-residual
~~~

This writes an index and bitmap per parent using the full precision result. The JSON lists the ordered axes and choices. Encode a tuple by its zero-based mixed-radix index $s$, with the first axis varying fastest. If `width` is $w$, use record $\lfloor s/w\rfloor$ of the corresponding `.bin` file. Each record has $\lceil w/8\rceil$ bytes in little-endian order. Bit $s\bmod w$ is one exactly when all four rows failed. Unused high bits are zero.

Reuse a table only with its original physical counts, supports, marks, grouping, thresholds, discounts and hypotheses. Narrowing the allowed addresses is safe with those choices fixed. Changing the position of a label that contributes physically can require a new table. The [exporter](export.py) performs this repricing for the two witness sets and the seven positions of 88 used here.

## Timing on the M2 Max

On one local run, the sums of the seven per-domain median times for seven repeats were 0.0733 s for the CPU bitsets and 0.0749 s for Metal. The scalar host loop over individual tuples took 1.539 s in a separate three-repeat run. The two fast methods were close enough that their ordering changed between runs. Device timings include the host buffers copied in and the answer copied back. They exclude compilation, warm-up, reference validation and the production of the tables. The CPU bitset result is already packed. The GPU returns a row number per tuple.

Computing the 28 rows in a separate `--fast` export took about 19 s on the same machine. Rebuilding the inequalities is the more expensive stage of this workload. These timings do not estimate RTX 4090 performance or time to solve the problem.
