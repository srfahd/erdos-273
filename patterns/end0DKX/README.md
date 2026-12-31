# Locating 88 by the sixteenths of 672

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the joint calculation](../batchDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

**The classes at 88, 352 and 240 all agree modulo 8, and 352 and 240 differ modulo 16. The class at 396 lies on the half of 60.** In the [notation of the nine remaining groups](../mark400DKX/README.md#conditional-theorem), the only possibilities left here are `3XL0172`, `3XL0174` and `3XL0176`.

## The quarter of 88

Write $x=2t$ on the transformed large parity, so that a sixteenth, eighth and quarter specify $t$ modulo 16, 8 and 4 respectively. Work in the two large progressions $R_0,R_1$ of 30 and 42. Of the [nine groups](../mark400DKX/README.md), six have the quarter of 88 equal to zero. In each of these six the eighth $e$ of 400 is odd. The tags `qXLihsr` use $i$ for the eighth of 112, $h$ for the half of 396, $s$ for the sixteenth of 352 and $r$ for the eighth of 336.

Use the following exchanges of entire sibling eighths, carrying all descendants and acting only on the large parity.

* For `0XL0046` swap eighths 2 and 6. This gives `0XL0042`.
* In `0XL2h46` swap eighths 0 and 4, carrying 352 to sixteenth 0. This gives `0XL2h06`.
* When $e=5$ swap eighths 1 and 5, so that $e=1$.

The three exchanges fix the quarter of 40, the eighths of 112 and 240 and every ternary coordinate. At the level of transformed addresses modulo 144, exchanging the two eighths inside quarter $j$ adds 72 modulo 144 on the addresses $2j$ modulo 8 and leaves all others unchanged. The [finite check](audit.py) verifies the transport of every permitted price address including the [65 restrictions](../batchDKX/support.txt) and the [later restriction on 540](../right540X/README.md). Hence the three representative tags and $e=1,3,7$ suffice.

## Marking 672

Use the [same physical counts](../mark400DKX/README.md#proof) with the mark of 400 in its odd eighth in $R_1$ only. Append $e$ to the representative tag. In `0XL20061` and `0XL21061` also use the placement of 672, which the support table puts in $R_1$. Since $672=32\cdot3\cdot7$, its projection onto the binary and ternary coordinates within $R_1$ is one sixteenth. Try all sixteen choices $a$, written as a final two-digit suffix. Otherwise append `99` and leave 672 unmarked.

For a marked 672 restrict its address to transformed residue 4 modulo 6 and $2a$ modulo 16. These give the projection modulo $\gcd(672,144)=48$. On its sixteenth in $R_1$ add one individual condition at 7 to the previous count $b$ and truncate at five. This is the [same truncation as at 336](../meet336X/README.md#proof), keeping the full price of 672. Recompute the physical coefficients and the [intersection credit](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). Both clipped prefixes in $R_0$ are unchanged.

Each of the seven comparisons without a mark of 672 and the 32 with a mark has positive margin. Thus quarter 0 of 88 is excluded. In all three remaining tags the quarter of 88 is 3, 352 lies at sixteenth 7, 240 at eighth 3 and 396 on half 1. This gives the stated congruences, since the prefix permutations and translation preserve equality and inequality modulo each power of 2.

## Verification

The [verifier](check.py) uses [nine integer lists](weights.gz), reusing one list over the sixteen choices in each split. The 39 comparisons use 4,968 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `0XL2106102` and equals 96627232 in [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [384 transports](audit.txt), including all 24 cases before taking representatives and every actual sixteenth of 672. It checks 755,328 projected addresses during transport and 1,227,408 in the comparisons, together with 61,542 physical cells. The [direct integration](review.py) checks [5,687 clipped prices](review.txt) on eleven distinct tests.

Reproduce [the nine groups](../mark400DKX/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
