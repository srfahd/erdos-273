# The quarter of 88 with 270 by 30 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for 270 in the progression of 30](../leftRowFV/README.md#conditional-theorem). In particular the word is `0100100`, the geometry is `555T` and the orientation is `111`. Both 150 and 270 lie in the progression $R_0$ of 30 and 210 lies in the progression $R_1$ of 42. The classes at 70, 100, 150 and 210 have the same digit $F$ modulo 5.

**Then 88 occupies quarter 3.** This is the quarter of the half of 40 outside quarter 1 of 40. There is no initial condition on 112.

## Cases

By [the digit and parity results](../leftRowFV/README.md), 270 has the digit of 40, 250 is odd and 88 lies outside quarter 1. Use [the five simultaneous placements](../fiveFV/README.md) only to restrict the maxima of the five prices. Suppose 88 is in quarter 0 or 2. Exchange the two even quarters if necessary and transport all finer positions to put 88 in quarter 0.

Split [the placements of 250](../even250FV/README.md#cases) into S, W and N. Case W is the digit of 40. Case N is a lift of $F$ modulo 25 distinct from the lifts of both 100 and 150. Case S comprises all others. In N also place 112. For odd 112 swap the two eighths of its quarter if necessary to put it in eighth 0, 1, 2 or 3. This preserves the prescribed quarters and transports all finer positions. Use transformed residue $2i$ modulo 16 for eighth $i$. Use a small address for even or absent 112.

| Tags | Condition on 112 | Deletion of 250 |
|---|---|---|
| `0S9` | free | half of 100 in region 0 |
| `0W9` | free | quarter 1 in both regions and the ninth of 270 in region 0 |
| `0N0`, `0N1`, `0N2`, `0N3` | odd, final character specifies eighth | none |
| `0N9` | even or absent | none |

Use the [calculation in region 0](../leftRowFV/README.md#proof) with the deletion of 270 in quarter 1 on its ninth. In W the additional deletion of 250 elsewhere on that ninth is allowed because 270 has its digit. Use the union of the two indicated supports, charging the deletion of 250 at most once. Outside quarter 1 on that ninth the added 200 from 270 absorbs the loss of eight, so the lower threshold used in the lift reduction is unchanged. For odd 112 prescribed in N, increase the individual count at 7 by one on the indicated eighth of both regions. The count including the marks is at most six.

## Quarter 1

Change only tests entirely in quarter 1 of $R_0$. Use the [clipping lemma](../roofFV/README.md#clipping-lemma) without deleting a ninth. The compulsory prefix is 10, 30, 40, 60, 100, 150, 250 and 270, in that order. Before 270 the nominal length at 5 is 888 thousandths. At these caps the nominal singleton loss is already linear by the time 250 is inserted. In S and W, 250 is covered throughout this quarter. Its nominal price is canceled by the deletion credit. In every case 270 is covered on its ninth in this quarter and its nominal price is also canceled there. The net length $A$ in thousandths is 880 in S and W and 888 in N. Thus the loss before optional labels is exactly $(A-d)/(1000-d)$ at cap $d/1000$. This argument also applies if 270 lies in the other region, in which case its price for this test is unused and there is no corresponding credit.

Write $w=1000-A$. Use the same linear increments for the prefix, keeping all its labels. The remaining selected mass is at most $w/(1000-d)$. For every optional label of exponent $h$ at 5 the two endpoint exponents $\max(1,h)$ and $\max(2,h)$ therefore have respective weights $(w-40)/160$ and $(200-w)/160$. Retain the original ternary exponents. The cap has already been reached on the entire test, so there is no rank-zero discount in this comparison. Round both endpoints and the final mean upwards.

The event of 70 can fill the selected mass. The optional prices just proved allow that enlargement. Keep the pure coefficient, which already uses this full event. For the high comparison let $e/1000$ be the cap at 7 and set

```math
D(b)=1-\frac{(1000b-7e)_+}{6000-7e}.
```

Here $b$ counts the other compulsory columns at 7. At rank zero of 7 the previous positive-rank coefficient at 5 uses $D(b)$. After including 70 one may use $D(b+1)$. For $b=0,1$ this is at most $D(b)D(1)$, since the increments of $1-D$ are nondecreasing and $0\le D(1)\le1$. This covers the possible column from 112. Use the constant multiplier $D(1)$ at rank zero of 7 and one at other ranks. These multipliers commute with the physical sorting.

Finally apply the [rank-one saving](../roofFV/README.md#application-to-trial-f) with missing width $(200-w)/(1000-d)$. The relative coefficient at rank zero of 5 becomes $-(200-w)/(800-d)$ times the new positive-rank coefficient. As in that argument, take the difference on the binary upper bounds after sorting the nonnegative weights. The verifier checks $d<800$ and $7e<6000$ on all changed tests.

## Verification

The [verifier](check.py) uses [seven lists](weights.gz) with 1,122 tests. All seven margins are positive, excluding the two even quarters. Both minima occur in `0N2`, with 1967094399 in [fast mode](fast.txt) and 1967094400 in [signed mode](signed.txt) in units of $10^{-15}$. The [physical audit](audit.py) checks [220,304 projections and 25,020 cells](audit.txt) with multiplicity, including the coefficients on 34 clipped tests. The [direct integration](review.py) checks the [mixed prices](review.txt) of both types.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
