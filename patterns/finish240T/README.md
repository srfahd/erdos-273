# Excluding quarter 3 of 240 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the simultaneous thirds comparison](../thirds023/README.md#scope). In particular we are in word `0100100`, geometry `555T`, orientation `111` with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**The class at 270 lies in $R_0$.**

## Proof

Suppose 270 lies in $R_1$. By [the location of 180](../even180T/README.md), that class lies in $R_0$ on the half $H_0$ of 28. The [private point](../spot240/README.md) and [parity](../moreRightT/README.md) of 240 put it in one of the two regions. The [exclusion in the second region](../right240T/README.md) and [the restrictions in the first](../omit240T/README.md) leave only quarter 3 of $R_0$ for 240. Thus 180, 240 and 40 agree modulo 5, and 150 agrees with 100 at 5. We will need only their positions and the [agreement of 60 and 70 modulo 5](../other100T/README.md#consequence-for-the-common-digit).

### Removing the trace in quarter 3

Throughout quarter 3 of region 0 the row at 60 covers the trace of 70. Remove 70 there, including on the eighth of 240. Retain the original 150 there. Throughout quarter 1 of region 0 use the [failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150, **keeping 70 available for reassignment**. These changes are disjoint. No change is made in region 1.

Use [the mixed support calculation](../omit240T/README.md#binary-support-of-70) with 70 now retained throughout $H_0$. Every test used in region 0 is contained in a single half. In the test on the opposite half $H_1$, the retained traces of 70 and 150 each have width one quarter of the region. Use binary depth three for each. The two supports can occupy different quarters before compression. In tests on one quarter or one eighth each of 70 and 150 is simply present throughout or absent. Move the absent labels to the end of the price order with zero charge. In all tests the projected address of each original label remains fixed.

### Simultaneous positions

Normalize 180 to third zero of region 0. Put 240 on eighth 3 there, exchanging the children of quarter 3 if necessary. Thus their transformed residues are zero modulo 12 and 6 modulo 48, respectively. All binary exchanges below transport the finer addresses at the same time and preserve both witness sets.

In region 1 put [126 and 378](../union126T/README.md) in third zero. Let $h$ be the half of 396 and $d$ the [common third of 198 and 396](../union198T/README.md). If this third is nonzero, interchange the two other thirds to make $d=1$. At 396 prescribe transformed address $2h$ modulo 4 in region 1.

Write $r$ for the quarter of 88. Interchanging quarters 0 and 2 gives $r=0,1,3$. Prescribe transformed residue $2r$ modulo 8 at 88. If $r=0$, prescribe only [the half of 28 at 280](../half280T/README.md), writing $s=9$ and using no physical mark for 280. If $r=1,3$, we can still exchange quarters 0 and 2. Thus put 280 on quarter $s=0$, prescribing transformed residue zero modulo 8.

The first four digits of each tag are $hdrs$. Prescribe only [the half of 28 at 112](../right112T/README.md) and region 1 at 336 unless the tag starts with `1130`. In this last case [336 also lies on the half of 28](../half336T/README.md). Append the eighths $u,v$ of 112 and 336, respectively. By exchanging children within the even quarters, take

```math
u\in\{0,2\},\qquad v\in\{0,2,u+4\}.
```

Indeed when 336 shares the quarter of 112 the two eighths can coincide or differ. Otherwise the children of the quarter of 336 may be exchanged independently. Prescribe transformed residues $2u$ and $2v$ modulo 16, retaining the region of 336.

Keep [the other mixed placements](../low240T/README.md#proof). In particular prescribe only parity at 250 and 420 and region 1 at 126, 198, 270, 330, 378 and 462. The common thirds above are used for the physical bounds. No further restriction on the ternary addresses within region 1 is used for the mixed prices.

### Physical bounds

Write $i,p$ for the ninths of 270 and 378 in region 1. Thus $3\mid p$. With region $z$, binary eighth $q$ and ternary ninth $j$, let $U=[q=u]$ and $V=[q=v]$ on the six extended tags and put $U=V=0$ otherwise. Before marking count

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]\\[1pt]
&\quad+200[z=0]([q\text{ even}][3\mid j]+[q=3])+200z[j=i],\\[1pt]
7b&=\min\big(4,[q\text{ even}]+U+z(1+[3\mid j]+[j=p]+V)\big),\\[1pt]
11c&=1+z+[q\bmod4=r]+z[j\equiv d\pmod3](1+[q\equiv h\pmod2]).
\end{aligned}
```

These count 10, 250, 30, 100, 40, 60, 150, 180, 240 and 270 at 5, then 28, 112, 42, 126, 378 and 336 at 7 and 22, 66, 88, 198 and 396 at 11. The upper cut on the compulsory count at 7 leaves room for the grouped pair. Retain all the mixed prices even where the cut lowers the count.

Mark 70 at 7 where retained, then 210 in region 1, then 280 where $q\bmod4=s$. Stop after $6-7b$ marks. Mark 330 at 11 in region 1. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 there when $2\gamma_7/7\le1$.

Two kinds of fibre have $1000a>800$. Both are in region 0 and have no compulsory column at 7. Quarter 1 has $1000a=848$ and one mark at 7. Eighth 3 has $1000a=888$ and no mark at 7. On these fibres use [the selected mass bound](../omit240T/README.md#physical-bounds) for the pure coefficient, multiplying the earlier pure coefficient by $152/200$ and $112/200$, respectively. There is no change in the high or mixed bounds. Keep all four binary discount bands.

If $d=0$ use the representatives $(i,p)=(0,0),(0,3),(1,0)$. For $d=1$ include $(2,0)$ as well. Within third zero the two ninths can coincide or differ. Outside it the two possible thirds of 270 are interchangeable only when $d=0$. Each permutation transports all positions in region 1 together. The discount bands at 5 are independent of this choice. Take separate maxima of the high and pure bounds and a minimum of the mixed credit in each test. The 17 positive margins exclude quarter 3, completing the contradiction. The [two possible regions of 270](../joint023/README.md#theorem-for-the-specified-witness-sets) now leave only $R_0$.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,055 regional tests including 401 grouped tests. The smallest final margin in units of $10^{-15}$ occurs in `0109` and is 3249708295 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 13,824 placements before normalization, checks 535,024 projected residues and compares the physical profiles and sorted ranks with all 27 admissible positions of the two ninths per tag. It checks 109 tests missing 70 and 32 where its support is halved, together with the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
