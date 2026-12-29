# Three equal digits and an octant of 240

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` or `555T-1010Y` suppose 180 lies in the progression of 30 modulo 6, called region 0. Then

* **400 has odd original residue and a private point.**
* **240 lies in region 0, on the half opposite 28 and in the quarter opposite 40 within that half.**
* **40, 60 and 240 agree modulo 5.**

Use the transformed coordinate $x=2q$ on the large parity. Fix 28 at even $q$, 112 at $q=0\bmod8$ and 40 at $q=1\bmod4$. Thus the conclusion for 240 reads $q=3\bmod4$, or octant 3 or 7. Equivalently, 240 and 40 agree modulo 4 and differ modulo 8, also in original coordinates.

## Reduction and comparisons

By [separation of the thirds](../inside180T/README.md) and [the digit calculation](../outside180T/README.md), we are in `011-G`. The third $T$ of 180 misses the ninth $Y$ of 270. Write $A,B,H,G$ for the four distinct digits of 10, 30, 40 and 70 modulo 5. Both 180 and 270 use $G$. In the fifth digit $F$, 100 and 150 use distinct children modulo 25. Also [750 is in region 0](../force750T/README.md).

Use the [common-digit comparison](../common180T/README.md#domains-and-the-price-of-70) with 81 rows in each large region. Retain the same shortened charges for 70, with mixture weights $1/6$ and $4/6$, and the four possible even octants at 336. For 750 in region 0 add 8 to the nominal sum of singleton lengths at 5 there, using units of $1/1000$. Drop that mark and allow the full charge at 750 in `small`, `A`, `B`, `C` and `one` below.

The [octant rule](../oct240/README.md#changes-to-the-comparison) for $240=16\cdot3\cdot5$ adds 200 at its chosen octant in its chosen large region. The same choice fixes the total low charge through $x\bmod24$. In region 1 include the extra length before sorting the physical coefficients, with the ninth of 378 either inside the third of 126 or outside. These two choices suffice since the added length is constant across the rows.

## Overlap savings in region 0

Each amount below replaces the ordinary excess and includes it. At a physical point with nominal sum $a$ and loss to overlap $o$ one may take up to $\min(o,(a-800)_+)$ by the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5). For a test with octant set $J$ and cap $i/1000$ at 5, sum the available units over its octants and the nine ninths, and divide by $9\,\lvert J\rvert(1000-i)$ to get the extra demand per unit area. Omission of 70 on $Y$ or $T$ remains valid on these cells, because 270 or 180 already excludes $G$ from the supporting measure. The mixed discount and the high and pure bounds retain the nominal sums.

1. **S400.** Give 400 the maximum charge on the small parity and leave 240 unrestricted. A positive comparison excludes absence as well. If 400 were redundant, removing it would preserve these hypotheses. Thus 400 occurs on the large parity with a private point.
2. **Y0.** Suppose 60 differs from $H$. Its digit differs from $G$ by [the private point of 70](../more70/README.md). In the even half on $Y$ it therefore repeats $A$ or $B$ or contains the child of 150 in $F$. This gives 40 per even octant on $Y$, where the nominal sum is at least 856. In `333T` mark each of the eight large octants of 400, adding 40 in that octant throughout both large regions. In `555T` leave 400 unrestricted. In both tuples leave 240 unrestricted. This proves that 60 has digit $H$.
3. **small, A, B, C.** Give 240 its maximum charge over the two small regions, or mark it in one of the eight octants of region 1. The files A, B and C cover even octants, octants 1 and 5, and octants 3 and 7 respectively. Use no extra overlap. All these cases are excluded.
4. **one.** Place 240 in region 0 in octant 1 or 5. Use the ordinary excess of 88 on the four ninths of $T\cup Y$ in that octant. No such placement survives.
5. **even.** Let 240 occupy any even octant in region 0. On $Y$ the whole digits are $A,B,H,G$ and the digit of 240. If any repeat, at least 200 units are lost there and the nominal sum 1056 permits that credit. Otherwise 240 has digit $F$ and contains the child of 150 in every ninth. The eight ninths outside $Y$ each have nominal sum 856 and allow 40 each. Either way at least 200 units are available in the octant, summed over ninths. Every test containing this octant uses all nine ninths.
6. **odd.** Finally suppose 240 lies in region 0 in octant 3 or 7 and differs from $H$. On $T\cup Y$ it repeats $A,B$ or $G$, or covers both children of $F$. Each of these four ninths has nominal sum 896 and permits a saving of 80, for a total of 320. This excludes every remaining digit except $H$.

The [digit audit](audit240.py) counts unions directly on 125 residues. It normalizes the digits $A,B,G,H,F$ to $0,1,2,3,4$ and the children of 150 and 100 to 4 and 9 respectively. Permutations of digits and of children within a digit preserve these unions. Its [minima](audit240.txt) for Y0, even and odd are 5, 25 and 40 units of $1/125$. P0 and P1 record an additional test for a digit of 250 or 750 outside $F$ and are unused here.

## Exact verification

The [verifier](verify.py) checks all combinations with the four parity strings at 112, 352 and 448 and all four even octants at 336. For Y0 in `333T` the suffix is the octant of 400, with 5, 6 and 7 reusing the files of 1, 2 and 3. Each row gives the file label, octant of 240 (−1 if not marked), parity string, test and double-event counts and four normalized lower bounds multiplied by $10^{15}$ and rounded down.

| Tuple | Files | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [333T](333T.txt) | 52 | 416 | 36,980 | 13,728 | 506,825,364 |
| [555T](555T.txt) | 36 | 304 | 25,756 | 10,068 | 4,086,590,058 |

Run in this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to compare virtual prices with the direct Python computation.

~~~sh
python3 -B audit240.py
for grid in 333T 555T
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
