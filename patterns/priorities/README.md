# Choosing the next configuration

The comparison uses `cases.csv` in the [Pérez Notes 1–25 archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). It uses the singleton count $S$ to identify each configuration on that list. The immediate candidate is $S=339$, configuration 30 with odd 10. For perspective, 383 was excluded by Note 21 and 375 is the case treated in our separate certificates.

## Two diagnostics

`profiles.py` enumerates all $36\cdot72$ choices for each of the 19 representatives left after Note 21. For each partial placement it records the sorted widths modulo 9 and the maximum counts used to price individual pure labels, for gcds 16, 18, 36, 48, 72 and 144. It sorts these region records within each parity. These counts describe the inputs to the compressed tests. They do not determine the full geometry of later splits. The minimum gap count in a period of 720 after adding 36 and 72 is exact. Each position modulo 144 has five lifts, and 10 removes one lift if its parity agrees.

For $S=339$ the initial region counts are $(0,8,0,21,21,21)$. Only 22 compressed profiles occur after adding 36 and 72. Four residue pairs attain the minimum of 262 gaps, with one common profile.

`screen.py` gives a second, heuristic comparison. It fixes the five classes at 4, 6, 12, 16, 18 and the parity of 10. It applies the cell and assignment inequalities used in the 375 calculation to fractional assignments of the remaining eligible labels. Fourteen rounds add tests chosen from a common menu of cap triples, using orders biased toward the largest fractional assignments. The resulting floating-point objective is in units of $10^{-3}$. Larger values suggest easier exclusions with this menu. No sign or ranking certifies a conclusion about coverings. The closest of the 18 cases by this score is 339, followed by 371, 356 and 365.

## A finite obstruction at 339

The JSON files contain candidates for a feasible point of a particular **finite relaxation**. Feasibility prevents any branching strategy that only partitions the same assignments and uses those same inequalities from excluding this example. It does not imply the existence of a covering system. New tests, stronger estimates or further restrictions on the actual residue choices can invalidate such a point.

Use translated coordinates $x\mapsto x+1$ to make the large regions even. The five original classes have residues $(0,0,2,1,4)$ before translation. In the new coordinates class 10 is even and $(a_{36},a_{72})=(11,35)$. Each remaining common label uses even parity. Each specific label divisible by 11, 7 or 5 uses region 2, 1 or 0 respectively, taking the first applicable prime in that order. The pure labels use region 2 except 162 and 192 in region 1 and 432 in region 5. Thus every listed assignment is integral.

| Mode | Pure classes removed from the free domain in addition to the five fixed classes |
|---|---|
| 0 | 36, 72 |
| 1 | Mode 0 plus 96, 108, 162, 192, 432, 486 |
| 2 | Mode 1 plus 256 |
| 3 | Mode 2 plus 576, 768 |

For the strongest example the domain is computed modulo $2^8 3^5=62208$. Use the individual pure maxima on the remaining domain for the other listed pure labels. Omit the unlisted low remainder entirely, strengthening the constraints. The low-price grid consists of $6\cdot6\cdot9$ cap triples and additional triples from the stored candidate. For each of the four nonempty regions the checker uses all three singleton primes and both target choices, with active labels first. The active prefix telescopes to the joint price of that sublist as in Note 16. The checker subtracts one unit at scale $10^{16}$ from each rounded low price, giving a lower bound.

`barrier.py` parses the stored numbers as exact rationals. It constructs conditional charges from the stored terms, scales by $9999/10000$, rounds to units of $10^{-14}$, then adds a small supermodular correction proportional to the squared sum of the rank indices plus one inside the square. It tests the resulting point directly. The checker covers the 96 cell inequalities, nonnegativity, the first and mixed shape inequalities, the common terms, the error budget and the 160 assignment masks with all permitted permutations. In each region it then checks that the combined low and high price strictly exceeds the demand for the finite grid described above. No optimization package is used in this check. The result is limited to this relaxation and this choice of high bounds.

The exact replay gives positive slack on 8,136 tests in mode 2 and 8,040 tests in mode 3. In mode 3 the minimum slack is at least $18353205598\times 10^{-15}$. The grids include different extra triples in the two runs. See [mode 2](replay2.txt) and [mode 3](replay3.txt).

[audit.py](audit.py) checks the addresses and independently recomputes the low prices in mode 3 from the whole active list, without summing label prices. It reconstructs the compressed counts and the maxima on pairs of intervals. The [minimum before rounding individual prices](audit.txt) exceeds $18353205612/10^{15}$ and occurs in region 2 with caps $(248,309,291)$, singleton prime 5 and target 1. This audit shares the high constraints and assignment data with the main check.

## Replay

Set `NOTE25` to an absolute path to the released `expanded/note-25` directory. Run from this directory using Python 3.10 or later. For `--fast`, compile the integer accelerator from the archive as `build/paired.so` as in the 375 calculation. Omitting `--fast` selects the slower pure Python implementation.

~~~sh
python3 -B profiles.py "$NOTE25/cases.csv"
python3 -B barrier.py "$NOTE25" 2 --fast
python3 -B barrier.py "$NOTE25" 3 --fast
python3 -B audit.py "$NOTE25" --fast
~~~

The optional floating-point search requires NumPy and HiGHS Python bindings. The initial run used NumPy 2.5.5 and highspy 1.16.1. The `witness` command overwrites the corresponding candidate JSON, so use a separate copy of the directory for new searches.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared quick.cpp -o quick.so
python3 -Bu screen.py "$NOTE25" rank
python3 -Bu screen.py "$NOTE25" witness 3
~~~

The ranking command also accepts a list of singleton counts after `rank`. The two CSV files retain the computed values. Floating-point search results may vary with the solver version and platform.
