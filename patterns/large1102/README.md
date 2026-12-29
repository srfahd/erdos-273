# Locating 198 and 270 when both 40 and 60 are opposite 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 60 differ from 28 modulo 4 and 100 agrees with 28 modulo 4. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. If 270 occurs in either large region, then **270 lies in $R_0$ and 198 has a private point in $R_1$**.

## Address restrictions

Apply the [seven T comparisons](../allT/README.md) and [two D comparisons](../bothD/README.md). In particular 112 is present in the half of 28. On the transformed large parity $x=2q$ use the [normalization E](../t355/aligned/README.md#address-of-112) with 112 at $q=0\bmod8$. Thus 28 and 100 are on even $q$, 60 on odd $q$, and 40 at $q=1\bmod4$.

Use the [weighted comparison](../join210/check.py) for the first three bits `110` and specify the region $j=0,1$ of 270 with a fourth bit. Charge 270 at transformed address $4j$ modulo 6. With suffix Y charge 198 at address 4 modulo 6, with N take the maximum over all other addresses, allowing absence. Without a suffix its charge remains unrestricted.

| Tuples | Keys tested | Number of comparisons |
|---|---|---:|
| All nine | `1100N` | 9 |
| All except `333T` and `555T` | `1101` | 7 |
| `333T` and `555T` | `1101N` | 2 |
| `555T` | `1101Y` | 1 |
| `333T` | `1101Y` split by the two parities of 352 | 2 |

Leave 448 unrestricted throughout and 352 unrestricted except in the last row, which allows either parity if 352 is absent.

## Physical lengths

Use the [ordinary singleton lengths](../digit210/README.md#the-physical-lengths) with $s=h=1$, $p=0$. Let $X$ be the ternary ninth of 270 in $R_j$. At a binary position $q$ and ternary ninth $y$ in $R_z$ the nominal length at 5 in thousandths is

$$
208+240[z=0]+200[q\equiv1\bmod4]+200[z=0,\ q\text{ odd}]
+40[q\text{ even}]+200[z=j,\ y=X].
$$

When $j=1$ the only other ternary dependence in $R_1$ is the third of 126 at 7. Both relative positions of $X$ are used for the high and pure bounds, inside and outside that third. The mixed discount at 5 depends only on the lengths at 5. There are nine rows of $X$ before any deletion. As in the [ordered-row calculation](../extend355/README.md#proof-of-the-comparison), use the smallest allowed discount after a deletion, and maximize the high and pure terms independently. The [extra length for 112](../t355/aligned/README.md#additional-compulsory-length) is $1/7$ in octant zero and independent of $X$. It enters before binary sorting. Retain the [discount off the shared digit](../full331/README.md#an-additional-discount-off-the-common-digit), the [two-target event](../join210/README.md#suppressing-two-targets-with-a-common-digit) in $R_1$ when applicable and the [support bound for unlisted labels](../tail355/README.md). Keep the full ordinary mixed price of 70 in $R_0$.

For $j=0$, the only ordinary excess is 48 in quarter 1 of $X$. If $n$ rows are retained in $R_0$, use $n-72$ rows for this credit. For a test containing that quarter, of weight $v$ and cap $a/1000$ at 5, the addition to the margin is

$$
\frac{48(n-72)v}{24\cdot81\cdot(1000-a)}.
$$

The [truncation argument](../odd180Y/README.md#compatibility-with-the-price-bounds) applies since the nominal length is 1048 before this credit.

All margins are positive, contradicting the nonpositive bound required of a cover. This leaves only `1100Y` in each tuple. A redundant 198 could be deleted without changing the hypotheses, giving the excluded case `1100N`. Hence 198 has a private point.

## Reproduction

The [verifier](verify.py) uses 21 files with 1,605 regional tests and 672 grouped events. It also checks the 211 distinct sets of widths used for $j=1$ by [direct expansion](../full331/audit.py), including all nine possible positions of $X$ in $R_1$. Each [output row](replay.txt) lists tuple, key, restrictions at 112, 352 and 448 (A meaning unrestricted), and normalized margin rounded down at scale $10^{15}$. The minimum is **2,351,912,735**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
