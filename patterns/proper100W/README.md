# Locating 250 and 270 for a proper first witness set and the shared digit of 100

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T` and the orientation is `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. Suppose the classes of 70, 100 and 210 share a digit $G$ modulo 5 and the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class of 250 occurs with odd residue and the class of 270 occurs in $R_0$.**

## Cases

By [the three-quarter theorem](../closeCross/README.md), $A$ omits exactly one quarter and the second witness set $B$ is full. Normalize 40 to quarter 1 of $t$ in [transformed coordinates](../routes389/README.md#proof) with $x=2t$. Then [the exclusion for a missing quarter 1](../end100W/README.md#conditional-theorem) gives $1\in A$. Write $s$ for the omitted quarter and $q$ for the quarter of 88. Interchange quarters 0 and 2, transporting the finer addresses, to give the seven possibilities

* $s=0$ and $q=0,1,2,3$ if an even quarter is missing,
* $s=3$ and $q=0,1,3$ otherwise.

A tag consists of $q$, one of the four cases below and $s$ in that order. As in [the first calculation with 100](../pair100W/README.md#the-twelve-comparisons), use small parity for absent labels, and [126 in third 0 of region 1](../force126T/README.md). Leave the position of 420 free throughout.

* V uses small parity for 250 and leaves 270 unrestricted.
* X uses small parity for 270. B and C place it in region 1 in ninth 0 and 1 respectively, allowing the third of 126 and a different third. Leave 250 free in these three cases.

If 270 is contained in the progression already covered by 6, it can be removed without changing either witness set, so X applies. In each region one may permute the thirds, and the ninths within any third, with all descendants.

## Physical counts and prices

Make [the local replacement](../liftR1/README.md#two-tests-on-the-same-grid) on quarter $s$ of region 0, permitting omission of 150 there. Use [the physical calculation for the shared digit](../pair100W/README.md#physical-calculation) with the following changes. Write $Y$ for the indicated ninth of region 1 in B or C and the empty set otherwise. In region $z$ the nominal sum $a$ at 5 in thousandths and number $k$ of excluded lifts used to shorten the event of 70 are

```math
\begin{aligned}
a&=200+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
 &\qquad+200[z=0][t\text{ even}]+40[z=0][t\bmod4\ne s]+200[Y],\\[2pt]
k&=[t\text{ odd}]\left(1-[z=0][t\bmod4=s]\right).
\end{aligned}
```

Indeed 100 excludes one lift wherever it is active and the original classes are retained. The local replacement may change its position or that of 70, so take $k=0$ on the replaced quarter. There the single mark at 70 is still valid. The simultaneous group of 70 and 210 in region 1 uses the original positions throughout. In particular $a\le680$ and all the width and restoration calculations still apply.

For the [price of 150 on three quarters](../sixQuarters/README.md#three-quarters-in-a-mixed-test), average binary depths one and two on the full region. A test of the half containing $s$ retains one quarter, giving depth three. In a test contained in quarter $s$ put 150 last and charge zero. Elsewhere the full depth-one support may be used. Keep all other price rules unchanged.

## Verification

The [verifier](check.py) uses [14 lists](weights.gz) for 28 cases and 4,214 regional tests per mode. The least margin at 3C0 is 5,482,541,545 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 396 nominal placements, 881,216 projected residues and 58,392 physical cells with multiplicity. The [price review](review.txt) uses the occupied strips before averaging. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
