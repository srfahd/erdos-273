# Locating 330 and 378 without a large contribution from 270

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used at 420](../even420V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 lies in the progression $R_1$ of 42 and the classes at 70 and 210 agree with 60 modulo 5. Suppose 270 is absent, has even residue, or is covered by the fixed classes at 6, 10 and 30.

**Both 330 and 378 occur in $R_1$ and have private points.** Either parity of 250 is allowed, as is its absence.

## Two steps

In the covered case remove 270, preserving all other hypotheses. Apply [the parity test at 280](../small280V/README.md#conditional-theorem) and [the location of 420](../even420V/README.md#conditional-theorem). Both 280 and 420 now have even transformed parity. Restrict their cumulative prices accordingly. Retain all other conventions of [case X](../small280V/README.md#cases-and-individual-counts), including the counts of 70 in $R_0$, the full pair of 70 and 210 in $R_1$ and [the clipped comparison in quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0). In particular there is no singleton deletion credit. Use quarters 0, 1 and 3 of 88 up to symmetry, and separate a large 250 (L) from a small or absent one (S).

* In A, exclude the transformed residue 4 modulo 6 at 330. Keep 378 free. All six margins are positive, so 330 is in $R_1$.
* In B, restrict 330 to residue 4 modulo 6 and exclude this residue at 378. Apply [the mark at 11](../newLeftFV/README.md#the-mark-at-11) from 330 throughout $R_1$. Its event at 5 has width $v_5=\gamma_5/5$. For the pair of 70 and 210 use the ordinary suppressed width $T=\max(v_5/5,v_5-(d-a)_+/(1000-d))$ with cap $d$ and individual length $a$ in thousandths. No lift reduction or coincidence of the digit of 330 with the common digit is assumed. The nominal lengths in $R_1$ are at most 448 thousandths. Keep the mixed price of 330 unchanged. All six margins are again positive, placing 378 in $R_1$.

Absence of the tested label is included at each step by assigning a nominal small address. Removing a redundant class at either label preserves the hypotheses, giving privacy in the original cover.

## Verification

The [verifier](check.py) uses [six integer lists](weights.gz) over 1,344 tests with multiplicity. For each stage and quarter of 88, one list serves both cases of 250 with recomputed prices and physical counts. Both minimum normalized floors are 1768327871 in units of $10^{-15}$, at `0XLB` in [fast mode](fast.txt) and [signed mode](signed.txt). The [audit](audit.py) checks [377,664 projections and 28,224 physical cells](audit.txt) with multiplicity, evaluating the joint bounds by nesting the two event intervals. The [direct integration](review.py) checks [28,952 prices on the 56 clipped tests](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
