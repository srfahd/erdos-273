# Locating 810 by counting the remaining lifts at 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the support theorem](../supportDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. By [the location of 180](../other486X/README.md), it lies in $R_0$.

**The class at 810 occurs, has a private point and lies in the progression of 42 modulo 6.**

## The contrary placement

By the [46 restrictions](../supportDKX/signed.txt), it suffices to exclude a class at 810 in $R_0$. Use the [same seven placements](../supportDKX/README.md#normalization). In transformed coordinates put $x=2t$ on the large parity. Number the eighths by $i=t\bmod8$. Thus $H$, the half of 28, consists of the even eighths and $K$, the half of 60, consists of the odd ones.

The [five distinct digits](../locate270T/quarter.md) modulo 5 are those of 10, 30, 40, 60 and the common digit $F$ of 100, 150 and 250. As 10 and 30 are active throughout $R_0$, the digit of 810 cannot be either of theirs. Consider the alternatives D (the digit of 40 or 60) and F (the common digit).

Remove 810 inside the weighted calculation, keeping every other placement and upper price. Use [the loss inequality with exceptions](../exposed352X/README.md#how-to-charge-an-exposed-residue). No physical count, intersection credit or compulsory prefix involves 810, so the mixed telescope on the remaining sublist gives the old gap plus the full maximum price of 810. The only newly uncovered integers are private to 810.

## Counting the exceptional residues

Take $P=\operatorname{lcm}(810,16,125)=162000$. Each residue modulo 810 has 200 lifts to $P$. They consist of 25 lifts for each eighth, given by the 25 residues modulo 125 above the prescribed digit at 5. This follows from the Chinese remainder theorem since $810=2\cdot81\cdot5$.

* In D with the digit of 40, eighths 1 and 5 belong to 40 and eighth 3 belongs to [240](../third70X/README.md). With the digit of 60 all odd eighths belong to 60. In either case we may allow all 25 lifts on $H$ and on eighth 7, and zero elsewhere.
* In F, [100, 150 and 250 occupy three distinct lifts modulo 25](../traces250X/README.md). Throughout $R_0$ the classes of 150 and 250 exclude five lifts modulo 125 and one more respectively. On $K$ the class of 100 excludes another five. This leaves 19 on even eighths and 14 on odd ones.

Let $n_i$ be the resulting bound on eighth $i$. For a test with binary parameters $(l,u)$ and cap $d/1000$ at 5, the upper cost of the exceptions is zero off $R_0$ and at most

```math
\frac{1000}{P(1000-d)}
\sum_{\substack{0\le i<8\\ i\equiv u\bmod 2^{l-1}}}n_i
```

on $R_0$. Indeed the marginal at 5 costs at most $1000/(1000-d)$ relative to the starting law, and no other auxiliary prime divides $P$.

## Comparisons

Append D or F and a final digit to the support tags. The final digit is 9 when no further position is fixed. For `3XL017F` it takes all four values $0,2,4,6$ for the [eighth of 336 in the progression of 42](../half336X/README.md). In these four cases restrict the price maximum of 336 accordingly and increase the individual count at 7 on its eighth in $R_1$, truncating at five as in [the comparison with 240](../cut70X/README.md). Recompute the physical coefficients and the intersection credit. Keep [both clipped prefixes](../supportDKX/README.md#a-second-clipped-prefix) in $R_0$.

Sum the exception bounds with the test weights. Divide this cost and the gap after deletion by the same total test weight. Round the cost up and the gap down in units of $10^{-15}$. All seventeen differences are positive. This excludes $R_0$.

## Verification

The [verifier](check.py) uses [nine new lists](weights.gz) and eight applications of [earlier lists](../supportDKX/weights.gz). There are 2,625 regional tests with multiplicity. The smallest difference occurs at `0XL219D9` and equals 2180095 in [fast mode](fast.txt) and 2180096 in [signed mode](signed.txt).

The [audit](audit.py) sets the price of 810 to zero in each test, recomputes the comparison and [checks 535,024 address projections and 46,998 cells](audit.txt). A [separate enumeration](private.py) considers [2,025 choices](private.txt) of the residues of 810 and 250 with the other digits normalized. It also checks the exception column allowing for 180 on its third. The [direct integration](review.py) checks [37,224 clipped prices](review.txt).

Reproduce [the support table](../supportDKX/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B private.py | diff -u private.txt -
for script in audit review
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
