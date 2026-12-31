# Locating the third of 270 when it lies with 42 and 396 is on the half of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to restrict 420](../right3420C/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let $R_0,R_1$ be the progressions of 30 and 42 respectively modulo 6 and $H$ the half of 28. Thus 270 lies in $R_1$ and 396 lies outside $H$.

**The residues of 270 and 198 differ modulo 9.**

## Proof

Suppose they agree. In [the two remaining positions](../right3420C/README.md#the-positions) this means `3CL01011`. Hence 420 lies in $R_0$ on $H$. Write $x=2t$ on the large parity. Append the eighths $k,f$ of 336 and 400 and the sixteenth $r$ of 352, writing 9 for an unspecified position within its known domain. Use
~~~text
909 929 949 099 213 233 237 413 433 437
~~~

If 400 is on an even eighth take $f=0,2,4$ by exchanging sibling eighths 6 and 2 as necessary, leaving 336 unspecified. Otherwise take $f=1,3$ and independently $k=0,2,4$. For $k=0$ drop the restriction on 400. In the remaining cases normalize the sixteenth of 352 in quarter 3 as in [the other half of 396](../half3CQ/README.md#proof). These permutations preserve eighth 0 of 112 and all prescribed quarters, carrying finer descendants along.

Use [the physical comparison and prices](../half3CQ/README.md#proof) with the actual half of 396. For $f=9$ leave 400 unmarked and allow all even $x$ in its price. When $k\ne9$, require $x\equiv2k\bmod16$ at 336 in addition to $x\equiv4\bmod12$. In $R_1$ on this eighth add one condition at 7 and truncate the count at five. Keep the full ordinary mixed price of 336. Omit its additional increment from the [296 deductions](../all296DV/README.md) when marked, as also for 352 when $r\ne9$.

Use [the overlap of 198 and 396 with 270](../end0CQ/README.md#overlap-with-the-pair-at-11). In the fixed count at 7 include 336 when marked and the test lies in its prescribed eighth. This concerns the full physical list before compression, even if a sixth condition was omitted in the physical coefficients. At 11 count 22 and 66, and 88 when the test lies in its quarter. Use both 198 and 396 in the increment if the test lies on the half of 396, and 198 alone otherwise. The exceptional ninth of 270 still has at least the ordinary discount at every binary position.

All ten margins are positive. Therefore the only remaining tag here is `3CL02021`.

## Verification

The [verifier](check.py) uses [ten integer lists](weights.gz) and 1,573 regional tests per mode. Normalize the base, intersection saving, additional deductions and overlap as in [the quarter 0 comparison](../end0CQ/README.md#verification). The minimum floor at `3CL01011929` is 1725484144 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [384 placements, 314,720 projected addresses and 16,434 physical cells](audit.txt) as well as the deductions. The [price review](review.py) checks [7,755 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
