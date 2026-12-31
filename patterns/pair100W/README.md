# A shared digit of 70, 100 and 210 for 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 420](../try023/README.md#conditional-theorem) with orientation `101`. Thus the word is `0100100`, the geometry is `555T`, 150 is in the progression $R_0$ of 30, and 210 in the progression $R_1$ of 42. The first witness set consists of quarters 0, 2 and 3. The second contains every quarter. Suppose 70, 100 and 210 agree modulo 5.

**The class of 250 has odd residue and the class of 270 lies in $R_0$. Both are present.**

## The twelve comparisons

Use the [normalization of the earlier comparisons](../same60W/README.md#proof) with the quarter $q$ of 88 in $0,1,3$, and 126 in third 0 of region 1. Its binary and ternary permutations preserve the two witness sets. In every comparison impose [420 in one of the two regions](../try023/README.md) only in the mixed prices.

* In V take 250 on the small parity and leave 270 free.
* In X take 270 on the small parity. In B and C place it in region 1 on ninth 0 and ninth 1 respectively. B and C distinguish the third of 126 from the other thirds. In these three comparisons leave 250 free.

Absence can use the small parity as a nominal location. A class of 270 inside the progression already covered by 6 may be discarded. The exclusion concerns the original cover. We do not infer privacy by deleting a redundant class, since its deletion could change the witness sets.

## Physical calculation

Use $x=2t$ and $x=z+3j$ modulo 27 in region $z$. On quarter 1 of region 0 use the [local replacement](../liftR1/README.md#two-tests-on-the-same-grid) permitting omission of 150. Keep the actual positions elsewhere. Let $Y$ indicate the ninth occupied by 270 in B or C and the empty set otherwise. Before the marks, the individual lengths at 5, 7 and 11 are $a/1000,b/7,c/11$ with

```math
\begin{aligned}
a&=200+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
 &\qquad+200[z=0][t\text{ even}]+40[z=0][t\bmod4\ne1]+200[Y],\\[2pt]
b&=[t\text{ even}]+z(1+[3\mid j]),\qquad c=1+z+[t\bmod4=q].
\end{aligned}
```

Mark 70 in region 0 and group 70 with 210 throughout region 1. The two columns of the pair are distinct by [agreement and privacy](../agree101W/README.md#proof-by-contradiction). Write $g=1+z$. With caps $d,e,f$ in thousandths put

```math
v=\frac{200}{1000-d},\qquad
T=\frac{200-\min(160,(d-a)_+)}{1000-d},\qquad
k=[t\bmod4=3]+[z=1][t\bmod4=1].
```

Where $k=1$ the original position of 100 covers one lift of the common digit modulo 25. On quarter 1 of region 0 the local choices may change this digit, so we use $k=0$ there. Apply [the shortening of the first event](../share100T/README.md#shortening-the-first-event) with $r=\min(kv/5,T-v/5)$. The event has capacity $T-r$ including the possible suppression of this group. With $U=\min(1,(1000-a)/(1000-d))$, $V=\min(1,1000(7-b)/(7(1000-e)))$, $Y'=\min(V,1000(7-b-g)/(7(1000-e)))$ and $W=\min(1,1000(11-c)/(11(1000-f)))$ the pure coefficient is

```math
\big((U-T+r)V+(T-r)Y'\big)W.
```

Use the ordinary [joint high bound](../six/events.md#high-and-pure-bounds) with the same width $T-r$. Restore $T$ for the mixed comparison. By the cited shortening argument, the saving including the intersection term is

```math
(1-W)\big(U(1-V)+T(V-Y')\big)+Wr(V-Y').
```

Use the [three-quarter support for 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) and the [weighted test in region 3](../fifth180V/weighted3.md). No other mixed supports change. All twelve margins are positive.

## Verification

The [verifier](check.py) uses [nine integer lists](weights.gz) on 1,809 tests in each mode. The least margin at `3C` is 11133433629 units of $10^{-15}$ in [both](fast.txt) [modes](signed.txt). The [audit](audit.txt) checks 132 nominal placements, 377,664 projections and 24,822 physical cells with multiplicity. There are 132 large tests omitting 150, 358 with its full tested width, eight with its support reduced to quarter 3 of the opposite half from 28, and 447 grouped tests in region 1. The [price review](review.txt) integrates the two large regions on the signed scale.

Use the [same external files and compiled evaluators](../same60W/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
