# The digit of 60 in 333D at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Assume `333D-1111` and one of `ELL`, `ESL`, `ESS`. Then **60 has the common digit $G$ of 70 and 210 modulo 5**. The first digits at 5 of 10, 30, 40 and 60 are all distinct. The residues of 100 and 150 modulo 25 are distinct lifts of the remaining digit. Moreover 180 must occupy the even half of region 0, except that in `ESL` it may also occupy the odd half of region 1.

Use [the transfer from 331D](../lift331/README.md#transfer-to-333d) to leave only `000`, `110`, `111` in the [eight-position partition](../double1111/README.md#partition). In all three positions 180 misses quarter $q=1\bmod4$ of region 0. So does 270, in region 1. We leave 240 and 420 unrestricted. Use the same physical prices and [support bound for unlisted moduli](../tail355/README.md).

## Three alternatives

In that quarter the compulsory sum at 5 consists of four whole digits from 10, 30, 40 and 60, two cylinders of length $1/25$ from 100 and 150, and a cylinder of length $1/125$ from 250. Their nominal sum is $888/1000$ on all 81 rows.

* **H.** If the first six labels overlap, the loss from overlap is at least $1/25$. This includes the case where the only repetition is between the two identical cylinders modulo 25. Save $40/1000$ throughout the quarter using [the truncated saving](../t355/joint.md#recovering-the-overlap-at-5). The adjusted sum is $848/1000$ and there is no ordinary excess on this quarter. In a region 0 test of binary depth $l$ containing the quarter, the additional demand divided by the area of that test is $40/(2^{3-l}(1000-i))$, with cap $i/1000$ at 5.
* Otherwise the four whole digits are distinct, and the cylinders of 100 and 150 are disjoint in the missing digit. Since [the digit $G$ differs from those of 10, 30 and 40](../thirds0103/status.md#restrictions-throughout-f1), it is either the digit of 60 or that of both 100 and 150.
* **G.** If 60 has digit $G$, omit 70 on the odd half of $q$ in region 0, as in [the earlier comparison](../pairs550/README.md#key-1102). The singleton measure there vanishes on that digit. In a whole test compress the shortened binary support of 70 at depth two. In tests entirely inside the odd half leave 70 out of the mixed loss. Leave the actual address and all high and pure bounds unchanged.
* **J.** If 100 and 150 have digit $G$, use [the two endpoint estimate](../fine70/README.md#when-100-and-150-have-digit-g) in region 0 when $i\le448$. The labels 10, 30, 150 and 250 support that cap everywhere. Give the kernel with 70 at depth two of 5 weight $1/2$ on tests entirely within the odd half and $1/4$ on other tests. Use ordinary prices for the remaining weight. The physical amount of 180 affects only the sorted discount on terms prime to 5 in these mixed bounds.

## Verification

The [verifier](confirm.py) normalizes 10, 30 and $G$ to distinct digits 0, 1 and 2. Among 6,250 assignments of 40, 60 and the residues of 100 and 150, the counts in H, G and J are respectively 6,170, 40 and 40.

The [signed comparison](replay.txt) first reuses the weights from `331D` on all 27 branches. Only H gives positive margins. Six new vectors suffice for J, sharing the weights between `110` and `111` while calculating the two physical grids separately. Two further vectors exclude G in `110` and `111` for `ELL` and `ESS`. This leaves G in `000` for each of the three parity choices and in `110` and `111` for `ESL`.

The columns after the source of the weights give the normalized margin times $10^{15}$ rounded down, the number of regional tests and the number of double events. Using the last comparison for each of the 27 branches gives 3,073 tests and 1,324 double events. The smallest of the 22 positive margins on this scale is 8,178,049,077. The last line verifies the stated signs, including the five negative ones. A negative margin leaves that branch unresolved.

Run the following command here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional accelerators. Add `--cross` to compare the changed mixed prices against Python.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

## The digit of 180 in 000

Under the hypotheses above, if 180 is in region 0 then **its digit modulo 5 is either that of 40 or the common digit of 100 and 150**. Indeed it lies in position `000`. Its [private point](../thirds0103/status.md#restrictions-throughout-f1) rules out the digits of 10 and 30 by containment. We exclude the digit $G$ as follows.

Suppose 180 also uses $G$. On the odd half of region 0 the class at 60 covers every point of 70. On the even half the class at 180 does the same on its ternary third $T$. In the mixed loss omit 70 on this union, where the singleton measure vanishes on $G$. Its remaining support lies in the product of the even half and the 54 rows outside $T$. As in [the two-set omission](../odd180/README.md#the-last-address), the actual address and all high and pure bounds are unchanged.

In tests inside the odd half omit 70 entirely. For all other region 0 tests use binary depth two in a whole test and depth one inside the even half. This compresses its full remaining binary support on the 54 rows and leaves nothing on the other 27. After ternary compression it occupies the 27 inner rows and 27 of the 54 outer rows on that binary support. Every other compressed membership indicator is constant across the outer strip at each fixed binary position. The sorted discount affects only terms prime to 5. Thus the price is bounded by the mean of the two kernels with the indicated binary depth and respective ternary depths zero and two. Both kernels use the same order. No change is made to any test outside region 0.

The [additional verifier](same.py) uses the three existing `J` vectors for `000` as weights and orders alone. It uses no shortening at 5 from case J. All [three comparisons](same.txt) are positive. Their smallest normalized margin times $10^{15}$ rounded down is 97,330,401,552. The same optional flags apply.

The [direct price check](direct.py) inserts 70 on precisely the 54 compressed rows on its remaining binary support. It [checks 66 regional tests](direct.txt), with 45 distinct price requests and 517 labels each. Rounding the two kernels up before averaging can increase a price by at most one unit of the integer price scale. The verifier checks the direction and size of each difference.

~~~sh
python3 -Bu direct.py "$NOTE25" "$UPDATE"
python3 -Bu same.py "$NOTE25" "$UPDATE"
~~~
