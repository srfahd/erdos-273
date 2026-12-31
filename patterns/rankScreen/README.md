# Exact batched comparisons by ranks

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Reproduction

Run one command from the root of the repository. Use Python 3.10 or later with NumPy and assertions enabled. Set `PYTHON` to select an interpreter.

~~~sh
sh patterns/rankScreen/run.sh metal --repeat 7
sh patterns/rankScreen/run.sh cuda --repeat 7
sh patterns/rankScreen/run.sh host --repeat 1
~~~

The [launcher](run.sh) builds once in a temporary directory, runs synthetic checks, then tests all seven tables with the same library. Metal needs a Mac with Metal and the Apple command line tools. CUDA needs an NVIDIA device, a working driver and `nvcc` with C++17 support. The default target is `sm_89` for the RTX 4090, overridable with `CUDA_ARCH`. The host command tests the non-device build of [the CUDA source](table.cu) using a standard C++17 compiler. **The device build and launch still need a test on NVIDIA hardware.** These commands do not provision resources.

To use one existing table or a new table in [the same JSON format](../batch101W/cuts.json), run for example

~~~sh
sh patterns/rankScreen/run.sh metal --table batchDKX --repeat 7
sh patterns/rankScreen/run.sh metal --input patterns/batch101W/cuts.json --save decisions.bin
~~~

The optional output is created only after exhaustive validation, with one byte per tuple in input domain order. It must be a new file. Within a domain the first axis varies fastest and the choices follow the key order of the first row. Zero is undecided. A positive byte gives the first successful row, starting at one. Use the same hypotheses, supports, marks and prices that produced a table. Changing the physical setup may invalidate the entire table.

## Why the comparison is exact

Use the [integer inequalities](../batchDKX/README.md#integer-inequalities). Given a row with base $b$ and nonnegative gains, a tuple is excluded if the sum of its gains is at least $T=\max(0,1-b)$. Split the axes into two nonempty consecutive groups as in [the CPU reference](../batch111/screen.py). Write $L_i$ and $R_j$ for the sums on the two groups. Sort all values $T-L_i$ in increasing order with multiplicities.

* For each left assignment $i$, record the zero-based position $p_i$ of its entry in this sorted list.
* For each right assignment $j$, record the number $q_j$ of entries less than or equal to $R_j$.

The entries accepted by a right assignment are exactly the first $q_j$ positions. Hence

```math
L_i+R_j\ge T \quad\Longleftrightarrow\quad p_i<q_j.
```

All ties are included. The [encoder](bench.py) uses signed 64-bit arithmetic when the threshold and the sum of the maxima fit. Otherwise it uses Python integers. The ranks are stored as unsigned 16-bit integers. Each comparison is exact even when the initial gains or thresholds exceed 64 bits. Each row has its own two arrays. A tuple has the same two indices for every row, and it stops at the first successful comparison.

Each table uses one dispatch across all of its domains. The [Metal](metal.mm) and [CUDA](table.cu) kernels write one byte per tuple. The [layout checks](layout.hpp) require at most 65,535 left assignments per domain, 255 rows per domain, 65,535 domains and at most $2^{32}-1$ output bytes and that many rank entries per dispatch. Larger problems need smaller batches. Available memory and device buffer sizes can impose lower limits.

## Validation and timing

The [test driver](bench.py) first computes 135,347 synthetic decisions by direct Python sums, including ties, 255 rows, 65,535 left assignments and values above $2^{63}$. For the seven stored tables it compares **every first match and every undecided tuple** with exact integer bitsets. It also checks the row totals in the earlier transcripts.

The [Metal runs](metal.txt) on an M2 Max and [C++ host run](host.txt) agreed with the reference for 427,299,384 decisions in 95 domains, with 28,449,083 undecided. Some tables revisit the same placements with different inequalities. These counts describe the computation and give no measure of progress on the full problem.

Two seven-repeat runs gave sums of per-table medians of 96.069 and 111.711 ms for Metal, against 417.785 and 461.368 ms for CPU bitsets. Both runs included computing the partial sums and preparing each output. Metal timings also include sorting, rank encoding, allocation, transfers and synchronization. The reference returns bitsets. The GPU returns explicit row numbers. The timings exclude compilation, file parsing, warm-up, validation and the search for and construction of the inequalities. The commands always run the CPU check too. These are measurements of the screening step on one Mac.
