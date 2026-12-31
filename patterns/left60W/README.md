# The common digit of 70 and 210 differs from the digit of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**The common residue of 70 and 210 modulo 5 differs from the residues of 10, 30, 40 and 60.** There is no assumption on the witness sets.

## Nine comparisons

By [agreement](../agree101W/README.md) and [the exclusion of 40](../same40W/README.md) it remains to exclude 60. Suppose the common digit is that of 60. Use [the two placements at 250 and 270](../same60W/README.md), so 250 is odd and 270 lies in $R_0$ with a private point. The digit of 270 therefore differs from those of 10 and 30.

By [the three-quarter theorem](../closeCross/README.md), the first witness set contains an even quarter. There the [first test](../liftR1/README.md#private-columns-in-the-progression-of-30) requires three distinct rows at 10, 30 and 60 and the lift at 150 outside these rows. Thus the four digits of 10, 30, 60 and 150 are distinct.

Use the coordinates and quarter normalization of [the preceding calculation](../same60W/README.md#proof). Keep 126 on third 0 in $R_1$ and put 270 on ninth 0 in $R_0$ by an independent permutation. The first field of a tag is the quarter of 88. Use `1L` for quarter 1 with no further digit information. For each of quarters 0 and 3 use four suffixes, representing the following alternatives.

* In A, 40 agrees modulo 5 with 10, 30 or 150. The [private point of 40](../spot40/README.md) already excludes the first two possibilities, but the enumeration can retain them.
* Otherwise, since 40 differs from 60, the five digits of 10, 30, 40, 60 and 150 exhaust the residues. In D, 6 and F the digit of 270 is that of 40, 60 and 150 respectively.

## Physical counts and prices

Retain [the shortening of 70](../same60W/README.md#shortening-70) on the half $H$ of 28 in $R_0$, the grouped pair throughout $R_1$ and the same counts at 7 and 11. Write $Y$ for ninth 0 of $R_0$. With $t$ the binary eighth in $R_z$, the nominal length at 5 in thousandths is

```math
a=208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]
+200[z=0][t\text{ even}]+200[Y].
```

Here 250 contributes eight in both regions. Retain the region of 270 and the parity of 250 in mixed prices.

Take the following reductions $s$ in $R_0$, using zero elsewhere.

| Suffix | Support | $s$ | Justification |
|---|---|---|---|
| A | All of quarter 1 | 40 | Either 40 covers 150 or one of 10 and 30 covers all of 40. In the latter case omit just one lift modulo 25 of the row of 40. |
| D | Quarter 1 of $Y$ | 200 | 40 covers 270. |
| 6 | Even quarters of $Y$ | 200 | 60 covers 270. |
| F | All of $Y$ | 40 | 270 covers 150. |

The covered lift in A is measured on the axis at 5 within the physical fibre. No new modulus is introduced. Use the same [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30) as for deleting a whole condition. Indeed the length of the deleted part is $1/25$ in either case. With cap $d/1000$ put $a'=a-s$ and take credit

```math
\frac{(a-d)_+-(a'-d)_+}{1000-d}.
```

Keep the full nominal singleton inputs for mixed prices. The credit is computed before compression and used only once. The threshold at 5 for the other terms uses $a'$. As in [the bounds with a reduced selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure), evaluate the physical bounds first at $\min(a',800)$ and where $a'>800$ multiply only the pure coefficient by $(1000-a')/200$. These cells all lie in $R_0$. Indeed the selected mass is at most $(1000-a')/(1000-d)$. On $H$ no event remains, and on the other half the [enlarged event of 70](../q0180/enlargement.md) fills the selected measure since its capacity is $200/(1000-d)$. This applies even when the digit of 270 coincides with that of 70. There is no additional intersection credit.

The [nine margins](signed.txt) are positive in both modes. This contradicts coverage and proves the exclusion.

## Verification

The [verifier](check.py) uses [nine lists](weights.gz) and 1,548 regional tests per mode. It rounds the normalized base and aggregate saving separately down in units of $10^{-15}$. The minimum sum is 3582298761 in both [fast](fast.txt) and [signed](signed.txt) arithmetic at `0F`. The [audit](audit.txt) checks 48 nominal positions for the quarter and two digits, 283,248 address projections and 33,948 physical cells with multiplicity. There are 127 tests in $R_0$ omitting 70, 141 retaining it and 491 grouped tests in $R_1$. The [price review](review.txt) uses a direct integration on the two large regions.

Use [the same external files and evaluators](../same60W/README.md#verification) in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
