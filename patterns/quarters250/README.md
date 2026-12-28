# Two remaining orientations when 250 is absent or even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional conclusion

Continue the [comparison for case C](../case250/README.md) under the [twelve-pair hypotheses](../trim88/README.md#conditional-theorem). Both 88 and 250 are absent or even. **The class at 270 is in the progression of 30 modulo 6. The residues at 40 and 100 agree modulo 4, and that of 28 differs from both modulo 4.**

In the [binary normalization](../close150/README.md#exhaustion) the only remaining strings are `1010` and `1110`. Here the last digit places 270 in region 0. The second digit gives the half of 60. The two strings have 40 and 100 in the half opposite 28.

## Proof

Use the [quarter prices](../close210/README.md#prices-and-verification) with 150 in region 0 and 210 in region 1. The moduli 198, 330, 378 and 396 pay in region 1, 280 on the large parity, 250 and 88 on the small parity. Keep the restrictions on 100 and 126. Use just the following compulsory length in thousandths at 5 on each quarter $q$ of a large region $z$.

```math
 A_q=200+240[z=0]+200[q=s]+200[z=0,\ q\equiv h\bmod2]+40[q\equiv p\bmod2].
```

For the six orientations other than `101` and `111`, the final digit 2 allows both large regions for 270. Do not count its additional length. In `1011` and `1111` use 270 in region 1 with an extra 200 on $n-72$ of the $n$ retained rows of that region. In these eight comparisons there is no excess. Thus in each of the 2,048 tuples we exclude fourteen of sixteen extensions by the three bits and the region of 270.

## Verification

The [integer calculation](replay.txt) and the [independent rank calculation](confirm.txt) give minima 1470038022 and 1470038023 in units of $10^{-15}$ in `333T-1111`. The [audit](audit.txt) covers 280 certificates, 18,177 tests and 6,571 discount calculations. There are 28,672 excluded extensions and 4,096 left for further study.

Use the [external inputs](../choice389/README.md#replay) and the optional accelerators as for [the first quarter comparison](../close150/README.md#verification).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~
