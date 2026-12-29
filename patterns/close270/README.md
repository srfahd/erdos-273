# Large 250 in orientation 111 for 0100100 and 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Suppose 70 has no private point in the progression of 30 modulo 6. **In orientation `111` the class at 250 cannot have an odd residue.**

## Proof

By [the preceding location result](../demand270/README.md), 270 is present either in the progression of 30 or that of 42. The [common digit theorem](../other0100/README.md) applies. Suppose 250 has an odd residue. Use the same coordinates and compulsory locations as for the preceding comparison, with the binary eighth $q$, ternary ninth $j$ and large region $z$. In particular 28 uses even $q$, 40 uses quarter 1, and 60 and 100 use odd $q$. Unlike the cases in word `0101100`, 60 now lies in region 0.

Normalize 126 to third 0 of region 1. In R put 270 in region 0 on ninth 0. In L put 270 in region 1. Within each third its three ninths are interchangeable and the two thirds other than that of 126 may be exchanged. Thus it suffices to take ninth 0 or 1 for 270 in L. Keep only the corresponding region restriction for its mixed charge.

For each of R, L0 and L1 use the [seven positions of 112 and 88](../finish555D/README.md#the-last-seven-comparisons). Case S permits a small or absent 112. In H1 and H3 it uses eighth 1 or 3 respectively. All three leave 88 on the large parity with unrestricted quarter. In Q0 through Q3, 112 uses eighth 0 and 88 the specified quarter. The same permutations act in both large regions. This partition uses the [odd class at 88](../finish0103/README.md), without any assumption that 112 is present.

Let $D$ indicate the prescribed region and ninth of 270, $I$ the prescribed eighth of 112 and $K$ the prescribed quarter of 88. Use zero for an unspecified position. Before the marked targets take individual lengths bounded below as follows.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
      &\quad +200[z=0][q\text{ odd}]+200D,\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j])+I,\\[1pt]
11c &=1+z+K.
\end{aligned}
```

As in [the proof locating 270](../demand270/README.md#proof), omit 70 from the price in region 0 only, using the sublist bound. In region 1 use the enlarged common digit with the grouped prices when eligible. The maximum $7b$ there is 4, leaving room for the two targets. Use [the depth-four tests](../octQ0/README.md#tests-at-depth-four). In R only, include [the overlap correction](../more198Z/README.md#the-overlap-correction) with $d=88$ in the quarter of 40. On ninth 0 in that quarter in region 0 the five coarse labels are 10, 30, 40, 60 and 270. The finer lengths from 100, 150 and 250 total 88 thousandths. No further mixed intersection credit is taken.

## Verification

The [earlier weights](../try270wide/README.md) gave negative floors in three comparisons. The [new verifier](check.py) uses 14 files for 21 comparisons. Each L file is checked separately in the two relative ninths. The [audit](audit.txt) enumerates 1,152 choices of the two binary addresses, the ninth of 270 and its region. It verifies 660,912 projected residues and 69,840 physical entries. The 2,855 tests include 633 omissions in region 0 and 729 grouped requests in region 1. The smallest normalized floor, at RQ3, is 170160608 in units of $10^{-15}$ in the [fast](fast.txt) and [signed](signed.txt) runs. Every comparison gives a contradiction.

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` for the original grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
