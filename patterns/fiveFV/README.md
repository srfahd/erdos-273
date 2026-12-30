# Five simultaneous placements from one comparison per case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the common digit F](../even250FV/README.md#conditional-theorem). Thus we are in word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and 70, 100, 150 and 210 all using the same digit modulo 5.

**All five classes at 240, 280, 330, 378 and 420 occur with odd residues and have private points. Both 330 and 378 lie in $R_1$.** The classes at 240 and 420 therefore lie in $R_0$ or $R_1$, since the remaining odd progression is covered by 6. The theorem does not require the position of 112 or the region of 270.

## Six cases

By [the location of 270](../even250FV/README.md), it lies in one of the two regions. The [comparison in region 0](../leftRowFV/README.md) and [comparison in region 1](../right250FV/README.md) imply that 250 is odd and 88 occupies quarter 0, 2 or 3. Exchange even quarters if necessary and let the initial character of a tag be the resulting quarter 0 or 3. The letter O means any odd 250.

Use D when 270 lies in $R_0$. Its digit is then the digit of 40. Use B and C for 270 in $R_1$ on a ninth inside or outside the third of 126, respectively. Use the physical lengths, singleton savings and prices of the corresponding comparison linked above. Specifically take $P=L=8$ and $N=0$ in [the count modulo 125](../even250FV/README.md#counting-residues-modulo-125). Delete no 250 even if its lift would permit a deletion. Retain the deletion of 270 in quarter 1 on its ninth in D. Neither ternary interval is shortened. All five classes in the conclusion are initially free. In particular none contributes to the compulsory counts.

## One inequality

For a fixed list of weighted tests, let $f_m(r)$ be the sum of prices of label $m$ at transformed address $r$ modulo $\gcd(m,144)$. Include the integer weights in this sum. The [ordinary maximum](../more198Z/check.py) charges $M_m=\max_r f_m(r)$ for each free label. Define $B_m$ as the set of addresses violating its claimed placement. In [transformed coordinates](../routes389/README.md#proof) this is the odd parity for 240, 280 and 420. For 330 and 378 it is the complement of residue 4 modulo 6.

If at least one of the placements fails, the total charge of the five labels is at most

```math
\sum_m M_m-\min_m\left(M_m-\max_{r\in B_m}f_m(r)\right).
```

Indeed, one offending label suffices to realize at least the indicated saving. A missing label has zero charge and all five restricted maxima are nonnegative. This remains true for any number of simultaneous failures. No savings from different failures are added.

The [verifier](check.py) computes the unrestricted margin, the singleton credit, and the five possible savings under the same weights. It takes separate lower integer floors after normalizing each term. The first two terms plus the smallest saving are strictly positive in every case. This contradicts the necessary nonpositive comparison if any placement fails. Deleting a redundant class leaves the original hypotheses intact, so each of the five classes has a private point.

For the exploratory linear program one can require that the sum of the five fractional masses on the desired destinations be at most four. The proof checks only the resulting integer lists, without trusting the optimizer.

## Verification

The [four lists](weights.gz) give six comparisons using 908 tests with multiplicity. For each quarter B and C use the same weights and different physical configurations. The smallest normalized floors occur in `3OD` and are 2031312488 in [fast mode](fast.txt) and 2031312489 in [signed mode](signed.txt), in units of $10^{-15}$. Each of the five columns headed by a modulus gives the saving for that single violation.

* The [physical audit](audit.py) checks [188,832 projections and 18,486 cells](audit.txt) with multiplicity.
* The [price integration](review.py) checks [214,038 prices](review.txt) over 251 distinct requests. It gives 212,026 exact matches and 2,012 cases of rounding up by one.
* The [full residue calculation](residues.py) reconstructs [9,888 cumulative charges and 30 restricted maxima](residues.txt) by checking compatibility separately at 2 and 3.
* The [separate replays](split.py) restrict a single label at a time in the ordinary maximum. [All 30 margins](split.txt) agree to within one unit. Taking the floor once after the restriction recovers one unit in 23 cases.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review residues split
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
