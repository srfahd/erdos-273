# Three numerical tests with 270 and 420 in the region of 42

This is a numerical diagnostic for one branch of [the simultaneous placement theorem](../proper111/README.md#conditional-theorem). A feasible vector of any of these relaxations gives no covering system. There is no exclusion from these computations.

## Coordinates

Take first witness set `013` with 88 in quarter 3. Use transformed coordinates, with 150 in region 0, and 210 in region 1. Take the common digit of 70 and 210 equal to the digit of 60. Use 112 in eighth 2, 280 in quarter 2, 250 on the large parity, 330, 378, 396 and 462 in region 1 and 420 in region 1 on half 0. Keep 240, 336 and 600 in the two regions, with 336 on half 0 and 600 on half 1 if it lies in region 1.

In the physical comparison put 126 on third 0, 198 on third 1 and 270 on ninth 0, all in region 1. Take extrema over ninths 0, 1, 2 and 3 of 378. These positions are inputs. For example, 180 in region 0 on half 0 is instead an outcome in the recorded vectors. The program can divide a label between several placements. In the baseline vector, 336 splits across eighths 4 and 6 with weights about 0.71236 and 0.28764 respectively.

## Comparison

The common minimization objective is the first coordinate. After three rounds of test generation and a fourth solve we froze 6,698 rows, including 946 regional tests, and 8,334 columns. We kept the row order, bounds, mixed orders and sparsity pattern fixed across all three solves. Only coefficients in the physical comparison changed.

| Version | Treatment of the two labels | Approximate minimum |
|---|---|---:|
| Baseline | A capped part of the constant correction for 462 on high charges and its constant correction on pure charges. No physical mark for 420 | −0.05131736 |
| Adjusted | Apply [the joint loss from 462](../charge462V/README.md) to high and pure terms in region 1, still without the 420 mark | −0.05099905 |
| Marked | Also count 420 on half 0 in region 1 up to the available number of marks at 7 | −0.04879394 |

The address of 420 is fixed in the mixed comparison throughout. The number of changed entries includes machine rounding. In either update relative to the baseline any upward change is below $10^{-12}$. The improvement in the minimum does not reach zero. This comparison concerns the frozen family only.

## Reproduction

[The baseline](matrix.npz) is in compressed sparse column format (`start,index,value`) with row bounds `rl,ru`, column bounds `cl,cu` and vector `x`. Each of the two additional files [adjusted](adjusted.npz) and [marked](marked.npz) replaces the entries at `positions` with `coefficients` in the baseline matrix and provides its own vector. The JSON files index selected entries of the three vectors. A label records the modulus, the region or parity code and, when present, its binary index.

[The script](repeat.py) reconstructs all three systems and checks the stored residuals using NumPy. With `--solve` it solves each system again with HiGHS and compares objectives and residuals with tolerance $10^{-6}$. The recorded versions are NumPy 2.6.0 and highspy 1.16.1. The files reproduce these finite optimizations. They do not regenerate inequalities from the external inputs or establish their mathematical validity.

~~~sh
python3 -B repeat.py --solve | diff -u repeat.txt -
~~~
