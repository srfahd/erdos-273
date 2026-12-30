# Two half restrictions and the remaining parity of 600

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the parity tests](../parity13/README.md#conditional-theorem) with $A=\lbrace 1,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**In both orientations 280 lies in the half of 28. If 420 lies in $R_0$ it also lies in this half. The class at 600 occurs and lies in $R_0$ or $R_1$.**

## Proof

Use [the same compulsory lengths and shortened support](../parity13/README.md#proof). Keep the first five resulting parities in each orientation. Use [the comparison with one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), with 70 marked and with 210 marked in region 1, grouping them when $2\gamma_7/7\le1$.

In each orientation take three cases without a physical column for 88. In `q1` and `q3` put 280 on quarter $i=1,3$ respectively, at transformed residue $2i$ modulo 8. Add its mark at 7 on this quarter in both regions. In `r01` put 420 in region 0 on the opposite half to 28, at transformed residue 6 modulo 12. Add its mark at 7 in region 0 on odd binary eighths. These comparisons impose no digit restrictions on either extra mark. No mark at 11 is used. The six positive margins prove the half restrictions.

It remains to exclude absence or even parity of 600 in `111`. As in the previous parity tests use a nominal even address if absent and test quarters $r=0,1,3$ of 88, now counting its physical column. The tags are `e0`, `e1` and `e3`. Keep only the parities of 280 and 420 and omit their marks. For `e1` use the previous comparison unchanged. For `e0` and `e3` also use [250 odd and 330 and 378 in region 1](../place13/README.md). Add 8 to $1000a$ for 250, mark 330 at 11 in region 1 and add $z[j=k]$ to $7b$ for 378. Put $k=0,1$ according as this ninth is in the third of 126 or outside it. All ninths in either category give the same physical comparison since the only other prescribed ternary address beyond the region is that of 126. Use the largest high and pure upper coefficients and the smallest mixed credit separately over $k$. The three positive margins exclude absence and even parity. A class lying in the progression of 6 could first be deleted without changing either witness set. The assertion for `101` already follows from the preceding parity tests.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 1,217 tests, including 403 grouped tests. The smallest floor in units of $10^{-15}$ is 1248388335 at `111-q1` in [both](fast.txt) [modes](signed.txt). The [audit](audit.txt) checks 283,248 projected residues, 202 physical profiles, 360 rank profiles and the extrema over all nine possible positions of 378.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
