# Locating 270 jointly with 420 and 88

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 420](../try023/README.md#conditional-theorem) with orientation `111`. Thus the word is `0100100`, the geometry is `555T`, 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) are `023` and `0123` respectively.

**The class at 270 occurs and lies in one of $R_0,R_1$.** This proof does not prescribe 280.

## Proof

Use [126 with 42](../force126T/README.md), [the common digit of 70 and 210 modulo 5](../allLeft/README.md) and [the location of 420](../try023/README.md). If 270 lies in the odd progression covered by 6, it can first be deleted without changing either witness set. Suppose 270 is absent or even. Give a missing class a nominal even address, hence odd parity in transformed coordinates.

Write $vh$ for the region and half of 420 and $r$ for the quarter of 88. Use transformed addresses $4v$ modulo 6 and $2h$ modulo 4 for 420, and $2r$ modulo 8 for 88. Interchanging quarters 0 and 2, transporting the finer addresses with them, preserves the prescribed halves, quarter 1 of 40 and both witness sets. Thus the table covers all possibilities.

| $vh$ | $r=0$ | $r=1$ | $r=3$ |
|---|---|---|---|
| 00 | h | e | j0, j1 |
| 01 | e | e | e |
| 10 | e | e | h |
| 11 | h | e | k |

* The seven `e` comparisons are direct.
* In each of the other five entries, `p250` tests absence or even parity of 250 and `p330` tests absence of 330 or location outside $R_1$. At `00-3` also test `p198`, and at `11-3` test `p378`, in each case for absence or location outside $R_1$. These twelve comparisons are independent within each entry. They exclude the tested possibilities.
* For `h`, `j0`, `j1` and `k` we can therefore use odd 250 and 330 in $R_1$. Normalize 126 to third zero of $R_1$. In `j0` and `j1` put 198 in that region, in third $d=0$ or $1$ respectively. The other nonzero third is interchangeable with 1. In `k` put 378 in ninth $k$ of that region. Only the region of each of these labels is prescribed in the mixed prices.

Keep [the same clipped supports](../try023/README.md#proof). In particular omit 150 in quarter 1 of region 0 using local choices of the first grid test and keep region 1 unchanged. Let $S$ indicate a final comparison `h`, `j0`, `j1` or `k`, $D$ indicate either `j` comparison and $K$ indicate `k`. Before marking, for binary eighth $q$, ternary ninth $j$ and region $z$ count

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]+8S,\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+K[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=r]+zD[j\bmod3=d].
\end{aligned}
```

An unused $d$ or $k$ may be set to zero. Mark 330 at 11 if $zS=1$. At 7 mark 70, then 210 if $z=1$, then 420 on its stated support. There are $n=1+z+[z=v][q\bmod2=h]$ marks and $7b+n\le6$. Use [the bound for one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$ and using ordinary prices otherwise. In region 0 the counts use multiplicity even if a local reassignment changed the digits.

Apply [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) on the resulting profiles. In `k` no physical contribution other than 378 separates the three ninths within a third. Thus $k=0,1,2$ suffice. Use the maximum high and pure coefficients and minimum savings separately for each test. The bands at 5 are independent of $k$.

All 25 margins are strictly positive. In particular at `00-3-j0` the signed base floor is $-7957567851$ and the credit for intersections is $30642555676$, giving $22684987825$ in units of $10^{-15}$. Thus no entry permits absence or even parity of 270.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,900 regional tests including 774 grouped tests. The minimum floor in units of $10^{-15}$ is 662982400 at `10-3-h` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 786,800 projected residues, physical and rank profiles including all nine addresses of 378, 46 distinct averaged requests and 325 grouped requests with direct prefix samples.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
