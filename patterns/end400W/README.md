# Distinguishing the digits of 70 and 150 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5. Let $G,J$ denote the [distinct digits](../lift270W/README.md) of 150 and 270 modulo 5.

**The digit of 70 is $J$ and that of 100 is $G$.**

## Proof

The [common digit theorem](../avoid270W/README.md#the-common-digit-of-40-and-60) puts 70 and 100 each on $G$ or $J$. Suppose 70 uses $G$. By [the first restriction](../restrict70W/README.md) the quarter of 88 is 3. By [the quarter of 240](../quarter240W/README.md) the class of 240 is in quarter 3 of $R_0$ with the common digit of 40 and 60. The [five increments](../fiveGainW/README.md) now exclude 100 on $J$. Thus 100 and 150 use distinct lifts of $G$ modulo 25 by [the first witness in quarter 1](../allLeft/README.md).

Apply [the preceding comparisons at 400](../lift400W/README.md). Together with those comparisons it suffices to check ten further cases. We give the joint normalization explicitly. In the transformed coordinates $x=2t$ keep 112 on eighth 0 and 40 on quarter 1. Let $i,e$ be the eighths of 336 in $R_1$ and 240 in $R_0$, respectively.

* If 352 lies outside quarter 3, normalize $e$ to 3 by exchanging sibling eighths in quarter 3 if necessary. Exchange eighths 2 and 6 to take $i=0,2,4$. These are the earlier cases beginning with `o`.
* Otherwise transport 352 to sixteenth 3 by exchanging sibling eighths and sixteenths in quarter 3. Keep both $e=3,7$. Again take $i=0,2,4$. The new tags are `i` followed by $i,e,f$, where $f$ denotes the eighth of 400, with 9 keeping its position unrestricted.
* For $i=0$ take $f=9$ here. For $i=2,4$ the earlier comparisons cover 400 on the small parity and on all even eighths. When $i=4$, one may exchange eighths 2 and 6 to represent the latter two by 2. When $i=2$ both must be retained. The earlier comparisons also cover 400 on eighths 1 and 5, represented by 1. It remains to take $f=3,7$ here, keeping both choices because of 352.

All exchanges transport descendants. In particular no exchange in the quarter of 352 is used after putting it on sixteenth 3. The [joint orbit check](orbits.py) treats every address modulo 32 at 352, both possible eighths at 240, all four even eighths at 336 and all addresses modulo 16 at 400. It includes both alternatives for the digit of 400 used when the normalized eighth is 1. The [8,192 entries](orbits.txt) map to 29 earlier and ten new comparisons.

Use [the same verifier](../lift400W/check.py) for the new cases. Mark 352 and 336 on their prescribed supports and 240 at 5 on its eighth. For $f=3,7$ require $x\equiv2f\bmod16$ at 400 and add 40 thousandths to the individual length at 5 on that eighth in both large regions. No individual overlap saving is used. Even when 240 and 400 share an eighth the nominal length is at most 928 thousandths. For the upper mass the length is truncated at 800. The preliminary cap at 888 in the call to the earlier physical calculation therefore has no effect.

On $R_0$ the two lifts at 100 and 150 exclude two lifts from the digit of 70 on the half of 100. On the other half one lift is excluded. On $R_1$ the lift at 100 reduces the width for the [union of 70 and 210](../lift270W/README.md#one-lift-less-on-the-digit-of-70) on its half. Keep the [five price increments](../fiveGainW/README.md#additional-labels-at-consistent-addresses) with these widths. The ten positive margins complete the contradiction. Thus 70 uses $J$ and the [simultaneous restrictions](../cross70W/README.md) give the digit $G$ for 100.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) and recomputes 1,649 regional tests in each mode. The least floors in units of $10^{-15}$ occur at `i237`, with 637881770 in [fast mode](fast.txt) and 637881774 in [signed mode](signed.txt). The [audit](audit.py) checks [314,720 projections, 27,396 physical cells, 1,016 event endpoints, 5,504 subset inequalities and 1,080 charges](audit.txt). The [price review](review.py) checks [the shortened prices and unions](review.txt) by direct integration. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B orbits.py | diff -u orbits.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
