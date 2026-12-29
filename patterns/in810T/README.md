# Excluding 540 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6. Then **540 cannot lie in region 0**.

Suppose it does. By [the digit calculation at 280](../child280T/README.md), 280 uses the common digit $G$ of 70 and 210. By [the location of 540](../g540T/README.md), 540 also uses $G$ and lies at odd $q$ in $x=2q$ with 28 at even $q$. Its ninth $W$ misses both the third $T$ of 180 and the ninth $Y$ of 270. By [the exclusion outside this region](../away810T/README.md), 810 lies in region 0. The comparison below contradicts this last possibility.

## Twenty-seven bands

Use [the comparison at 540](../g540T/README.md#physical-positions), with octant 3 at 240 and octant 0 at 112. Retain the same summed charges, including residue 6 modulo 12 at 540. For $810=2\cdot81\cdot5$ take residue zero modulo $\gcd(810,24)=6$. This label occupies one twenty-seventh $D$ in region 0, throughout the binary factor. Where indicated, mark one of the [eight possible large octants](../last240T/README.md#conditional-theorem) $s$ of 400, adding 40 in that octant in both regions and charging $2s\bmod8$. Elsewhere omit that mark and allow the full charge at 400.

Index twenty-sevenths by $j=0,\ldots,26$. We can use $Y$ at $j=0\bmod9$, $T$ at $j=1\bmod3$ and $W$ at $j=2\bmod9$. The positions of $D$ in $Y,T,W$ or outside all three have representatives $0,1,2,3$ respectively. Indeed, each band of a given type has identical compulsory marks until 810 is added. Every choice of $W$ disjoint from $T\cup Y$ gives exactly three bands of type $W$ and twelve outside all three sets. Taking the multiset of rows therefore removes the dependence on either choice within its type.

The nominal sum at 5 in thousandths in region 0 is

```math
 A=456+40[q\text{ odd}]+200[q\ne7]
     +200[j\in Y\text{ or }(q\text{ odd and }j\in T\cup W)]
     +200[j\in D]+40[q=s],
```

where $q$ is an octant. The last term vanishes when 400 is unmarked. Use the [27-band sorting rule](../bands810T/README.md#twenty-seven-bands-in-region-1) on these sums. For mixed discounts at cap $i/1000$ use $(\min(A,800)-i)_+/(1000-i)$ and average the 18 largest sorted row coefficients for the outer bound. For high and pure terms use the physical lengths

```math
 \frac{A}{1000},\qquad \frac{[q\text{ even}]+[q=0]}{7},\qquad \frac1{11}.
```

Use 10, 30 and, where active, 40 or 60 for the count of whole digits outside $G$ excluded at 5. Take the 18 smallest row coefficients for the outer high bound and all 27 for the averaged pure bound. In region 1 use [the usual marked or unmarked widths](../locate420T/README.md#locations-and-lengths), maximizing over the four even octants at 336 after sorting.

## Joint omission and credits

Omit 70 and 280 together over $Y$. In tests confined to odd $q$ also omit them over $T\cup W$, since the whole digit $G$ is occupied there by 180 or 540. Such tests have no compatible charge at 280. When 810 uses $G$, also omit over $D$, counting each band only once. The omitted sets have $3d$ rows among 81 with $d$ as in the table. The first value refers to whole-region and even-half or even-quarter tests, the second to odd-half or odd-quarter tests.

| Case | Location of $D$ | Digit at 810 | $d$ | 400 |
|---|---|---|---|---|
| Y | $Y$ | any | 3, 15 | unrestricted |
| I | $T$ or $W$ | $G$ | 4, 15 | unrestricted |
| J | $T$ or $W$ | different from $G$ | 3, 15 | unrestricted |
| F | outside $Y\cup T\cup W$ | different from $G$ | 3, 15 | unrestricted |
| G | outside $Y\cup T\cup W$ | $G$ | 4, 16 | marked |

Use [joint ternary compression](../child280T/README.md#verification) of both labels. At least $81-48=33$ rows remain, enough for the inner 27 rows of the binary intervals of both labels. In the outer 54 rows the other indicators are constant at each binary position after compression. Thus average the ordinary kernel and the kernel with both labels given ternary depth two with weights $1-d/18$ and $d/18$ respectively. Round each kernel and the weighted mean upwards. Neither label enters the rank-zero correction.

Always use the ordinary excess $(A-1000)_+$. In Y this gives 56 on even octants and 96 on octants 1, 3 and 5 of $D$. In I and J only those three odd octants have the excess of 96. In J and F take an additional 56 on even octants of $D$, and in F only take 96 on octants 1, 3 and 5 of $D$. These credits follow from [the two children and two leaves](../p240T/README.md) exactly as in [EF and OF](../g540T/README.md#comparisons), since the extra digit is different from $G$ and the nominal sums are 856 or 896 respectively. No cell receives both credits. Sum over the 27 bands and the test octants $B$ and divide by $27\lvert B\rvert(1000-i)$ to obtain the extra demand per unit area.

## Verification

The [verifier](verify.py) uses 36 vectors for [56 positive comparisons](replay.txt), with 4,822 tests and 1,820 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **5,290,663,629**. Each line gives the case, octant at 400 ($-1$ when unrestricted), parity string at 112, 352 and 448, test count, double-event count and margins. Paired margins refer to $D$ inside $T$ and $W$ respectively. The vectors of I also serve for J and those of octants 1 and 2 at 400 serve for 5 and 6, recomputing each physical comparison.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` together with those flags for the direct Python comparison on virtual prices.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

## Independent digit audit

The [audit](audit810.py) represents each digit by a bit mask on the 125 residues modulo 125. It checks every one of the five choices of $W$, all 27 positions of $D$, all five digits for 810 and the two possibilities for whether 250 and 750 share a child at 25. In each case it compares the eight-column row multisets with the representative, checks the overlap and excess credits cell by cell and counts the rows available for omission in all seven tests. These [1,350 assignments](audit810.txt) omit the optional mark of 400, which can only increase the available truncated overlap. Adding 400 in the same column of every row preserves the equivalence of the row multisets for the nominal sums, and only the ordinary excess is used when 400 is marked. Run `python3 -B audit810.py` from this directory.
