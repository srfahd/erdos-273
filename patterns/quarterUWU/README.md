# Locating 88 when 70 and 100 use the fifth digit

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the fifth digit theorem](../spare100W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, the class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set $A$ is proper. Let $U$ be the digit modulo 5 outside those of 10, 30, 60 and 150. Suppose that 70, 100 and 210 all use $U$, the [row UWU](../choices101W/README.md#six-surviving-triples).

**The class of 88 lies on the half of 100, in the quarter opposite 40 within that half.** With 40 on quarter 1 this is quarter 3.

## Proof

Write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ in region $R_z$. By [the location of 270](../proper100W/README.md), [the six placements](../more100W/README.md), [the position of 198](../place100W/README.md) and [the fifth digit theorem](../spare100W/README.md), the classes of 198, 330, 336 and 378 lie in region 1, the classes of 250 and 280 are odd, and 240 and 420 lie in the two large regions. The class of 270 lies in region 0 and uses $U$. The digit of 40 is that of 60.

Suppose 88 lies outside quarter 3. As in [the seven quarter pairs](../proper100W/README.md#cases), write $q$ for its quarter of $t$ and $s$ for the quarter omitted by $A$. With the interchange of the two even quarters the five pairs are $(0,0),(1,0),(2,0),(0,3),(1,3)$. Set 126 in third 0 of region 1 and 270 in ninth 0 of region 0. Write $h$ for the ninth of 378 and $y$ for the third of 198. By [the ternary permutations](../place100W/README.md#representatives), $(h,y)$ can be $(0,0),(0,1),(1,0),(1,1),(1,2)$. Give 420 its own region $v$ and half $w=t\bmod2$. In the mixed prices the transformed residue of 420 equals $4v$ modulo 6 and $2w$ modulo 4. We test all four choices, yielding 100 comparisons with tags $qhyvws$.

## Physical counts and prices

Keep [the physical placements at 198](../place100W/README.md#physical-counts) and [the support of 150 on three quarters](../proper100W/README.md#physical-counts-and-prices). In region 0 on quarter $s$ use the local replacement omitting 150, with no deduction from 270 or shortening of the event of 70. This includes $s=3$ where 100 is active but its digit after replacement is unrestricted. In region 1 keep the original positions throughout.

In the retained quarters of region 0 on ninth 0, the row of 270 covers the lift of 100 wherever active. As in [the deletion of a covered lift](../place240V/README.md#overlaps-on-the-ninth-of-270), delete it in the physical counts while keeping all nominal positions on mixed prefixes. Put $D=[z=0][t\bmod4\ne s][j=0]$. Before marking, the lengths at 5, 7 and 11 are $a/1000,b/7,c/11$ with

```math
\begin{aligned}
r&=40D[t\text{ odd}],\\[2pt]
a&=208+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
 &\quad+200[z=0][t\text{ even}]+40[z=0][t\bmod4\ne s]+200[z=0][j=0]-r,\\[2pt]
b&=[t\text{ even}]+z(1+[3\mid j]+[j=h]),\\[2pt]
c&=1+[t\bmod4=q]+z(1+[j\bmod3=y]).
\end{aligned}
```

At cap $d/1000$ take the singleton saving

```math
\frac{(a+r-d)_+-(a-d)_+}{1000-d}.
```

Mark 70 throughout, group it with 210 in region 1 and mark 330 there. The classes at 70 and 210 [differ modulo 7](../agree101W/README.md) as required for the group. On $D=1$ the whole row of 70 is forbidden by 270. Take four excluded lifts in the [shortening of the first event](../share100T/README.md#shortening-the-first-event), leaving one fifth of the usual unsuppressed width. Elsewhere use one excluded lift on odd quarters with the original 100, and zero otherwise.

Mark 420 when $z=v$ and $t\bmod2=w$, using the [extra mark comparison](../cut100W/README.md#the-first-interval-and-the-extra-marks). This uses no agreement or distinction of its digit from any other. In particular it works after the local replacement, where there is only one initial mark at 7 from 70. The counts before marking satisfy $b,c\le4$. When all seven columns are counted at 7, omit the increment of 420 for the high and pure terms and retain it in the mixed credit. All comparisons have strictly positive margins. This excludes every $q$ other than 3.

## Verification

The [verifier](check.py) reuses the lists of [the fifth digit calculation](../spare100W/README.md#verification), indexed by $qh\mathrm{F}ys$, with the physical terms and address maxima recomputed here. There are 13,480 regional tests per arithmetic mode with multiplicity. The least margin at `001003` is 1,786,780,222 units of $10^{-15}$ in [fast](fast.txt) and 1,786,780,223 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 2,916 nominal placements, 3,147,200 projections and 201,960 physical cells with multiplicity. It represents the two lifts with second digit zero since their first digits differ and the counted rows include every second digit. The [price review](review.txt) integrates the strips of 150 before averaging. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed --jobs 2 | diff -u review.txt -
~~~

Omit `--jobs 2` to check the prices in a single process.
