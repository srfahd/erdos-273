# Locating 352 in quarter 3 when 270 avoids the third of 126

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 240 in quarter 3](../right3240Q/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111` with normalized quarter 3 at 88 and eighth 0 at 112. Denote by $R_0,R_1$ the progressions of 30 and 42 modulo 6 respectively, and by $H$ the half of 28. By [the exclusion of the common third](../double126Q/README.md), 270 lies in $R_0$ or in $R_1$ outside the third of 126.

**The class at 352 lies in the quarter of 88 and has a private point.** Its digit modulo 11 therefore differs from that of 88.

## Positions

By [the separation of the two pairs in the progression of 42](../common0Q/README.md), take the normalized tags `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) with $y=e\ne0$ and $3\mid u$. The assumption on 270 leaves C, D and F. Thus $u=0$ throughout. In C take $y=1,2$ and in D and F take $y=1$. Both halves $h$ at 396 are allowed.

In transformed coordinates write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ in $R_z$. The class at 240 is in $R_0$ by [the exclusion of the other progression](../right3240Q/README.md) and [the parity and privacy of 240](../right240X/README.md), since 6 covers the remaining odd progression. Use [the same domains and physical marks for 180 and 336](../common0Q/README.md#physical-counts-and-prices) and [the parity of 400](../parity400Q/README.md). Thus 180 lies in $R_0$ on $H$, 336 lies in $R_1$ on $H$, and 400 is on the large parity.

Suppose 352 is absent or outside the quarter of 88. Append `rfvs` to the tag.

* $r,f$ are the eighths $t\bmod8$ of 336 and 400 respectively, with 9 leaving an eighth free.
* $v$ is the third of 180 in $R_0$. In C use $v=0$ as the only prescribed ninth of 270 lies in $R_1$. In D and F leave ninth 0 of 270 fixed in $R_0$ and interchange thirds 1 and 2 as necessary to reach $v=0,1$.
* For 352 require $x\not\equiv6\bmod8$. For $s=0,1$ additionally require $x\equiv s\bmod2$. Use $s=9$ for either parity. Absence is allowed by nonnegativity in the maximum price.

For $h=0$ use `rfs` equal to `999`. For $h=1$ the following table specifies `rfs`, inserting $v$ before the last digit to form the actual suffix.

| Group | Codes `rfs` |
|---|---|
| C | `909`, `929`, `949`, `099`, `219`, `239`, `410`, `411`, `439` |
| D, F | `909`, `920`, `921`, `949`, `099`, `210`, `211`, `239`, `410`, `411`, `439` |

Indeed the sibling exchanges of eighths $2\leftrightarrow6$, $1\leftrightarrow5$ and $3\leftrightarrow7$ preserve every quarter and eighth 0 of 112. Transport all descendants along. If 400 lies in an even eighth reduce its eighth to 0, 2 or 4 and leave 336 free within $H$. Otherwise take $f=1,3$ and independently $r=0,2,4$. For $r=0$ we can drop the extra restriction on 400. This gives $2(1+9)+4(1+11)=68$ comparisons.

## Physical counts and prices

Use [the comparison with 296 deductions](../all296DV/README.md). Restrict 240 to $x\equiv0\bmod6$ without marking it. In $R_0$ mark 180 at 5 on $H$ in third $v$ by adding 200 thousandths only where the previous length is 448 thousandths, as in [the separation argument](../common0Q/README.md#physical-counts-and-prices). Keep the original credits and clipped prices.

For a prescribed eighth of 336 or 400 impose $x\equiv2r\bmod16$ or $x\equiv2f\bmod16$ respectively at that label. In $R_1$ on the specified eighth, add one condition at 7 for 336, truncating the count to five, or add 40 thousandths at 5 for 400 wherever the resulting length is at most 648 thousandths. These are [the earlier eighth marks](../second352DV/README.md#physical-counts-and-prices). Retain the grouped pair 70 and 210, the mark of 330, the rectangle of 462 and the mixed intersection saving. Omit the increment of 336 from the 296 deductions precisely when its eighth is specified. The ordinary mixed prices remain in full even on cells with a truncated physical count. There is no binary or ternary union.

## An overlap at 198

Only in case C with $y=1$ use the [increment before sorting](../discount126Q/README.md#an-increment-before-sorting) with the 11-condition from 198 in place of the 7-condition from 126. For a test in $R_1$ let $T$ be its set of sixteenths. Count in $b$ the 7-conditions present throughout the test from 42, 28, 112 and the marked 336. Count in $c$ the 11-conditions present throughout from 22, 66 and 88. Keep the rectangle from 462. With $P$ the same pair loss, use

```math
\tau=P(b,c+1)-P(b,c).
```

The subtraction of $\tau[j\equiv1\bmod3]$ from the rank-zero pair loss preserves nonnegativity, monotonicity and supermodularity on the complete physical lists conditioned on the fixed labels, since this indicator is the occurrence of 198. No increment from 396 is needed here.

Let $D(t,j)$ be the discount at 5 on the physical cell. Ninth 1 carries 270. At each $t$ the other eight ninths have equal discount, at most $D(t,1)$. Indeed even when the 40 thousandths for 400 are omitted on ninth 1, the exceptional length exceeds the ordinary length by 160 thousandths. Hence the same [sorting argument](../discount126Q/README.md#keeping-the-modular-contribution) places only ordinary profiles in the first three sorted ninths. The physical third of 198 contains ninth 1 and two ordinary ninths. Subtract the excess

```math
\frac{\tau}{864}\sum_{t\in T}\big(D(t,1)-D(t,0)\big)
```

once per test on the complete list. The original prefix comparisons still apply to the rest of the sorted bound.

Every margin is positive, which contradicts the assumed absence or location of 352. Deleting a redundant 352 would preserve the hypotheses, including privacy of 270. The last assertion follows from $88\mid352$.

## Verification

The [verifier](check.py) uses [22 integer lists](weights.gz), one for each choice of group C or D/F, half $h$ and code `rfs`. It recomputes every price and physical count. Normalize the base, intersection saving, individual deductions and overlap separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 9,924 tests per mode. The least resulting floor at `3CL020212109` is 60060528 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [the placements, addresses, physical comparison, deductions and overlap](audit.txt) independently. The [price review](review.py) checks [the clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
