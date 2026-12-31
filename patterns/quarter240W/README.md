# The quarter of 240 when 70 and 150 share a digit in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose additionally that 70 and 150 agree modulo 5.

**240 has the common digit of 40 and 60, and occupies the quarter of 88 in $R_0$.**

## Positions and digits

By [the common digit of 40 and 60](../avoid270W/README.md#the-common-digit-of-40-and-60) and [the separation of 150 and 270](../lift270W/README.md), the digits at 5 of 10, 30, 40, 150 and 270 exhaust the five possibilities. Write $A,G,J$ for the last three. The [first witness on quarter 1](../allLeft/README.md) puts 100 on $G$ or $J$. In the first case its lift modulo 25 differs from that of 150 by the same witness. The [restriction on 70](../restrict70W/README.md) puts 88 on quarter 3. By [the placement of 240](../finish240W/README.md) and [its private point](../batchDistinctV/README.md), 240 lies in $R_0$ and avoids the digits of 10 and 30.

Use [the normalized positions](../support101W/README.md#the-seven-comparisons) of `L309` with coordinates $x=2t$ and $x\equiv z+3j\bmod27$ on $R_z$. The half $H$ of even $t$ contains 28 and 60, the other half $K$ contains 100, and quarter 1 contains 40. Put 112 on eighth 0, 270 on ninth 0 in $R_0$ and 126 on third 0 in $R_1$. Keep 336 free on $H$ in $R_1$, retain the previous domain for 352 and leave 600 unrestricted.

Each tag starts with `F` if 100 has digit $G$ and `C` if it has digit $J$. The middle symbol is the eighth $h$ of 240. The positions $0,1,2,3,4$ suffice by exchanging sibling eighths $1,5$ or $2,6$ or $3,7$ together with their descendants. These permutations fix the required quarter and eighth of 88 and 112 respectively. The final symbol is the digit of 240, either $G$ or $J$ in the cases to exclude. Restrict its price to $x\equiv0\bmod6$ and $x\equiv2h\bmod16$.

## Deletions on the individual axis

Start from the compulsory length in thousandths at 5 in `L309`. In $R_0$ mark 240 by adding 200 throughout eighth $h$, except on ninth 0 when 240 has digit $G$. On that intersection omit only this physical mark and retain the full nominal price of 240. Denote the resulting length by $a$. Keep all individual prices and delete a length $s$ according to these rules.

* When 240 has digit $G$, it covers the lift at 150 throughout its eighth. On the eight ninths other than 0 in that eighth delete 150 and take $s=40$.
* When 240 has digit $J$, the class at 270 covers it on ninth 0 of its eighth. Delete 240 there and take $s=200$.
* In `C` on $K$ in ninth 0, the class at 270 also covers 100. Delete 100 with $s=40$ except where 240 has already been deleted.

Elsewhere take $s=0$. Each test in $R_0$ has cap $d$ and retained length satisfying $d\le448\le a-s\le888$. The [singleton saving](../avoid270W/README.md#the-ninth-of-270) is $s/(1000-d)$ in each cell before compression. In the high and pure bounds truncate the retained length at 800. For fixed $t$ the eight ordinary ninths agree, and the retained length on ninth 0 is at least their common value. Accordingly two ternary strips suffice after sorting.

## The mixed events

Put $v=200/(1000-d)$. On all of $R_0$, the event of 70 needs at most four lifts at 5, since 150 covers one. This remains true throughout the eighth of 240 when 240 has digit $G$. Where 150 is deleted its lift is covered by the retained class at 240, and on ninth 0 the lift of 150 itself is retained. In `F` on $K$, the distinct lift at 100 rules out one further lift. Thus take $r=2$ in `F` on $K$ and $r=1$ elsewhere. Every test used here on $R_0$ lies within one half. For a test spanning both halves, the uniform choice $r=1$ would suffice.

Use width $(5-r)v/5$ for 70 in the high and pure bounds. In the mixed calculation take [exponents one and two at 5](../n5V/README.md#a-fractional-charge-at-5) with weights $1-r/4,r/4$ in the same order. No credit for the shortening of 70 is taken on the individual axis.

On $R_1$ in `F` on $K$, the lift of 100 lies in the digit of 70. Use [the shortened two-digit union](../lift270W/README.md#one-lift-less-on-the-digit-of-70) with $T=\min(U,9v/5)$ there and the original $T=\min(U,2v)$ elsewhere, where $U$ is the upper mass after individual deletions at 5. The two widths $U-T$ and $T-v$ are sorted separately. Keep the 330 and 462 calculation unchanged.

All twenty margins are positive. Thus 240 uses $A$. Its private point cannot lie in $H$, where 60 has digit $A$, or in quarter 1, where 40 has digit $A$. This leaves quarter 3 as claimed.

## Verification

The [verifier](check.py) uses a single [list](weights.gz) in 20 cases, giving 3,060 regional tests per mode. The minimum floor in units of $10^{-15}$ occurs at `C1J` and is 7424147343 in [fast mode](fast.txt) and 7424147345 in [signed mode](signed.txt). The [audit](audit.py) checks [128 placements, 629,440 projections and 55,800 cells](audit.txt). A [separate integration](review.py) checks [63,074 shortened prices and 25,333 union prices](review.txt).

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed; do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
