# Three distinct digits on the half of 100

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose 88 is on quarter 3 with 40 on quarter 1, and 70 and 270 agree modulo 5.

**If 420 lies in $R_1$ on the half of 100, its digit at 5 is one of the digits of 70 and 210.**

## The union in the progression of 42

Suppose the three digits differ. Use [the physical comparison](../support101W/README.md#the-seven-comparisons) for `L309` with 112 on eighth 0 and 336 free on the half $H$ of even $t$ in $R_1$. Keep the other half $K$ for 100. In the transformed coordinates $x=2t$ the address of 420 is $10\bmod12$. The eighth of 240 and the positions of 352 and 600 are unrestricted. Use the same shortening at 70 in $R_0$ as in [the T comparison](../restrict70W/README.md#proof). The digit of 270 on ninth 0 covers the event of 70 there. Its compressed height is $8/27$, so interpolate the mixed prices at ternary exponents one and two with weights $5/6$ and $1/6$ respectively.

In $R_1$ the class of 420 supplies one further digit at 5 on $K$. At fixed binary and ternary coordinates the active classes among 70, 210 and 420 give **one** condition at 7 on the union of their digits, since each digit belongs to just one active class. As in [the enlarged union comparison](../other0100/README.md#enlarged-union-in-region-1), suppress only the other eligible targets. Write $a$ for the compulsory length at 5, $U=1-H_5(a)$ for the upper mass and $v=\gamma_5/5$. Use

```math
T=\min(U,nv),\qquad n=2+[t\in K].
```

Indeed each active digit has mass at most $v$, and their union has mass at most $T$. Since $a\le448/1000$, we have $v\le T\le U$. Enlarge the union to an event of mass $\min(m,T)$ at selected mass $m$, imposing one condition at 7 throughout. Retain the actual condition on each original digit and choose the added condition arbitrarily elsewhere. The same enlarged event works for the mixed comparison and the [high and pure bounds involving 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), where $b\le5,c\le3$ and the event still has multiplicity one. No intersection credit enters.

For the mixed prices the enlarged event is compulsory. All other positive ranks of 5 have widths at most $v$. With $C,C^+$ the pair costs on the list independent of 5 before and after the single extra condition at 7, the rank-zero term is

```math
(U-T)C+(T-v)C^+ .
```

As in [the two-strip argument](../union250/README.md#the-union-across-ninths), sort $U-T$ and $T-v$ separately in each test. Each coefficient is nonnegative, the pair costs are increasing and supermodular in the optional labels, and the same compressed positions maximize the two sorted bounds. All ninths have the same strip data here. This applies also to a test containing both halves, since the input to the pair cost is one extra condition on either half.

The verifier uses the label 210 for this compulsory event, charges 70 zero in $R_1$, and removes 420 from the optional list there. Equivalently put 420 last and discard its final increment. Earlier prices depend only on their own prefixes. The union already pays for every occurrence of 420 on its entire prescribed support. The independent price review omits 420 before integrating. The resulting margin is positive, proving the assertion.

## Verification

The [verifier](check.py) uses [one list](weights.gz) with 137 regional tests. The normalized floors in units of $10^{-15}$ are 14831452971 in [fast mode](fast.txt) and 14831452973 in [signed mode](signed.txt). The [audit](audit.py) checks [31,472 address projections, 2,628 physical cells and 200 endpoints](audit.txt). A [separate integration](review.py) checks the [mixed prices in both large regions](review.txt).

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed; do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
