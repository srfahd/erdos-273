# Excluding 331T and 335T and restricting 555T in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Then **`331T` and `335T` are impossible**. In **`555T`** the only remaining possibility in these comparisons is **ESL**, with 180 and 750 in region 0 and the third of 180 missing the ninth of 270.

## Comparisons

Use [the joint comparison at 180 and 750](../next180Y/README.md#reductions), its three codes `000`, `001`, `110` for 180 and all four parity strings at 112, 352 and 448. Split each code by the region $r=0,1$ of 750. The [parity result](../parityY/README.md) and a private point at 750 ensure these regions exhaust the possibilities. Keep the [physical lengths and widths](../next180Y/README.md#physical-calculation) of that calculation, so the charge at 750 is restricted to its address and its $1/125$ length is marked only for $r=0$. Region 0 has 81 rows in all three tuples. Region 1 has 80 in `331T` and 81 otherwise.

When specified below, further split $r=0$ into the four even octants $j$ of [336 in region 1](../why336Y/README.md). Otherwise leave its octant free, retaining its two possible transformed addresses modulo 24. Omit only the `555T` case stated above.

| Tuple | Strings | Codes split by octant when $r=0$ | Total comparisons for tuple |
|---|---|---|---:|
| `331T` | ESL | All three | 33 |
| `335T` | ESL | `000`, `001` | 30 |
| `555T` | All | `000`, `001` where tested | 50 |
| | ELL, ESL | `110` | |

## An additional credit in region 0

In the [notation for the five digits](../next180Y/transfer.md#credit-from-the-physical-union), write $C,D$ for the digits at 40 and 100, $Y$ for the ninth of 270, and $e=[r=0]$. There are $1+e$ leaves, at 250 and, if $e=1$, at 750. For $i=0,1,2,3$ set

$$
b_i=\sum \frac{v}{216(1000-a)}
$$

over tests in region 0 with weight $v$, cap $a/1000$ at 5 and binary support containing the entire quarter $i$. Thus $b_i$ is the coefficient of a thousandth on that quarter and one ninth. Begin with the ordinary excess of $88+8e$ in quarter 1 on $Y$. Replace the additional saving of the earlier joint comparison by

$$
\min\left((112-8e)b_1,\ 80 b_3+8(1+e)\min(7 b_1,b_3)\right).
$$

Indeed, [the digit at 270](../G270Y/README.md) is $C$ or $D$. If it uses $C$, it repeats 40 in quarter 1 on $Y$, giving total credit 200 there. If it uses $D$, it covers the distinct children at 100 and 150 in quarter 3 on $Y$, for a credit of 80. For each leaf use the following additional overlap in this second case.

* A leaf with digit different from $C$ repeats one of 10, 30, 60 and 270 in quarter 3 on $Y$. It adds 8 even if it is in a child already covered by 270, since the overlapping length is counted with multiplicity.
* A leaf with digit $C$ repeats 40 in quarter 1 on each of at least seven ninths outside $Y$ and the ninth, if any, containing the support of 810 in this region. This gives $7\cdot8$ on the scale of $b_1$.

The cells used for the leaves have length sum $888+8e$ before subtraction. In `000` add $40(b_0+b_2)$ as in the [credit on even quarters](../next180Y/transfer.md#credit-from-the-physical-union). On $Y$ in both even quarters, 180 and 270 repeat a digit or one of them covers the child of 150, and the length sum is $848+8e$. Every credited cell retains at least 800 thousandths, as required by [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds).

## Reserving one ninth for 810

Use the [charge at 810](../odd540Y/README.md#using-the-charge-of-810). Let $L_i$ be its accumulated charge at address $i$ modulo 6, $M$ their maximum and $S$ the price scale. Add

$$
\min\left(\frac{M-\max_{i\ne0} L_i}{S},
\frac{M-L_0}{S}+\frac{88+8e}{3}b_1\right).
$$

The first choice permits any address outside region 0. In region 0 the class contributes 200 on one twenty-seventh. In quarter 1 off $Y$ the old length sum was $888+8e$, so ordinary excess gives $88+8e$ on this support. On $Y$ in quarter 1, even after the greatest earlier credit, 200, the remaining length satisfies

$$
1088+8e+200-200-(88+8e)=1000.
$$

Thus this credit can always be added. The factor $1/3$ accounts for the ratio of a twenty-seventh to a ninth. The earlier leaf credits in quarter 1 avoid this entire ninth.

All margins are positive. Each contradicts the required nonpositive margin for a cover in the corresponding case.

## Verification

The [verifier](verify.py) uses 48 vectors for 113 comparisons. For a fixed tuple, parity string and region of 750, it reuses one vector for the two codes beginning with zero. The [transcript](replay.txt) gives the tuple, string, code, region of 750, octant of 336 ($-1$ if left free), regional test count, grouped event count and normalized lower bound rounded down at scale $10^{15}$. The 12,157 regional tests include 4,134 grouped events. The minimum margin is **930,229,820**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with them to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
