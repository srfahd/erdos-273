# Two private lifts of 330 and separation at 11

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use orientation `1010Y`. The progression of 42 modulo 6 is $R_1$. A private point belongs to just one class of the cover.

In [all nine tuples](../thirds0103/status.md#counting-the-remaining-assignments), **330 and 198 differ modulo 11** and **private points of 330 occupy at least two residues modulo 990**. They occupy all three lifts of 330 modulo 990 except possibly in `333T` and in `555T-ESL`.

In `333D` these assertions follow from [the first result on three private lifts](../pair330/README.md#three-private-lifts). This page treats the remaining eight tuples. The argument works on the original grids of those tuples and imposes no placement hypotheses on 432 or 576.

## Common comparisons

Use the [orientation and width conventions](../allT/README.md#reduction-and-comparisons) and the [support bound for unlisted labels](../tail355/README.md). In addition to [198](../allT/README.md#conditional-theorem), the classes of [330](../pair330/README.md#conditional-theorem), [336](../all336/README.md#conditional-theorem), [378](../marks378/README.md#conditional-theorem) and [396](../all396/README.md#conditional-theorem) are all in $R_1$, with 336 in the half of 28. Restrict the price of 330 to region 1. In every other region omit the final prices of 336, 378 and 396. In region 1 tests wholly in the opposite half omit the final price of 336. This keeps the ordinary price for each of those labels in every test it can meet.

For each of ELL, ELS, ESL and ESS at 112, 352 and 448, apply both alternatives of the [H1 and G270 split](../pure576/README.md#split-in-1010y) in region 0. In H1 use the overlap credit and in G270 shorten the ternary support of 70. This includes the stated 80-row version for `330T`. The two alternatives always use the same weights. The changes below are in the calculation of the mixed prices in region 1. All high and pure bounds remain unchanged.

## Omitting lifts with no private point

As $\operatorname{lcm}(330,9)=990$, the three lifts of 330 correspond to its three possible ternary thirds in region 1. When a lift has no private point, that lift may be omitted. For the other labels keep their full supports. Every test in region 1 has the same binary width in each of its $n$ ternary rows. Here $n=80$ in `331T` and `551T`, and $n=81$ otherwise. We use [binary then ternary compression](../fine70/README.md#when-270-has-digit-g). For the ordinary mixed calculation let $A$ denote the vector of unrounded increments, and let $C$ denote the same vector with 330 assigned ternary depth two in place of one. In either case 330 contributes one restriction at 11 on its event at 5. The rank-zero correction at 5 does not use 330.

* **`triple`.** Suppose one lift has no private point. The remaining support of 330 uses the entire tested binary width in at most 54 rows. Use the upper bound 54 in compression. At every compressed binary position, 330 occurs in the inner 27 rows and in 27 of the outer $n-27$ rows. On the outer rows the ternary rank is one, so all other indicators are constant there. Therefore the mixed price bound is $(27A+(n-54)C)/(n-27)$. This calculation covers every string except those of `333T` and the string ESL of `555T`. Its positivity proves the three-lift assertion. In these cases equality modulo 11 between 330 and 198 is also impossible. Along with membership of both in $R_1$ it would give agreement modulo 66, so 198 would cover a whole lift of 330 modulo 990.
* **`single`.** For the exceptional strings suppose that at most a single lift contains private points. Give 330 the full 27 inner rows. The resulting price vector is $C$. Positivity proves the assertion about at least two private lifts.

## Separating the supports of 198 and 330

For the same exceptional strings make a second, independent comparison, called **`same`**. Assume that 330 and 198 agree modulo 11. The third of 198 in region 1 is the region where its binary and ternary conditions hold. There 198 already covers every point of 330, so omit 330 on this third. No assumption on which lifts contain private points is needed.

The two labels are compulsory in this comparison. Treat the indicator of the third of 198 as a single input. At a physical point where the indicator is zero use 330, which gives one restriction at 11 on its digit at 5. Where the indicator is one use 198 alone, which gives one restriction at 11 across the whole axis of 5.

To see why this input can be compressed with the other labels, fix the discount $H$ at rank zero of 5. Use the [ordinary singleton calculation](../rederive339/README.md#singleton-loss-and-spare-capacity) or the [double-event calculation](../join210/README.md#suppressing-two-targets-with-a-common-digit), as appropriate. The targets for the spare capacity rule have low type $5\cdot7$, whereas 330 has low type $5\cdot11$. Neither 330 nor 198 changes the singleton length at 5. Thus the rule is unchanged by the indicator. At every positive rank of 5 the two alternatives have identical pair-loss inputs, including the same individual length $1/11$. At rank zero only the second alternative has this additional length.

For either fixed value of the indicator, the discounted upper functional is increasing and supermodular in the other labels. The increase from zero to one is the marginal cost of a single added restriction at 11 in the [pair loss](../rederive339/README.md#pair-loss), multiplied by the nonnegative rank-zero width $1-\gamma_5/5-H$. This increase is nonnegative and nondecreasing in every other input by increasing differences of the pair loss. This proves the required joint property with the single indicator. The undiscounted rank-zero term has the same property. Hence the [sorting rule for the discount](../loss0100/README.md#sorting-the-discount) applies unchanged.

After compression the indicator occupies the inner 27 rows. Only now telescope the mixed loss in the stored order within each rank. In the inner rows use 198 and skip 330. On the outer rows use 330 and skip 198. This step uses the ordinary sublist bound separately at each rank. Let $B$ be the vector obtained by omitting 330 everywhere. At ternary rank one, $B$ and $C$ agree. At higher ternary ranks $A$ and $C$ agree. Thus the required vector is exactly $A+B-C$. The common rank-zero correction is counted once. This proves the comparison used for the last restriction at 11.

## Verification

The [verifier](verify.py) checks all 74 comparisons using 33 vectors. The [transcript](replay.txt) records 9,304 regional tests, 3,370 double events and 348 width checks. The minimum normalized lower bound rounded down at scale $10^{15}$ is 7,460,263,042. The H1 credit is added after separately rounding down the signed margin and the credit on this scale.

Use [the external inputs](../choice389/README.md#replay) and run in this directory.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The transcript uses `--fast --paired` to enable the [optional integer accelerators](../digit210/README.md#exact-checks). The Python calculation directly selects the required rows. In the accelerated calculation the `triple` bound rounds both endpoints and their weighted mean upwards. In `same` the cost of each label at scale $10^{16}$ is bounded by

```math
\lceil A_m\rceil+\lceil B_m\rceil-\max(0,\lceil C_m\rceil-1).
```

To compute $B$ assign the inactive depth 12, above the maximum ternary rank 9 used by the kernel. With `--cross` in addition to the two acceleration flags, the checker compares these bounds against the direct calculation, allowing at most one unit per label of extra rounding for `triple`, zero for `single` and two for `same`.
