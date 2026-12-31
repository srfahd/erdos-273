# Locating 330 when the common digit is that of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class of 150 lies in the progression $R_0$ of 30 modulo 6 and the class of 210 lies in the progression $R_1$ of 42.

**The class of 330 lies in $R_1$ and has a private point.** This holds without any initial restrictions on 112, 250 or 270.

## Proof

The single-digit theorem forces 70 and 210 to agree with 60 modulo 5. Earlier results give the conclusion if [250 is even or absent](../small250V/README.md#conditional-theorem), if [112 is even](../even112DV/README.md#conditional-theorem), or if [270 is absent, even or covered by 6, 10 and 30](../exterior60V/README.md#conditional-theorem). The [half restriction](../half112DV/README.md#conditional-theorem) requires 112 to occur. In the remaining case 112, 250 and 270 have odd residues, and 112 lies on the half $H$ of 28.

Use [the transformed addresses](../routes389/README.md#proof). By [the parity of 280](../small280V/README.md#conditional-theorem) and [the location of 420](../quarter420DV/README.md#conditional-theorem), impose even transformed parity at 280 and the set of transformed residues $0,4,10$ modulo 12 at 420. These restrictions apply only to the price maxima. Neither label is marked.

Use [the cases and individual counts at 280](../small280V/README.md#cases-and-individual-counts). The second character of the tag is B or C if 270 lies in $R_1$, respectively on the third of 126 or another third. It is D or F if 270 lies in $R_0$, respectively on the digit of 40 or 60, or on the common digit of 100 and 150. The third character L records the odd residue of 250.

The first character $q$ is the quarter of 88 and the fourth character $i$ the eighth of 112. Exchange quarters 0 and 2 as needed, transporting their descendants. If 88 lies on $H$, send it to quarter 0. Otherwise send 112 to quarter 0. Exchange the two eighths in the quarter of 112 if necessary. This leaves $(q,i)=(0,0),(0,2),(1,0),(3,0)$ and imposes transformed residue $2i$ modulo 16 on 112. The count at 7 includes its column in both large regions on this eighth. Use [the same clipped prices](../small280V/README.md#clipping-on-quarter-1-of-region-0) on quarter 1 of $R_0$, where the compulsory length before 270 is 888 thousandths.

If 330 is outside $R_1$, the final character R assigns transformed residue 0 modulo 6 in $R_0$, and S permits all three odd transformed residues in the small regions. Absence is included in S by nonnegativity of the price. A class in transformed residue 2 modulo 6 is covered by 6 and can be removed. There is no physical mark at 330.

Use each B list also for C and each D list also for F, recalculating prices and physical counts in every case. The positive margins exclude both R and S. Removing a redundant class of 330 would preserve the original hypotheses, so it has a private point.

## Verification

The [verifier](check.py) uses [sixteen integer lists](weights.gz) over 3,966 regional tests with multiplicity. Both minimum normalized floors, in units of $10^{-15}$, occur at `0DL0R`. They are 643639675 in [fast mode](fast.txt) and 643639676 in [signed mode](signed.txt). The [audit](audit.py) checks [1,007,104 projections and 71,820 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [100,298 individual prices on 194 clipped tests](review.txt).

With [the external inputs and evaluators](../even420V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
