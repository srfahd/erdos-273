# Locating 240 when 88 is in quarter 3 and 180 lies with 30 on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to separate the two pairs in the progression of 42](../common0Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be 3 and the normalized eighth of 112 to be 0. Write $R_0,R_1$ for the progressions of 30 and 42 respectively and $H$ for the half of 28. Thus 180 lies in $R_0$ on $H$.

**The class at 240 cannot lie in $R_1$.**

## Positions

By [the separation of the two pairs](../common0Q/README.md), take the normalized tags `3dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) with $y=e\ne0$ and $3\mid u$. As in [the other quarter](../right240Q/README.md#positions), there are two pairs $(y,u)$ in B, two in C and one in each of D and F, and either half $h$ at 396. This gives twelve tags.

Suppose 240 lies in $R_1$. Write $x=2t$ in transformed coordinates on the large parity. Append two digits $r,s$.

* Restrict 240 to $x\equiv4\pmod6$ and $t\equiv r\pmod8$, with $r=0,1,2,3,4$. The exchanges of sibling eighths $5\leftrightarrow1$, $6\leftrightarrow2$ and $7\leftrightarrow3$ preserve the prescribed eighth of 112, the quarter of 88 and all other prescribed addresses.
* If $r=1$ and the tag is `3DL01011` or `3FL01011`, restrict 400 to $t\equiv s\pmod8$ with $s=0,1,2,3,4,5$. Indeed the first exchange is now unavailable, but the other two still preserve every prescription. Transport all descendants along. Otherwise take $s=9$, allowing every position of 400 on the large parity.

This gives $12\cdot5+2\cdot5=70$ comparisons.

## Physical counts and prices

Apply [the preceding comparison](../right240Q/README.md#physical-counts-and-prices) with the actual quarter of 88 and eighth of 112. Use the same representative ninths for 180 in $R_0$, keeping the two or three additions on $H$. Include 200 thousandths at 5 on eighth $r$ in $R_1$ wherever this leaves the individual length at most 648 thousandths.

For $s\ne9$, add 40 thousandths on eighth $s$ in $R_1$ for $400=16\cdot25$. This gives individual length at most 688 thousandths. Use [the same bounds through 688](../inner180Q/README.md#physical-counts-and-prices). Keep the original credits and clipped prices in $R_0$, the grouped pair 70 and 210, the mark of 330, the rectangle of 462 and all [296 increments](../all296DV/README.md). Leave 352 free and unmarked. In particular its deduction remains in force. There are no ternary unions.

All margins are positive. This excludes the assumed position of 240.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) shared by B and C, and by D and F, with one additional list for `3CL0101119`. Recompute the prices and physical counts in each comparison. Normalize the base, intersection saving and each increment by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 7,569 tests per mode. The least resulting floor at `3CL0101119` is 1981506959 in [fast mode](fast.txt) and 1981506960 in [signed mode](signed.txt).

The [audit](audit.py) checks the permutations at 240 and 400, the row multisets for all three positions at 180, the [addresses, cells and deductions](audit.txt). The [price review](review.py) checks [9,823 clipped prices](review.txt) by direct integration. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

Together with [the exclusion for quarter 0](../right240Q/README.md), this forces **240 in the progression of 30 throughout this family**. Indeed [240 has odd residue and a private point](../right240X/README.md) and 6 covers the remaining odd progression.

The [replay](replay.py) starts with the 66 positions after the [two coincidences](../inside180Q/README.md#combined-replay). It checks [the separation of the two pairs](../common0Q/README.md), the two calculations for 240 on the remaining 36 positions and the two independent calculations for 352 when the quarter of 88 is zero, for [eighth 0](../match352DV/README.md) and [eighth 2](../second352DV/README.md). These last two apply before separation. The five blocks give [374 comparisons with 50,785 tests per mode](check.txt). Use the full option to regenerate 20 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
~~~
