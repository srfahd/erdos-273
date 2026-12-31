# The digit of 270 after the lift of 100 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the shared lift calculation](../pair100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210. The sets of witnessing quarters are $A=\lbrace0,2,3\rbrace$ and $B=\lbrace0,1,2,3\rbrace$. Write $G$ for the common digit modulo 5 of 70, 100 and 210.

**The digit of 270 differs from all of 10, 30, 60, 150 and $G$. Consequently 150 has digit $G$ and 270 has the unique digit outside those of 10, 30, 60 and $G$.**

Indeed [the exclusion of the digit of 60](../left60W/README.md#conditional-theorem) gives four distinct digits at 10, 30, 60 and $G$, since 10, 30, 60 are distinct by the first grid test in an even quarter. The same test gives 150 outside those three rows. Thus the exclusions suffice for the conclusion.

## Cases and addresses

Use the [earlier placements](../pair100W/README.md) with 250 odd and 270 in $R_0$. Use also [odd 280 and the three locations for 420](../next023W/README.md) and [330 in region 1](../other023W/README.md). Work with $x=2t$, $x\equiv z+3j\pmod{27}$ in region $z$. Normalize 40 to quarter 1 of $t$, 126 to third 0 of region 1 and 270 to ninth 0 of region 0. Put $Y=[z=0][j=0]$.

A tag has eight characters $qujphtde$, with the tag's $j$ describing 378. A 9 means unused or unrestricted by the corresponding split. Use X for absence or location outside region 1 in the splits for 378, 198 and 396, allowing the small parity in case of absence.

* The quarter $q$ of 88 takes values 0, 1, 3 as before. The digit case $u$ is `6` for 270 sharing the digit of 10, 30 or 60, `F` for the digit of 150 and `G` for the common digit. If both F and G apply either proof suffices.
* The 6 cases need no other splits. In F and G first test X for 378, then give 378 ninth $j=0$ or 1 in region 1. Its third is either that of 126 or the first different one.
* When $q=1$ the address of 420 can stay free among the three allowed. Otherwise $ph=00,10,11$ gives its region and half, with 0 for the half of 28 and 1 for the other half.
* For $q=3$ and $ph=00$, or $q=3$ and $ph=10$ in G, test X for 198 and then prescribe its third $t$ in region 1. Only for the latter case with 198 present in region 1, also test X for 396 and then prescribe its half $d$ and third $e$ in that region.

If a different third first appears in the list of thirds of 378, 198 and 396, interchange the two thirds other than 0 as necessary to label it 1. Transport all descendants and adjust the siblings of 378 within its third. This preserves the given positions and the witness sets. Prices retain the regions at 198, 378 and 396, with the half also retained at 396.

## Changes on the ninth of 270

Use the binary and ternary counts of [the preceding comparison](../pair100W/README.md#physical-calculation). Add 8 in both regions for 250 and 200 on $Y$ for 270 to the nominal length at 5 in thousandths. Count 378 as an additional singleton at 7 where prescribed, and 198 and 396 at 11 where prescribed. Mark 330 at 11 throughout region 1 and 420 at 7 only where its half has been specified and is active.

As before, use the local replacement omitting 150 in quarter 1 of region 0, with one exception below. Retain the original low addresses elsewhere. On $Y$ subtract $s$ from the nominal length at 5 as follows.

* In 6 take $s=200$ on even quarters. Here one of the three active rows covers 270.
* In F take $s=40$ outside quarter 1. Here 270 covers 150.
* In G take $s=40$ on quarter 3. Here 270 covers 100.

Use $s=0$ elsewhere. In G on $Y$ in quarter 1, 270 covers 100 too. There use the original positions, omit 100 and assign 150 to the available type 25 slot of 100 on this fibre. This preserves the full width of the slot of 100 and leaves the slot of 150 empty in quarter 1. The digit of 70 there is still $G$. The [local support argument](../liftR1/README.md#two-tests-on-the-same-grid) uses only the low type after conditioning on the binary and ternary coordinates.

Let $a$ be the resulting length at 5 in thousandths. With cap $D/1000$ retain the original nominal inputs in the prefix prices and take the [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30)

```math
\frac{(a+s-D)_+-(a-D)_+}{1000-D}.
```

Omission of a covered length can only decrease the interval widths used for the other terms. At $a>800$ retain the capped width $U=200/(1000-D)$ as an upper bound even for pure coefficients.

## The first interval and the extra marks

In the [shortening of the first interval](../share100T/README.md#shortening-the-first-event) use one forbidden lift on quarter 3 of region 0 and the odd quarters of region 1. Use zero elsewhere, with one override. In case G on all of $Y$, 270 covers the full row of 70 and we may use **four** forbidden lifts. There is no need to have a second source of forbidden lifts on $Y$. Even if 420 uses this same row, its mark keeps the ordinary width.

Write $g=1+z$, $p$ for the indicator of the extra mark of 420 and $b,c$ for the compulsory counts at 7 and 11. Use $B_i=h_7((b+i)/7)$ and $C_i=h_{11}((c+i)/11)$ without truncation. Let $T_1,T_2$ be the first two [ordinary widths](../halves02/README.md#one-pair-and-additional-marks), $v=200/(1000-D)$, and $r=\min(kv/5,T_1-v/5)$ with $k$ the specified number of forbidden lifts. For high and pure bounds set $p'=\min(p,6-b-g)$ and use

```math
J=(T_1-r)(B_g-B_0)+T_2(B_{p'}-B_0),\qquad
K=v(C_z-C_0)
```

in the joint calculation with cross term $J(C_z-C_0)$. For the mixed credit use the full $p$, including in any case with $b+g+p=7$. Before sorting take the saving in addition to the singleton saving above

```math
C_0\left(UB_0+T_1(B_{g+p}-B_p)+T_2(B_p-B_0)\right)
+B_0K+(1-C_0)r(B_{g+p}-B_p).
```

Here $U=1-H_5(a/1000)$. The last term restores the shortened strip, which lies entirely under the second width when the extra mark is used. Neither grouping at 70 and 210 nor the individual treatment of 420 requires independence.

Keep the same prices as in [the shared lift calculation](../pair100W/README.md) except when the prescribed thirds of 198 and 396 differ. In tests entirely within the half of 396 in region 1, use the [union of these two thirds](../union198T/README.md#combining-disjoint-ternary-supports), with one indicator of type 11 in the slot of 198. Here the discount at 5 in region 1 is constant in the ternary direction. Average the prices for 198 at ternary exponents one and two, placing 396 last with zero charge. The remaining tests need no such change.

## Verification

The [verifier](check.py) uses [16 lists](weights.gz) for 80 comparisons and 11,913 regional tests per arithmetic mode. The least margin at `0G000999` is 89227409 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 10,080 nominal placements, 2,517,760 projected residues and 190,836 physical cells with multiplicity. There are 333 uses of the union of two thirds. The [price review](review.txt) uses the occupied strips before rounding. Use the same external files and compiled evaluators as for [the preceding comparison](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
