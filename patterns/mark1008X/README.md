# Removing 576 and testing the two possible widths of 1008

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the quarter theorem](../quarter352X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 and 210 in the progression of 42 modulo 6. Suppose 270 has even residue and 180 lies in transformed region 5.

**The normalized triple `3XL01` is impossible.** Thus when 88 is in quarter 3 and 112 in eighth 0, the class at 396 must lie on the half of 28. The proof allows both remaining placements of 432.

## Common tests

Assume that 88 is in quarter 3, 112 in eighth 0 and 396 on the half of 60. Use the same [physical counts as in the localization of 486](../third486X/README.md), including 352 in sixteenth 3, and restrict 240 to the [three addresses modulo 24](../loc240X/README.md). Keep the mixed intersection saving in region 1. No mark is used for 240 or 540.

In region 5, [486 occupies the third opposite 180](../third486X/README.md#conditional-theorem). Hence the 41 rows left after the ordinary deletions have 14 unmarked rows, 18 with 180 alone and nine with both 180 and 270. Apply the [two discounts](../third486X/README.md#the-two-discounts) with complementary heights **14 and 32**. Use the ordinary price of 180 at height 27 before these discounts.

In region 3 use [the disjoint columns of 96, 192 and 256](../restoreX/README.md#conditional-theorem). The [class at 576](../pureInterX/README.md#conditional-theorem) occupies four additional columns on the wide rows, with transformed residues 7 modulo 8 and 3 modulo 9. These four columns meet only wide rows. Delete all four and set the price of 576 everywhere to zero.

Write $d$ for the remaining number of columns 11 modulo 16. The twelve columns of 96 and 192 are in this family. Thus $d$ is 3 or 4. The surviving columns are

* $31-d$ columns 7 modulo 8 on 27 rows, forming rectangle $A$,
* $d$ columns 11 modulo 16 on 54 rows, forming rectangle $B$.

For the ordinary test use all 31 columns on the wide rows and any three of $B$ on the other 27 rows.

### Weighted test

Give weight one to $A$ and one half to $B$. The demand in units of $1/62208$ is $31\cdot27$. Use [the argument for two rectangles](../fifth180V/weighted3.md#proof) with total width 31. In detail, at fixed auxiliary ranks the labels of binary valuation at most two can be enlarged on both rectangles. The other labels occur in at most one rectangle. By increasing differences their incremental contribution on the lower half of compressed $B$ is at most that on the upper half. Fold these increments into the first $d$ columns of $A$, using $d\le31-d$. Only the common list remains on $B$ with half weight. Passing from $d=4$ to $d=3$ replaces a pair of half-weight common lists by one larger list at each height of $A$.

The resulting upper bound is the full compressed list on 28 columns and 27 rows plus three half-weight columns of binary rank two on 54 rows. This gives the following occupied fractions for the mixed histogram and the high profile, with ranks capped at 4 and 2 as usual.

| Binary rank | Ternary rank | Fraction |
|---:|---:|---:|
| 2 | 1 | $3/128$ |
| 2 | 2 | $3/64$ |
| 3 | 2 | $3/4$ |
| 4 | 2 | $1$ |

For a listed pure modulus $m$ other than 576, put $w=256/\gcd(256,m)$ and $h=243/\gcd(243,m)$. The upper count is

```math
\min(w,28)\min(h,27)+[8\nmid m]\frac32\min(h,54).
```

Divide by $\mathrm{lcm}(m,62208)$ and round upwards. The global unlisted allowance still applies.

## The two alternatives at 1008

In the small grid the condition for $1008=16\cdot9\cdot7$ selects one family modulo 16, one row class modulo 9 and one digit at 7.

### S. At most twelve columns in region 3

Use S whenever 1008 is absent, in a different region, or has support on at most twelve of the remaining columns of region 3. In particular S includes the family 11 modulo 16, and the family of 576 since it lost four of its sixteen columns.

In region 3 enlarge the mixed support of 1008 to twelve columns at its ordinary ternary height of 27. In the weighted test, if the class is in $B$, it uses at most $d$ columns. In folding its increments into $A$, it still occupies at most $d$ compressed columns and at most 27 rows. This is because the bound on its height holds after vertical compression and the upper half of $B$ has exactly that height. In either test use the mean of the mixed lists at binary depths four and five for 1008. These give widths sixteen and eight, with all other compressed indicators constant between these endpoints at each height. The identity therefore holds on every prefix integral before differencing and upward rounding. Mixed prices in the other regions are unchanged.

Use [the placement of 336](../half336X/README.md). In the four tags `S0`, `S2`, `S4` and `S6` fix its eighth in region 1 accordingly. These choices do not meet the quarter in which 352 was normalized. Add one individual condition at 7 there, truncating to five before the grouped targets. The [five-condition comparison](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) permits the omission of a sixth condition in the physical counts. Keep all ordinary prices of 336 at its indicated address.

### L. At least fifteen columns in region 3

The only remaining possibility is the family 7 or 15 modulo 16 opposite that of 576, on the wide rows of region 3. At most one of its columns can be lost to 256. Select **exactly fifteen** of the surviving columns in $A$. In `L9` leave the eighth of 336 free and unmarked.

Change only the high terms in region 3. At each point of the selected columns the individual length at 7 is at least $1/7$. For cap $e/1000$ put

```math
\alpha=1-\frac{1000}{7(1000-e)},\qquad
h=\frac{(1000-7e)_+}{7(1000-e)}.
```

Use the [single discount at rank zero of 7](../six/events.md#high-and-pure-bounds) as in [the simultaneous discount calculation](../strong250/README.md#three-discounts-at-once). The guaranteed individual length is present for every value at 5. Thus at rank zero of 7 the available width on the selected columns decreases from $\alpha$ to $\alpha-h$. All positive ranks keep their original bounds. Here $0\le h\le\alpha$. When $h=0$ no adjustment is required.

For $h>0$ split the contribution at rank zero of 7 into width $\alpha-h$ on the whole test and width $h$ on the complement of the fifteen columns. Both terms use the same increasing supermodular [upper functional for high labels](../high389/README.md#a-single-choice-of-law). Compress separately, using the same fixed caps.

* In the ordinary test the complement has 16 and three columns on the two row sets.
* In the weighted test $A$ now has $16-d$ columns, with $d\le16-d$. The same folding proof gives a full rectangle of width 13 and height 27, plus the same three half-weight columns of rank two. Apply the ordinary refined high profile to this rectangle and add $3/128$ at $(2,1)$ and $3/64$ at $(2,2)$.

If $F$ is the original high profile of the test after removing 576 and $G$ is its complementary profile, the profile at rank zero of 7 becomes

```math
F-\frac{h}{\alpha}(F-G).
```

Keep the original mixed and pure prices in L after removing 576. In particular, no saving in a mixed price is claimed from the digit at 7.

## Verification

The [verifier](check.py) uses [five integer lists](weights.gz) in 533 regional tests. Both [fast](fast.txt) and [signed](signed.txt) arithmetic have minimum floor 8511896853 at `3XL01S4`, at scale $10^{15}$. The [grid audit](audit.py) checks [12,288 small traces, 157,360 address projections and 15,858 physical cells](audit.txt) together with the high correction and the pure fees. The [clipping check](review.py) integrates [5,687 prices](review.txt) over eleven distinct clipped tests. The [direct integration](price.py) for regions 3 and 5 checks the weighted histogram, the width of twelve and the discount strips [at the level of mixed prices](price.txt).

After reproducing [the theorem on 486](../third486X/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B price.py "$NOTE25" --signed | diff -u price.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
