# Locating 270 under a small or absent 240

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30 modulo 6 and the class at 210 in the progression $R_1$ of 42. Suppose 240 has even residue or is absent.

**Then 270 occurs in $R_1$ and has a private point.**

## Cases

Use the [four required placements](../small240X/README.md) and [the locations of 240, 396 and 400](../zone240X/README.md). These reductions put 270 in $R_0$ or $R_1$. Suppose it lies in $R_0$. Retain the eight prefixes `qdLi` of the earlier comparison, with $(q,i)=(0,0),(0,2),(1,0),(3,0)$ giving the quarter of 88 and the eighth of 112. The second character $d$ is D or F according as 270 uses a digit of 40 or 60, or the common digit of 100 and 150. It occupies the normalized ninth 0 in $R_0$. The character L records the odd residue at 250.

On $R_1$ write $x=2t$ in transformed coordinates with $x\equiv1+3j\bmod27$. Put 126 on third 0. Append `yueh` to give the third $y$ of 198, the ninth $u$ of 378, and the third $e$ and half $h$ of 396. Exchange thirds 1 and 2, transporting the ninth of 378 and all finer classes, to reduce $(y,e)$ to $00,10,01,11,12$. Inside the third of 378 permute sibling ninths to take $u=0,1,2$. These permutations have no effect on the ninth of 270 in $R_0$.

Use the final letter R except in `3DL01011` and `3FL01011`. For these two prefixes use the two alternatives below.

* In N the class at 352 is absent or outside transformed quarter 3. Restrict its price maximum to addresses different from 6 modulo 8, including absence by nonnegativity.
* In S the class at 352 is present in that quarter. Its binary modulus is 32. Exchange sibling eighths and then sibling sixteenths within quarter 3 to give this class $t\equiv3\bmod16$. Transport all descendants together. This keeps 88 in quarter 3 and fixes quarter 1 of 40, eighth 0 of 112 and the small parity. No other prescribed address distinguishes these descendants. In particular 400 has only a parity restriction. Require transformed residue 6 modulo 16 in the projected prices at 352.

This gives $8\cdot5\cdot3\cdot2+2=242$ comparisons.

## Physical counts and prices

Retain the [second stage with 330 and 462](../small240X/README.md#two-stages). Restrict 240 to transformed region 5, 400 to even transformed parity, 336 to 4 modulo 12 and 396 to $4+6h$ modulo 12. Keep 198 and 378 unrestricted within $R_1$ for price maxima. The class at 336 is unmarked.

In $R_0$ keep the same counts, singleton credits and [clipped prices in quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0). In S add one individual condition at 11 in the prescribed sixteenth of 352.

In $R_1$ the compulsory individual length at 5 in thousandths is

```math
a=208+40[t\equiv1\bmod2]+200[t\equiv1\bmod4].
```

Use the following individual counts, including the contribution of 352 in S.

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3]
+[j\equiv e\bmod3][t\equiv h\bmod2]
+[\mathrm S][t\equiv3\bmod16].
\end{aligned}
```

Here $b\le5$ and $c\le6$. Keep the [rectangle at 462](../markRightFV/README.md#the-rectangle-of-462) and the [five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). Only in the high and pure bounds restrict the grouped multiplicity at 7 to $\min(2,6-b)$. Keep multiplicity two and the full mixed intersection saving for 70, 210 and 330 in the mixed comparison.

Apply [the simultaneous unions](../doubleX/README.md#simultaneous-compression) in $R_1$. If $y\ne e$ and the whole test is in half $h$, merge 396 into 198. If $u\ne0$, merge 378 into 126. The two discount bands at 5 are equal because $a$ is independent of $j$. Thus the [two-union evaluator](../end0BCDV/README.md#where-the-excess-discount-goes) uses constant discounts over the last six ninths. The physical counts are unchanged.

## Six additional deductions

Use [the nested increments](../gain112DV/README.md#increments-for-arbitrary-powers) on the original physical cells of $R_1$. In that formula the length at 5 is $a/1000$. Write $\Delta_r B(x)=B(x+r)-B(x)$ and similarly for $C$. Define

```math
\begin{aligned}
p&=C(0)\left(W\Delta_{1/7}B(2)+(v-W)\Delta_{1/7}B(0)\right),\\[2pt]
s&=B(0)v\Delta_1 C(1),\\[2pt]
r&=C(0)(v/5)\Delta_1 B(2).
\end{aligned}
```

Use the following deductions per active label. None is of the suppressed low type $5\cdot7$, so the available initial intervals have lengths $v$ and $v/5$ for exponents one and two at 5.

| Label | Low part | Support inside $R_1$ if compatible | Deduction |
|---|---|---|---|
| 490 | $5\cdot7^2$ | Whole | $p$ |
| 660 | $5\cdot11$ | One half | $s$ |
| 990 | $5\cdot11$ | One third | $s$ |
| 1050 | $5^2\cdot7$ | Whole | $r$ |
| 1470 | $5\cdot7^2$ | Whole | $p$ |
| 4950 | $5^2\cdot11$ | One third | $s/5$ |

Each deduction is additional to the original mixed saving and the six deductions add by convexity. Use the [address correction](../extraDKX/README.md#correcting-each-price-at-its-actual-address) with physical cell mass $1/864$. For 660 retain its half at every address. For 990 and 4950 one may take the minimum over the three thirds after accumulating the contributions across all tests. Include zero for absence in the adjusted maximum. These six labels are separate from the four labels of the unions.

All margins are positive, excluding $R_0$. A redundant 270 could be removed while preserving the original hypotheses, contradicting the required placement.

## Verification

The [verifier](check.py) uses [ten lists](weights.gz) indexed by $(q,i,h,\text{final letter})$, recomputing the physical coefficients and prices for 37,010 regional tests with multiplicity per mode. Normalize the base, credit and six price gains separately by the total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor occurs at `0DL21011R` and is 2905384081 in [fast mode](fast.txt) and 2905384082 in [signed mode](signed.txt).

The [audit](audit.py) checks [the reductions, projected addresses, physical coefficients and six deductions](audit.txt) including a direct integration over all 64 subsets for each cell type. The [price review](review.py) checks [264,704 union prices and 26,367 clipped prices](review.txt) by direct integration. The rounded results exceed the direct ceiling by at most one unit of $10^{-16}$.

Reproduce [the preceding placements](../zone240X/README.md#verification) first. Use [the external inputs and evaluators](../even420V/README.md#verification) in this directory with assertions enabled.

```sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
```
