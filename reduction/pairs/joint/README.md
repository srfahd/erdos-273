# An unrestricted estimate beyond a variable prime cutoff

Consider distinct moduli $m=p-1$ with $p\ge5$ prime. Let Q be a listed cutoff. Above Q the distortion takes account of the entire list, including every exception. Under the first multiplier profile of the [phase calculation](../../tail/phase.md), the table below bounds the sum of all stage payments at primes q>Q. The original multipliers are 1 through 7, then 1.48, 1.49, 1.52, 1.47, 1.61, 1.59, 1.57, 1.60 through 37, then 20/13. The alternative column sets c_q=17/10 only for Q<q≤1,000,000. Each row of that column uses a separate measure. No bound on exponents, moduli, number of classes, or number of prime factors is imposed.

| Q | Original, any placement | Alternative, any placement |
|---:|---:|---:|
| 4300 | 0.017041 | 0.016440 |
| 10000 | 0.008393 | 0.007974 |
| 30000 | 0.003083 | 0.002881 |
| 50000 | 0.001876 | 0.001744 |
| 70000 | 0.001344 | 0.001246 |
| 100000 | 0.000932 | 0.000862 |
| 140000 | 0.000657 | 0.000608 |
| 200000 | 0.000451 | 0.000418 |
| 500000 | 0.000168 | 0.000159 |

These estimates leave the principal difficulty in the intermediate primes unresolved.

## Conditional counts

