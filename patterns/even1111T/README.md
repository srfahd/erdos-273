# Excluding five T tuples at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. If the original residues at 40, 60 and 100 differ from that of 28 modulo 4 and 270 lies in the progression of 42 modulo 6, **none of `330T`, `331T`, `335T`, `551T` or `553T` is possible**.

## The remaining position of 180

Use [the location result for these five tuples](../odd1111T/README.md#conditional-theorem). In transformed coordinates on the large parity $x=2q$ the position is `000`. Thus 180 lies in region 0, the progression of 30, on even $q$. Let $T$ denote its ternary third. Keep [the same domains and address restrictions](../odd1111T/README.md#hypotheses-and-positions), with 112 at octant zero and 198, 330, 378 and 396 in region 1. Neither 240 nor 420 is restricted.

In region 0 the singleton sum at 5 in thousandths is
```math
448+240[q\text{ odd}]+200[q\equiv1\bmod4]
+200[q\text{ even},\,y\equiv T\bmod3]
```
on ninth $y$. Its histograms are independent of $T$, so take $T=0$. Use the [physical mixed discounts](../double1111/README.md#widths-for-the-two-ternary-marks). In region 1 retain [all placements of 198, 270 and 378](../odd1111T/README.md#further-physical-lengths-in-region-1) for the high and pure bounds. Drop the term for 180 there. Use [the same comparison](../allT/README.md#reduction-and-comparisons) with the double event in region 1 and the [support bound](../tail355/README.md). A cover would give a nonpositive normalized margin.

## The four digit cases

The ordinary comparison, denoted B, suffices on `330T` and on `551T` and `553T` except in ESL. In B retain the entire price of 70 in region 0. For the other comparisons region 0 always has 81 rows. Let $G$ be the common digit modulo 5 of 70 and 210. Apply the [quarter argument](../g333/README.md#three-alternatives) as follows.

* **H.** On $q\equiv1\bmod4$ in region 0 the four whole digits of 10, 30, 40 and 60, and the two children modulo 25 at 100 and 150, have an overlap. The loss is at least $1/25$. Including 250 the nominal sum is $888/1000$ in this quarter on every row. The [truncated saving](../t355/joint.md#recovering-the-overlap-at-5) therefore adds $40/(2^{3-l}(1000-i))$ to the relative demand of any containing test of binary depth $l$ and cap $i/1000$ at 5.
* Otherwise the four digits are distinct and the two children are distinct lifts of the remaining digit. By [the exclusions at 10, 30 and 40](../full331/README.md#an-additional-discount-off-the-common-digit), $G$ is either this remaining digit or the digit of 60.
* **J.** If the children lie on $G$, apply [the endpoint bound](../fine70/README.md#when-100-and-150-have-digit-g) in region 0 at caps $i\le448$. The nominal sum is at least $448/1000$ everywhere. The kernel with 70 at depth two of 5 has weight $1/2$ on tests entirely in the odd half and $1/4$ on other tests. Use ordinary prices for the remaining weight.
* **S.** If 60 and 180 both use $G$, omit 70 on the odd half and on the third $T$ in the even half. This is [the two-set omission](../g333/README.md#the-digit-of-180-in-000). Its remaining binary support is the even half, with 54 ternary rows. After compression 27 of these are inner rows, leaving 27 of the 54 outer rows. The outer indicators for other labels are constant there at each binary position, and the mixed discount omits 70. This gives equal weights to the two kernels of ternary depths zero and two, using the shortened binary support of 70.
* **F.** If 60 uses $G$ but 180 does not, omit 70 only on the odd half of region 0. Use binary depth two at 70 in a whole test. The [private point of 180](../private60/more/README.md) rules out the digits of 10 and 30 by containment. Thus 180 has the digit of 40 or the common digit of 100 and 150. Use the [count of forbidden children](../case000/README.md#a-sharper-upper-bound-off-the-common-digit) for the high and pure bounds. In region $z$ count
```math
5(2-z+[q\equiv1\bmod4])+[q\text{ odd}]+[z=0]
```
children modulo 25 outside $G$, except on the support of 180 where 10, 30 and 180 give 15. In the latter count ignore 150. Apply the off-digit bound before sorting and separately in each physical cell.

## Addresses

Use the parity strings at 112, 352 and 448, allowing both parities for each omitted suffix letter. For F the following table specifies the comparisons using [the split at 336](../odd1111T/README.md#the-split-at-336). All other comparisons leave 336 free.

| Tuple | Strings requiring a split |
|---|---|
| `331T` | ESL, ESS |
| `335T`, `551T`, `553T` | ESL |

The five addresses are outside the even half of region 1 (including absence), or one of its four even octants. For the four even octants add the individual length of 336 at 7 on the indicated octant of region 1. Keep one compatible address in the charge across all tests.

In `331T` ESL with 336 in one of these four octants also distinguish 750 outside region 0 from 750 inside it. In the first case include absence and leave 400 free. In the second case distinguish a small or absent 400 from each of its eight large octants. Add to the nominal sum at 5 in thousandths
```math
8[z=0,\ 750\text{ in region 0}]+40[q\equiv j\bmod8,\ 400\text{ marked at }j].
```
Indeed $750=6\cdot125$ and $400=16\cdot25$. Use both additions in the mixed discounts and the high and pure bounds, with the column at 400 shared across both large regions. This is [the column calculation](../common180T/README.md#choosing-the-additional-addresses) with the physical lengths above. The F argument remains valid since the count of forbidden children ignores these two labels. The sum is at most $936/1000$ in region 0. For the charge at 750 maximize over transformed residues $3,4,5\bmod6$ in the outside case and take zero modulo 6 in the inside case. At a marked 400 use $2j\bmod8$, and for a small or absent 400 maximize over odd residues modulo 8.

## Exact checks

The [main verifier](verify.py) checks that the parity strings, digit cases and addresses at 336 cover 396 of their 400 combinations exactly once. The remaining four combinations are the even octants in `331T` ESL F. The [second verifier](extra.py) checks all ten refinements of each of those four. Each reused vector has its charges and coefficients recomputed at the stated address. All margins are positive, proving the exclusion.

| Transcript | Files | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [Main](replay.txt) | 30 | 46 | 5,045 | 1,697 | 16,731,205 |
| [Additional](extra.txt) | 21 | 40 | 4,292 | 1,126 | 8,713,171,936 |

The output rows give the tuple, parity string, method, address at 336 (`all` for free, $-2$ for outside), tests, double events and normalized margin times $10^{15}$ rounded down. The extra rows start with the column of 400, using `None` when 750 is outside region 0 and $-1$ when 750 is inside and 400 is small or absent.

Run here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators. Add `--cross` to those flags for Python checks of altered mixed prices.

```sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -Bu extra.py "$NOTE25" "$UPDATE"
```

The [independent audit](audit.py) samples the first regional test of each large region in each additional comparison. It expands all 243 triples of ninths at 270 and 378 and thirds at 198 in region 1. It checks the resulting high and pure widths using integer survival numerators, and also checks the mixed bands. Its [transcript](audit.txt) covers 80 regional tests. Run here without external inputs.

```sh
python3 -Bu audit.py
```
