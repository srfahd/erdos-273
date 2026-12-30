# The digit of 100 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to test 40](../spot40/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, and 150 and 210 lie in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6 respectively. Take orientation `111`.

**The digit of 100 modulo 5 is the fifth digit, distinct from those of 10, 30, 40 and 60.**

## Proof

Suppose 100 and 40 agree modulo 5. As in [the proof with 270 in the progression of 30](../cross100T/README.md#reduction-to-two-digits), on quarter 1 of both large regions the entire trace of 100 lies in the class of 40. By [the first grid test](../liftR1/README.md#private-columns-in-the-progression-of-30) that quarter cannot be a first witness. Thus [the three-quarter theorem](../closeCross/README.md) forces the two witness sets to be `023` and `0123`.

Now [270 lies in one of the two regions](../even270T/README.md). Its placement in region 0 is [already excluded under the supposed agreement](../cross100T/README.md#conditional-theorem). Take 270 in region 1.

Use [126 with 42](../force126T/README.md), [odd 420](../try023/README.md), [odd 280](../even280T/README.md), [the three placements forced by 270](../right270T/README.md), [four further placements](../moreRightT/README.md) and [the common digit of 70 and 210](../allLeft/README.md). In the mixed prices use only parity for 112, 240, 250, 280 and 420 and region 1 for 126, 198, 270, 330, 378 and 396.

Keep the original digits and remove 100 on quarter 1 of both regions. Keep 150 throughout region 0 and 210 throughout region 1. In the [mixed support comparison](../cross100T/README.md#mixed-supports) use binary depth three for 100 in each large region. Its entire remaining support there is quarter 3. Move it to the end and set its charge to zero for a test missing that quarter. The verifier uses the mixed prices of mode `L` of that comparison. Here the physical bounds use the ordinary event of 70 in each region.

Write $r$ for the quarter of 88. Interchanging quarters 0 and 2 preserves the hypotheses, so use $r=0,1,3$. For region $z$, binary eighth $q$ and ternary ninth $j$, normalize 126 to third zero and write $i,p$ for the ninths of 270 and 378 respectively. Before marking take

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\bmod4=3]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\\[1pt]
11c&=1+z+[q\bmod4=r].
\end{aligned}
```

Mark 70 at 7 and in region 1 also 210 at 7 and 330 at 11. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping the pair in region 1 when $2\gamma_7/7\le1$. Here $7b+1+z\le6$. Take [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the two ninths before sorting. The bands at 5 are independent of the representative. For each test take maximum high and pure coefficients and minimum mixed credit separately.

The three base floors are positive, a contradiction. Thus 100 differs from 40 modulo 5. The [witness on the half of 100](../close111/README.md) distinguishes 10, 30 and 60 and shows that 100 avoids their three digits. The [private point of 40 in region 0](../spot40/README.md) also distinguishes 40 from all three. This proves the theorem.

## Consequence for the common digit

Assume in addition that the witness sets are `023` and `0123` and 270 lies in region 1. **The classes at 60, 70 and 210 agree modulo 5.**

Indeed the common digit of 70 and 210 avoids 10 and 30 by [privacy at 70](../both70/README.md), and avoids 40 by the [second witness in quarter 1](../liftR1/README.md#private-lifts-in-the-progression-of-42). It avoids the fifth digit by [the comparison at 100](../digit100T/README.md). Only the digit of 60 remains. In particular 60 covers the trace of 70 on its half of region 0, and [420 has a private point](../both70/README.md#consequence-at-420).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 346 regional tests including 73 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `3` and is 82795574734 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and 64 grouped price requests.

Use the [same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
