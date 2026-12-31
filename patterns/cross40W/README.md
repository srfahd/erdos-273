# Distinct digits at 40 and 100 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 is in the progression $R_0$ of 30 and that of 210 in the progression $R_1$ of 42 modulo 6.

**The residues of 40 and 100 differ modulo 5.** No restriction on the witness sets is needed.

## Proof

Suppose these residues agree modulo 5. In orientation `101` the two classes already agree modulo 4. On quarter 1 of both large regions every point in the class of 100 then lies in the class of 40. An active lift of 100 on such a fibre cannot have a private point. The [first witness test](../liftR1/README.md#private-columns-in-the-progression-of-30) therefore fails on the entire quarter in $R_0$. By [the three-quarter theorem](../closeCross/README.md), the first set of witnesses is precisely `023` and the second is `0123`.

Thus [250 is odd and 270 is in a large region](../initial023W/README.md), [280 is odd](../next023W/README.md), [420 is in a large region](../try023/README.md), and both [330](../other023W/README.md) and [198](../place198W/README.md) are in $R_1$. These are conclusions about the original cover. The local choices used to establish them do not alter its residues. In the following comparisons retain the original addresses everywhere, in particular 150 throughout $R_0$.

Use [the transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on region $R_z$. The first character of each tag gives the normalized quarter $q$ of 88. Permuting quarters 0 and 2, including their descendants, gives $q=0,1,3$. Use [126 in region 1](../force126T/README.md) on third zero and [the three choices for 270](../initial023W/README.md#proof). Write $Y$ for ninth zero of $R_0$ in L, ninth zero of $R_1$ in B, or ninth one of $R_1$ in C. Only the region of 270 enters its mixed prices.

### A covered lift on the quarter of 40

Before the marks the nominal lengths at 5, 7 and 11 are $a/1000,b/7,c/11$ with

```math
\begin{aligned}
a &=208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
&\qquad+200[z=0][t\text{ even}]+200[Y],\\[2pt]
b &=[t\text{ even}]+z(1+[3\mid j]),\qquad c=1+z+[t\bmod4=q].
\end{aligned}
```

Remove the covered lift of 100 on quarter 1, using $s=40[t\bmod4=1]$ in both regions. For the physical bounds take $a'=a-s$. For the mixed prices keep the full nominal singleton lengths, with the [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30) at cap $d/1000$ given by

```math
\frac{(a-d)_+-(a'-d)_+}{1000-d}.
```

Use this saving only once, before compression. The original classes of 70 and 210 [agree modulo 5 and differ modulo 7](../agree101W/README.md#proof-by-contradiction). Keep 70 on every fibre in region 0 and group the pair in region 1. Use [the physical and mixed group bounds](../grouped40V/README.md#physical-comparison) on full support. No other marks or savings are used. In particular there is no mark for 330 or 198. We use both the ordinary and [weighted tests in region 3](../fifth180V/weighted3.md).

When $a'>800$, which occurs only in region 0, apply the [selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure). Compute the coefficients first at 800 and multiply only the pure coefficient by $(1000-a')/200$. The selected mass is at most $(1000-a')/(1000-d)$ and the [enlarged event of 70](../q0180/enlargement.md) fills that mass in the extremal bound at either length, even when 28 contributes to $b$.

The nine comparisons are positive after separately rounding down the base and the aggregate saving. This is the required contradiction.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) on 1,044 regional tests per mode. It reuses weights in B and C with the appropriate physical counts. The minimum floor in units of $10^{-15}$ occurs at `3L` and is 21403395933 in [fast mode](fast.txt) and 21403395934 in [signed mode](signed.txt). The [audit](audit.py) checks [216 nominal placements, 283,248 projections and 22,824 physical cells](audit.txt) with multiplicity. A [literal integration](review.py) checks the [mixed prices](review.txt) of all 397 large tests. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
