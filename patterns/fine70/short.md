# Locating 256 when 486 is in the region of 30

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **If 486 is in the region of 30, then 256 has a private point and has even original residue.** Equivalently, if 256 is absent or odd, then 486 has a private point outside the region of 30.

By the [two pairs theorem](../extend355/pairs.md), it suffices to rule out the six-coordinate assignments `330D` and `550D`. Their tuples are $(x,x,0,8-x,8-x,0)$ for $x=3,5$. Here the last 0 denotes the large parity. A missing class may have any nominal location, with superfluous deletions allowed. Thus each private-point assertion follows by removing the class if redundant and using the prohibited location.

## One row removed

Use the [same partition](../extend355/README.md#proof-of-the-comparison). Remove twelve rows in $x$ for 108 and 162, one in region 0 for 486, and twelve binary columns per row in $8-x$ for 96 and 192. Retain 256 at one of the four even transformed addresses modulo 8, summing both large regions before maximizing. Regions 0 and 1 retain 80 and 81 rows respectively. Use the [arbitrary deletion rule](../more210/README.md#changes-when-a-large-region-loses-rows). For `1110` use only the ordinary excess of 88 thousandths in quarter 1 on eight rows.

The [initial verification](../extend355/confirm.py) excludes 163 of 168 cells on each tuple. There are [30 certificates and 2,634 tests for 330D](../extend355/330D/replay.txt) and [27 certificates and 2,317 tests for 550D](../extend355/550D/replay.txt). The five exceptions on each tuple are

~~~text
1010Y-ESL   1010Y-ESS
1110Y-ELL   1110Y-ESL   1110Y-ESS
~~~

In each case normalize 112 to $q=0\bmod8$. Write $Y$ for the ninth of 270 in the region of 30. At least eight of its nine rows and at least 71 of the other 72 rows survive. All overlap corrections below use [the truncated saving](../t355/joint.md#recovering-the-overlap-at-5) before sorting.

## The even half of 60

For `1010Y` use [the three alternatives of the W comparison](../extend355/vertical.md#the-last-four-cells) with the following changes.

* In H0, charge the saving of $1/25$ on the even half of $q$ in only eight rows of $Y$. The full-space area of this set is $8/(12\cdot81)$.
* In G270, the class at 70 is unnecessary on $Y$. At most 72 rows can require it, of which the compressed inner strip takes 27. The outer strip now has 53 rows. The [mixture for 70](README.md#when-270-has-digit-g) uses the ordinary calculation with weight $45/53$ and the one with ternary depth two with weight $8/53$.
* In G150, use only the restriction from 150, with weight $1/4$ on the calculation at depth two of 5 for caps up to $448/1000$. Other caps use ordinary prices.

Indeed, H0 excluded, the digits of 10, 30, 60, 270 and 150 are all different. The common digit of 70 and 210 differs from the first three by the private point of 70 in this half. Hence G270 and G150 suffice.

## The odd half of 60

For `1110Y` consider quarter 1, meaning $q\equiv1\bmod4$, in region 0 outside $Y$. There are four whole digits from 10, 30, 40 and 60, two cylinders of length $1/25$ from 100 and 150, and a length $1/125$ from 250. Their nominal sum is $888/1000$.

* **H1.** If the first six labels overlap at all, the overlap is at least $40/1000$. Deduct this on 71 rows in quarter 1 when testing that quarter or the odd half. The ordinary excess on $Y$ is disjoint from this deduction.
* Otherwise the four whole digits are distinct, and the cylinders of 100 and 150 are disjoint in the fifth digit. **Q1** applies if 270 repeats any of the four whole digits. On quarter 1 in $Y$ there is overlap of at least $200/1000$. The sum $1088/1000$ allows all of this after truncation at $800/1000$. Use the additional $112/1000$ beyond the ordinary $88/1000$.
* **Q3** applies if 270 takes the fifth digit. On quarter 3 in $Y$ the label 40 is absent from the count. The sum is $888/1000$. Now 270 covers both cylinders of 100 and 150, wasting at least $80/1000$. This entire saving is available on quarter 3, disjoint from the ordinary excess in quarter 1.

Apply Q1 and Q3 on eight rows in every test containing the corresponding quarter. Thus a saving of $v/1000$ on $r$ rows of one quarter adds $vr/(24\cdot81\cdot(1000-i))$ to demand per unit weight for cap $i/1000$. This argument allows every digit of 70 and leaves its price unchanged.

## Verification

The [verifier](short.py) checks exactly three alternatives for each of the ten initial exceptions, using the [common calculation](../join210/check.py) and the [virtual prices](replay.py). The [replay](D/replay.txt) contains 3,429 tests including 1,269 double events, 50 distinct virtual price calculations and 238 sets of widths. The smallest normalized margin times $10^{15}$ rounded down is 7,193,157,455. Use the [same inputs and flags](README.md#exact-verification).

~~~sh
python3 -Bu ../extend355/confirm.py "$NOTE25" "$UPDATE" 330D
python3 -Bu ../extend355/confirm.py "$NOTE25" "$UPDATE" 550D
python3 -Bu short.py "$NOTE25" "$UPDATE"
~~~
