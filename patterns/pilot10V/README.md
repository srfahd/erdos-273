# Numerical obstruction in the 420 position 10

This directory contains a floating-point diagnostic for one more finely specified branch of `111-013-0123`. It is separate from all proofs. A feasible vector of the relaxation does not give a covering system, and none of these numbers excludes a branch.

## Coordinates

We use the transformed coordinates of [the seven domains](../batch111/README.md#seven-domains), with 88 in quarter 3. The first witness set is `013` and the second is full. Write $G$ for the common digit of 70, 210 and 60 modulo 5. Take 270 in the progression of 30, case D of [the comparison at 600](../low600V/README.md#proof). The remaining digit case on the half of 28 in the progression of 42 is 420 different from $G$ by [the triple comparison](../triple420V/README.md). This pilot does not exploit the inequality of the two digits.

| Modulus | Region and binary position | Ternary position used in physical counts |
|---|---|---|
| 88 | large parity, quarter 3 | all |
| 112 | large parity, eighth 2 | all |
| 180 | region 0, half 0 | third 1 |
| 198 | region 1 | third 1 |
| 240 | region 0, eighth 0 | all |
| 250 | large parity | all |
| 270 | region 0 | ninth 0 |
| 280 | large parity, quarter 2 | all |
| 330 | region 1 | all |
| 336 | region 1, eighth 0 | all |
| 378 | region 1 | extrema over representatives within thirds |
| 396 | region 1, half 1 | third 1 |
| 420 | region 1, half 0 | all |
| 462 | region 1 | location only |
| 600 | region 0, quarter 0 | all |

In region 1 the third of 126 is 0. The third of 180 differs from that of 270 in region 0. The pilot adds the lengths of 180 and 240 in their stated positions and 40 thousandths for 600. It retains the mark for 280 in both regions, counts 336 at 7 and 396 at 11, and includes the ordinary extra mark of 420 with grouping of 70 and 210 where permitted. The pilot uses the address of 462 in the mixed prices, without any extra physical mark from this label.

## Repeating the numerical test

After ten solves with test generation the last finite linear program had minimum objective approximately $-0.01589150$. The [snapshot](matrix.npz) preserves that last program and one numerical solution, including all 6,752 rows and 8,334 columns. It stores a compressed sparse column matrix `start,index,value`, the row bounds `rl,ru`, the column bounds `cl,cu` and the vector `x`. The objective is to minimize its first coordinate. This snapshot repeats the optimization on the selected inequalities only. It does not regenerate them from the external inputs or check the validity of their derivations.

The [script](repeat.py) checks the stored solution using NumPy. With `--solve` it also solves the frozen program from scratch using HiGHS and compares objective values and residuals with tolerance $10^{-6}$. The recorded versions are NumPy 2.6.0 and highspy 1.16.1.

~~~sh
python3 -B repeat.py --solve | diff -u repeat.txt -
~~~

The [reported columns](columns.json) are a selection of positive address variables. A key gives a modulus, a region index (0 for the large parity on labels without a factor 3) and, when applicable, the binary position. The grid for addresses stops at eighths. The [stored solution](repeat.txt) gives approximately 0.66128210 and 0.33863100 to positions 3 and 7 at 352, which are both on the quarter of 88. It places 400 on eighth 5 and almost all of 448 on eighth 6. These additional coordinates were free. The subsequent [exact exclusion](../closePilotV/README.md) separates the positions of 352, retaining its sixteenth in the physical counts at 11 alongside 88 and 396 before sorting. It also treats 352 outside this quarter and its possible absence.
