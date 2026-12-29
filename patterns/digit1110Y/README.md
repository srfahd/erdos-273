# Five distinct residues and two determined classes in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Write $a_m$ for the residue at $m$ and $G$ for the [common digit](../more210/README.md) at 70 and 210 modulo 5. Then

* **10, 30, 40, 70 and 100 have pairwise distinct residues modulo 5.**
* **60 has digit $G$. The classes of 100 and 150 have the same digit modulo 5 and distinct residues modulo 25.**

Consequently the six residues at 10, 28, 40, 42, 70 and 100 determine the entire classes at 30 and 60.

## Positions

By [the orientation theorem](../loc1110Y/README.md) the only possible key here is `1110Y`. Use the same domains and address restrictions, including 330, 378 and 396 in region 1. Use [the physical calculation for region 1](../why336Y/README.md#physical-lengths) with the 27 placements of the third of 198 and the ninth of 378 relative to 126. Use no physical mark for 396 or 336. Leave 180, 240, 336 and 420 unrestricted. Distinguish ELL, ELS, ESL and ESS at 112, 352 and 448, permitting nominal choices at absent labels.

On the transformed large parity $x=2q$ the quarter of 40 is $q\equiv1\bmod4$. In this quarter in region 0, the progression of 30, the compulsory lengths at 5 in thousandths are

$$
4\cdot200+2\cdot40+8+200[y=Y]=888+200[y=Y].
$$

Here $Y$ is the ninth of 270. The four whole digits come from 10, 30, 40 and 60, the two children modulo 25 from 100 and 150, and the length 8 from 250. Region 0 retains $n=81$ rows except in `330T`, where $n=80$. The ninth $Y$ retains between $n-72$ and 9 rows.

## The three alternatives

Normalize the [distinct digits](../more40/README.md) of 10, 30 and 70 to 0, 1 and 2. The digit of 40 is 3 or 4. Range over all five digits for 60 and all 25 residues each for 100 and 150. The [partition](../g333/README.md#three-alternatives) gives 6,170 assignments in H and 40 each in J and F. The enumeration calls F the case G.

**H.** Some two of the four whole digits and two children overlap. This wastes at least 40 thousandths on every row of the quarter. Take this credit only outside $Y$, on at least $n-9$ rows, leaving at least 848 thousandths of nominal length after subtraction. On $Y$ take only the ordinary excess of 88 thousandths. These savings have disjoint supports. By [the truncated overlap argument](../t355/joint.md#recovering-the-overlap-at-5), for a region 0 test of weight $v$ containing the quarter and cap $i/1000$ at 5 we may add to the ordinary demand

$$
\frac{40v(n-9)}{24\cdot81\cdot(1000-i)}.
$$

The verifier deducts the sum once from the weighted charge. Keep the ordinary mixed prices.

Otherwise the four whole digits are distinct and both children use the remaining digit, with different residues modulo 25. Since $G$ differs from the digits of 10, 30 and 40, either both children use $G$ or 60 does.

**J.** Both children use $G$. For a test with binary support $B$ in a large region $z$ check the sufficient condition

$$
i\le\min_{q\in B}
\big(208+240[z=0]+200[q\equiv1\bmod4]+40[q\text{ odd}]+200[z=0,\ q\text{ odd}]\big).
$$

It omits 270 from the lower bound. If it holds, the full list leaves no spare capacity. As in [the two-endpoint comparison](../twins1111/README.md#quarter-1-of-region-0), put $k=[z=0]+[B\text{ entirely odd}]$. At least $k$ children of $G$ are excluded, bounding its mass by $(5-k)\gamma_5/25$. Use weight $k/4$ on the kernel of depth two at 5 and the rest on the ordinary kernel. Shorten 70 in region 0 and 70 together with 210 in region 1. If the check fails retain the ordinary price.

**F.** The digit of 60 is $G$. Omit 70 on odd $q$ in region 0 since the measure there vanishes on that digit. Compress 70 at binary depth two in whole tests and retain its full price in the even half. Use no further discount from the two children in the high and pure terms.

In J and F with 81 rows use [the stronger overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) in whole and odd-half tests in region 0. Keep only the ordinary excess in the quarter itself or with 80 rows. Wherever the truncated saving is positive, the retained measure is supported outside the compulsory classes and has mass at most $\gamma_5/5$. This preserves the exclusions of children in J and the omission in F.

The [signed comparisons](replay.txt) are positive in H and J on all nine tuples and all four strings. This proves the two digit assertions. The comparisons in F with these same weights are negative. They give no feasibility assertion.

## Determination and exchanges

In original coordinates the progression $R_0$ of 30 is the unique odd progression modulo 6 other than those of 6 and 42. The digit of 30 is the only one missing from 10, 40, 70 and 100. This determines $a_{30}$. The congruences

$$
a_{60}\equiv a_{30}\pmod6,\qquad
a_{60}\equiv a_{28}+2\pmod4,\qquad
a_{60}\equiv G\pmod5
$$

determine $a_{60}$ since the least common multiple is 60.

Take $d=30$ or $60$ and any finite selection of admissible strict multiples $m$ of $d$. Suppose all present members of the selection have a common projection $b$ modulo $d$ different from $a_d$, or all are absent. **One class per selected modulus cannot cover the private points of $d$.** Indeed, if they could, install those classes and move $d$ to $b$, removing $d$ instead if all were absent. This covers the old classes of the selected moduli. Every nonprivate point of the old $d$ remains covered by an unchanged label, since the old selected classes were disjoint from it. All frame and pair labels, the condition on 88 and the six determining residues are preserved. The theorem would require $d$ at its old residue, a contradiction.

For a single absent or disjoint multiple this requires at least two residues among the private points. In an irredundant cover this applies to every admissible strict multiple. In any cover here it applies to 60 with [240](../more40/README.md) or [420](../more70/README.md), since both have private points. Thus private points of 60 occupy at least two digits modulo 7. It also applies to 30 with 60, forcing private points in both halves modulo 4.

Since 270 has a private point in $R_0$, it avoids the digits of 10 and 30. Two further consequences follow.

* If 270 uses $G$, the pair 60 and 270 has a common projection modulo 30 different from $a_{30}$. In **each** half modulo 4 the private points of 30 occupy at least two residues modulo 270. Otherwise cover that half of the private points with one class modulo 270 and the other half with one modulo 60.
* If 270 uses the digit of 150, apply the same argument with 150 and 270. Outside any one class modulo 150 the private points of 30 occupy at least two residues modulo 270, and conversely with the roles interchanged.

## Reproduction

The [verifier](verify.py) uses 36 vectors in 108 comparisons with 10,332 regional tests and 4,023 double events. The minimum positive normalized margin multiplied by $10^{15}$ and rounded down is **15,409,549,824**. The largest of the 36 negative margins on this scale is **−20,928,962,145** in `551T-ELS`.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
