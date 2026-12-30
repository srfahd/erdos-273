# Two remaining digits for 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame and the external estimates](../common111V/README.md#conditional-theorem) for a covering by distinct shifted primes. In word `0100100` take geometry `555T`, orientation `111`, 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Write $a_m$ for the residue of the class at modulus $m$.

Then

```math
a_{70}\equiv a_{210}\pmod 5,\qquad
a_{70}\not\equiv a_{210}\pmod7,\qquad
a_{70}\bmod 5\in\lbrace a_{60}\bmod 5,\ a_{100}\bmod 5\rbrace.
```

The two digits in this set are distinct, and $a_{100}\equiv a_{150}\pmod5$. This is a restriction on one subfamily of Erdős problem 273.

## Proof

By [agreement modulo 5](../common111V/README.md) only the digits of 40, 60 and 100 are possible for the common digit $G$. The [quarter-1 witness](../locate270T/quarter.md) gives four distinct digits named 10, 30, 40 and 60, and two distinct lifts modulo 25 at 100 and 150 of the last digit $F$.

Suppose $G$ is the digit of 40. By [the nine comparisons locating 270](../grouped40V/README.md), 270 lies in $R_0$ and has a private point. It cannot use the digit of 10 or 30, as either would cover it. Call the two choices 40 and 60 together D, and the remaining choice F. Normalize the ninth of 270 to zero in $R_0$, independently of the third of 126 in $R_1$. As before the quarter of 88 can be 0, 1 or 3, giving six comparisons in all. We use no placements obtained inside the earlier contradiction with distinct digits.

### Lengths in the progression of 30

Write $Y$ for the ninth of 270. The following entries are singleton lengths $a$ at 5 in thousandths, after a deletion of size $s$ given in parentheses. A missing parenthesis means $s=0$.

| Position | Even quarters | Quarter 1 | Quarter 3 |
|---|---:|---:|---:|
| Outside $Y$ | 440 | 880 | 680 |
| On $Y$, D | 640 | 880 (200) | 880 |
| On $Y$, F | 600 (40) | 1080 | 800 (80) |

In D, 40 or 60 covers 270 in quarter 1 of $Y$. We need no further deletion in D. In F, 270 covers 150 on $Y$ and also covers 100 where the latter is active. In quarter 1 of $Y$ for F the five rows already exhaust the digits. Use zero high and pure coefficients on that part before sorting. The entry 1080 keeps both lifts in the nominal count.

For cap $d/1000$ at 5 the [singleton saving](../n5LeftV/README.md#changes-in-region-0) on a sixteenth in a ninth, of measure $1/864$, is given by the following density.

```math
\frac{(a+s-d)_+-(\min(a,1000)-d)_+}{1000-d}.
```

Indeed the first term counts the nominal length above the cap. Deleting the covered conditions leaves the shorter length, which can also be clipped at full measure. Retain all singleton labels in the mixed prefixes. Apply this credit only once, taking the floor after weighted aggregation. No other intersection credit is taken.

### Marked events and prices

Retain the [physical calculation and mixed prices](../grouped40V/README.md#physical-comparison) with 270 now in $R_0$. As in that calculation, omit the mark of 70 in quarter 1 and keep it elsewhere in $R_0$. There is one extra case with a mark and length exceeding 800, namely quarter 3 of $Y$ in D. Here there is no compulsory column at 7. The selected mass at 5 is at most $120/(1000-d)$ and the capacity of the enlarged mark is $200/(1000-d)$. By [the selected mass calculation](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) multiply the earlier pure coefficient by $120/200$ and keep the high coefficients. Even when 270 has the digit of 40, the calculation allows the [enlarged event](../q0180/enlargement.md) and takes no further saving from that coincidence.

In $R_1$ keep the pair in full where active and omit both in quarter 1. No test in that region straddles the change. The comparisons use the [same compression of the support of 70](../grouped40V/README.md#mixed-prices) in $R_0$. All six margins are positive. This excludes the digit of 40 and proves the theorem.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 867 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur in `0D`. They are 2877685081 in [fast mode](fast.txt) and 2877685082 in [signed mode](signed.txt). The [audit](audit.txt) checks 188,832 projected residues and 18,576 physical cells with multiplicity. There are 32 tests with 70 at depth 3. All [16,544 prices there](split.txt) agree with a direct calculation. The [full integration](review.py) checks [all 200,079 prices](review.txt) in both large regions.

With [the same inputs and compiled evaluators](../grouped40V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Consequence for exposures

[Removing thirty specified divisors of 25200](free.md) exposes at least 77 residues modulo 25200. This increases to at least 79 if $G=F$. The proof starts with [the first count](exposed.md) and uses [free assignments of nineteen moduli](permutation.md) to rule out equality there.
