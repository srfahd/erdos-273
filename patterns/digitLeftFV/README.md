# Locating 240 when 270 lies in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 82 moduli](../moreLeftFV/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T` and the orientation is `111`. Both 150 and 270 lie in the progression $R_0$ of 30 modulo 6, 210 lies in the progression $R_1$ of 42 and 70, 100, 150 and 210 all use the same digit $F$ modulo 5.

**In the normalization with 112 on eighth 0, the class at 240 occupies eighth 2, 4 or 6. Its digit modulo 5 is that of 60.** Only the first assertion is needed for the [final comparison](../markLeftFV/README.md).

## Six comparisons

Use the [previous comparison](../moreLeftFV/README.md#proof) with all [82 restrictions](../moreLeftFV/support.txt). Write $t$ for the physical sixteenth and $e$ for the eighth of 240. The transformed residue of 240 must be 0, 6 or 12 modulo 24, leaving $e=0,2,3,4,6,7$. The table uses only divisors of 24. Exchanging sibling eighths 2 and 6, or 3 and 7, with their descendants preserves the restrictions, the positions of 112 and 88, and the frame. Use representatives $e=0,2,3,4$. Require the transformed residue of 240 to be $2e$ modulo 16. In `0O` only, put 352 on sixteenth 3 by permuting the descendants of quarter 3. Require its transformed residue to be 6 modulo 16 and count its individual condition at 11 in both regions on that sixteenth.

The class at 240 has a private point. The digits of 10 and 30 would cover it. By the [first witness](../locate270T/quarter.md), the other digits are those of 40, 60 and $F$. In `0O` and `3O` allow all digits. For $e=2,4$ let D denote the digit of 40 and F the fifth digit. The remaining digit gives the claimed alternative.

Only the counts in $R_0$ on eighth $e$ change at 5. Let $Y$ be the ninth of 270. The table gives the retained length $a$ and in parentheses the deletion $s$, in thousandths. Both entries include the 200 of 240 before any deletion.

| Comparison | Outside $Y$ | On $Y$ |
|---|---:|---:|
| `0O` | 648 | 848 |
| `3O` | 888 | 1088 |
| `2D`, `4D` | 648 | 648 (200) |
| `2F`, `4F` | 600 (48) | 800 (48) |

In D, 240 covers 270 on the intersection since [270 uses the digit of 40](../leftRowFV/README.md). In F it covers both 150 and 250 where active. Outside the eighth use the previous counts, in particular the deletion of 270 on $Y$ in quarter 1. Apply the [singleton saving and lift reduction](../even250FV/README.md#counting-residues-modulo-125). The retained forbidden set on digit $F$ still excludes the lifts used there, even when 240 covers them. The 112-thousandths clipping of mixed prices in quarter 1 is unchanged. At 1088 the nominal singleton charge alone permits zero selected mass and a credit of $88/(1000-d)$ with $d=1000\delta_5$, regardless of overlaps.

At 848 the selected mass is at most $152/(1000-d)$. At 888 it is at most $112/(1000-d)$. When $d$ permits the lift reduction the respective bounds equal the reduced event widths of 70. Otherwise the ordinary event width is $200/(1000-d)$ since $d\le800$. Thus the [enlarged event](../six/events.md#suppression-order-and-events) fills the selected space. Use the individual restriction at 7 there. The high factors use the separate bounds with singleton length capped at 800 on axis 5. No other change to the comparison is needed.

The two unrestricted comparisons exclude 0 and 3. The other four exclude D and F on the remaining eighths.

## Verification

First regenerate [the support table](../moreLeftFV/README.md#verification). The [six lists](weights.gz) used by the [verifier](check.py) contain 1,140 regional tests. Their smallest normalized floor occurs in `0O` and equals 3382446786 in [fast mode](fast.txt) and 3382446787 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [188,832 projected residues and 19,332 cells](audit.txt) with multiplicity. A [residue calculation](bitsets.py) checks the permutations and [17,280 sets of residues](bitsets.txt) modulo 125. The [price check](review.py) performs a [separate integration](review.txt).

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for script in audit bitsets
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
