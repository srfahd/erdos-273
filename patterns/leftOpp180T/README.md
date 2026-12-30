# The half of 180 when it lies with 42 and 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. If 180 lies in $R_1$, it must agree with 60 modulo 4.**

## Proof

Suppose 180 lies in $R_1$ on the half of 28. Prescribe transformed residue 4 modulo 12 at 180 and transformed residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Take all other mixed restrictions and physical counts from [the comparison locating 112](../low112T/README.md#proof). In particular count 378 on its ninth and mark 330 at 11 in region 1. Use only parity in the mixed prices at 88, 240 and 420. In region 0 keep 270 on ninth zero and omit 150 on quarter 1 by the first grid test. Use the same [selected mass comparison](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure).

In region 1 put 126 on third zero. If 180 lies in the same third use `S` with $v=0$. Otherwise use `D` with $v=1$, interchanging the other two thirds if necessary. Transport the ninth of 378 by the same permutation. On binary eighth $q$, ternary ninth $j$ and region $z$ add
```math
200z[q\text{ even}][j\equiv v\pmod3]
```
to the compulsory length $1000a$ at 5. This is the entire additional physical contribution from 180. No further substitution is needed.

Within each case the sorted discount bands at 5 are independent of the ninth of 378. Take the maximum high and pure bounds and the minimum intersection credit separately over its possible ninths as in [the earlier comparison](../left198T/README.md#proof). These include the positions inside the thirds of both 126 and 180. Only 378 distinguishes ninths within a third. The two positive margins contradict the proposed half.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 223 regional tests including 47 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `S` and is 7349613970 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 81 simultaneous positions of 126, 180 and 378, 62,944 projected residues, physical and rank profiles and the grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