For the [prescribed placement of 28 classes](../../mixed/README.md#1-placement-and-measure), let q be the largest prime factor of a modulus and k the number of its distinct prime factors above 7. A cover with this placement must meet every count below. Each count concerns the interval 101≤q≤Q and k≥4. The two middle columns bound the cost of **all** moduli with q>Q for this placement, without any restriction on k. They are rounded up for display. The proof uses the unrounded alternative column.

| Q | Original, 28 classes | Alternative, 28 classes | Required count through Q |
|---:|---:|---:|---:|
| 4300 | 0.014895247 | 0.014433417 | — |
| 5000 | 0.013261610 | 0.012813622 | — |
| 10000 | 0.007417038 | 0.007074773 | 48 |
| 20000 | 0.004019506 | 0.003791376 | 125,203 |
| 30000 | 0.002760149 | 0.002588585 | 293,736 |
| 50000 | 0.001689563 | 0.001575236 | 546,542 |
| 70000 | 0.001214355 | 0.001129044 | 704,732 |
| 100000 | 0.000845331 | 0.000784495 | 852,304 |
| 140000 | 0.000597993 | 0.000554927 | 964,843 |
| 200000 | 0.000411792 | 0.000382954 | 1,057,449 |
| 300000 | 0.000267833 | 0.000250716 | 1,133,893 |
| 500000 | 0.000154238 | 0.000146895 | 1,197,277 |
| 1000000 | 0.000073145 | 0.000073145 | 1,244,185 |


The counts are cumulative. The intervals overlap, so their counts cannot be added. In particular at least 48 such exceptions are required through 10,000 even if the system has arbitrarily many exceptions at larger primes.

## Additional sieve and its two ranges

Use the proof of [the phase bound](../../tail/phase.md) with these changes. Write T=S 17^l 19^m M H. Here S is 13-smooth, M involves primes 23 through 499, and H has primes from 500 to q−1. For a uniform random divisor of each factor outside S and exponent e with mass (q−1)/q^e, write a for their product times q^e. Write B for the count of even b dividing S with gcd(1+ba,15015)=1. Whenever 17 does not divide a impose 17∤1+ba. Whenever 19 does not divide a and S≤10^8 impose 19∤1+ba as well. Every eligible modulus passes these tests because 1+ba>19. The product D=(l+1)(m+1)τ(M)2^Ω(H) dominates the number of choices of divisors outside S. Conditional Jensen gives

    g_c(Z_q(T)) ≤ E[g_c(DB/(q−1)) | T],   g_c(z)=(cz−c+1)_+.

In each of the two bands S≤10^8 and 10^8<S≤10^14 form the same threshold functions as before. For each phase r modulo 15015 integrate (B−t)_+ over S before maximizing over the available units modulo 17 and 19. These units do not depend on S. The bands may be maximized separately. The argument of sieve19.cpp selects a table as follows.

| Argument | Band | Additional primes |
|---:|:---|:---|
| 13 | upper | none |
| 17 | upper | 17 |
| 113 | lower | none |
| 117 | lower | 17 |
| 119 | lower | 19 |
| 19 | lower | 17 and 19 |

For each band and each table, apply the same rearrangement to the expected counts of divisors of squarefree M with k≤32 prime factors. M now starts at 23. Multiplication by the fixed part 17^i 19^j w q^e of a is a permutation modulo 15015 for each fixed divisor w of H. For the other M, use the maximum over r. The group weights, compact convex decomposition and upward bins for the first moment are those of phase.md. S>10^14 is charged by the full omitted first moment of its even divisor count. Its third moment is treated by subtraction on the unsieved retained states, then adding the sum of the two band maxima without testing 17 or 19.

For each of p=19,17 in that order, if T_p=k the uniform choice of divisor exponent uses the test by p once and omits the test k times, except that no test by 19 is used in the upper band. Shift the first-moment bins by log2(k+1), rounded up, and sum those k+1 terms times Pr(T_p=k). In the upper band the two choices for p=19 coincide. Exponents k>20 send at most 23 c_p/p^21 times the total first moment of the weaker estimate to overflow, since this weaker test admits all candidates of the stronger one. The two tables for p=17 already include the integration over 19. The same coefficient bound therefore applies to the second merge.

## Six rows in the prescribed placement

The optional weighted calculation uses [the six-row table](../../test/prices.txt) and the row weights from [the activation proof](../activation.md). For even S write x for the 7-smooth part of S/2. Multiply its point mass by

    6β(x/3)                                           if 3 divides x,
    2e(x) + (2/3)e(3x) + (1/3)e(9x)                  otherwise,

where e(x)=α(x)−β(x) denotes the price difference here. Indeed the full term of the six-row estimate has argument 3X while the second term has argument X/3^T3. The law of X at x is 8/(35x), and the corresponding scalar point mass at 2x is half as large. On the second term sum the geometric masses over T3, using the equality e(3^j x)=e(9x) for j≥2. Each multiplier is in [0,1] since β≤1/6 and α−β≤1/3. These weights are independent of all sampled divisors outside S. All omitted smooth states can retain the scalar weight 1. The third-moment estimate uses the same weighted retained states and scalar omitted states. This step uses the full earlier density caps and does not depend on any bound on the number of exceptions.

## The variable choice of multipliers

For each block [n,m) containing t primes, overestimate each valuation using tails c/n^j. All primes in a block are given the same c=a/b. The blocks break at the specified cutoffs and at 1,000,000. The multiplication of the first-moment vector for the large primes uses the same convolution with clipped indices as [the scalar calculation](../../tail/finite.md). The factor at j=0 is 1−c/n and at j≥1 it is 2^j c(n−1)/n^(j+1), with the rest of the geometric sum included at 36. The third moment gains a factor at most (1+7c/(n−8))^t.

If the initial bin has representative x_i and the clipped exponent is j, the scalar charge per unit of first moment after updating for the whole block is bounded above by

    (a/(n−1) − (a−b)/(2^j x_i))_+ / b.

The subtracted term is zero at overflow. The formula is increasing in the bin representative. The array of first moments over the initial bins is fixed, so the sum over i can be computed by suffix sums. Entries of the arrays are upper bounds in units 10^−30. Reciprocal factors inside the subtraction are rounded down.

The original profile is evaluated forward. Save a copy of the large-prime moment vector and the third moment at each cutoff. The alternative continuation can be evaluated backwards for all cutoffs together. Let h_j be the preceding scalar charge summed over i and let m_k be the clipped first-moment kernel for one entire block. Given the future cost coefficients C_j and a current index j immediately before the block, the new coefficients are

    C'_j = Σ_k m_k (C_min(36,j+k) + t h_min(36,j+k)).

This follows from the same clipped convolution, by interchanging two finite sums. All coefficients are nonnegative, so rounding up at every step preserves the bound. At each cutoff take the inner product with the saved vector from the original profile. Multiply the saved third moment by the product of the alternative growth factors for the remaining blocks. Beyond N=300,000,000 the multiplier is again 20/13, and the bound E/N² in phase.md applies to either schedule.


## Combining the covered mass and the charges

Fix Q in the conditional table. Distort against every actual class with q>Q, and through Q use the [activation proof](../activation.md) for exceptions with 101≤q≤Q. Earlier caps and all comparisons there are unchanged. In particular an excluded class with q≤Q can be charged by its original individual bound, since all its coordinates lie in this earlier range. For q>Q the unrestricted comparison only requires the earlier conditional caps and the unchanged small-coordinate marginal, independent of which exceptional classes were chosen for distortion.

Let R and E be the remaining 7-smooth mass bound and the cost through 97 in [the pair calculation](../README.md#2-a-cover-with-the-prescribed-classes), respectively. The full bound for nonexceptional classes above 97 was P=71942201459625/10^16. Let H be the smallest of 10000, 100000 and 1000000 that is at least Q. If A(H) is the corresponding numerator of [the high table](../high.txt), then

    P − A(H)/10^16

bounds the nonexceptional charge from 101 through Q. Indeed [high.cpp](../high.cpp) adds the same nonnegative integer charge for each q to every applicable row, and adds the identical infinite remainder to all rows. Thus the difference of the rows at 173 and H is the exact sum of the computed upper charges for 173<q≤H. The finite charges through 173 remain unchanged. This subtraction uses the common decomposition of the certificate. No lower estimate of the actual payment at q>H is required.

Write T(Q) for the alternative charge in [placement.txt](placement.txt). The sum of the exceptional charges with 101≤q≤Q must be at least

    R − E − P + A(H)/10^16 − T(Q).

For a fixed Q all such charges have the original multipliers, including every charge involving a modulus above 9·10^9. To bound any n of them, take the n largest upper bounds from the original activation enumeration, allowing q above Q in that auxiliary list. This only enlarges the selection. The [exterior bound](../activation.md#finite-calculation-and-exterior) shows that the 1,336,346 charges above 1.45·10^−9 dominate any subset of at most that size. All displayed counts lie in this range. [count.txt](count.txt) gives the floor of the required sum at scale 10^17, the first count whose cumulative sum exceeds that floor, the preceding cumulative sum and the next charge. The program checks that the floor is strictly below the rational threshold for each row.

## Reproduction

Use the earlier certificates as specified in [the pair proof](../README.md#4-verification) and [the activation proof](../activation.md#reproduction). From this directory run

    python3 -B check.py

This compiles [sieve19.cpp](sieve19.cpp) with integer overflow trapping, builds the tables in a temporary directory, runs [joint.py](joint.py) and checks [uniform.txt](uniform.txt) and [placement.txt](placement.txt). In both outputs the first line is diagnostic and the payment numerators have denominator 10^30. The first group applies to the original profile, the second to the alternative measure for that cutoff.

The last step runs [count.py](count.py), which can also be run alone. This makes a temporary copy of [activation.cpp](../activation.cpp) with one print loop inserted after sorting, rebuilds both input tables from [cell.cpp](../cell.cpp), and checks the compressed prices against the six-row input. It uses the 1,336,346 charges in memory. No file of individual charges is required. The driver checks the output against [count.txt](count.txt).

For an additional check use the following command. It also recomputes the changed schedules at 4300 and 200000 by forward evaluation of the same bins and checks agreement with the backwards calculation within 10^−18.

    python3 -B check.py --direct
