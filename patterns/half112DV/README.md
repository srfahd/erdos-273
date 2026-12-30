# The forbidden half at 112 with common digit at 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 420](../even420V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 lies in the progression $R_1$ of 42 and the classes at 70 and 210 agree with 60 modulo 5. Write $H$ for the half of 28 and $K$ for the opposite half, containing 60.

**The class at 112 occurs and has a private point. It either has even residue or lies on $H$.** No restrictions on 280 or 420 are used.

## Proof

Suppose 112 is on $K$. Use the [individual counts and pricing procedure](../small280V/README.md#cases-and-individual-counts) with 280 and 420 unrestricted. The first three characters of each tag specify the [placements of 88, 270 and 250](../quarter420DV/README.md#proof). Exchange the two even quarters when necessary, transporting all finer placements, to put 88 in quarter 0, 1 or 3. Within the quarter of 112 exchange its two eighths if necessary. This fixes the prescribed quarters and sends 112 to eighth $i=1$ or $3$, the final character in the tag. Impose transformed address $2i$ modulo 16 for 112.

Count one additional individual condition at 7 throughout this eighth in both large regions. The count at 7 including all marked targets is at most six. In $R_0$ on $K$ the trace of 70 is covered by 60, and the [clipping procedure in quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0) already accounts for the column of 112 on its prescribed eighth. In $R_1$ retain 70 and 210 as a pair on their common digit.

For cases starting with `0DL` use the list with the full tag. In every other case use the list indexed by the first and last characters of the tag. Recompute the prices and physical counts in each case. All margins are positive, excluding $K$.

The modulus 112 is admissible since 113 is prime. If absent, it could be inserted on $K$. If redundant, it could be moved there. Either operation preserves coverage and all the original hypotheses, contradicting the exclusion. This proves presence and privacy.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) over 6,593 tests with multiplicity. The smallest normalized floor occurs in `0FL1` and is 2361974019 in both [fast](fast.txt) and [signed](signed.txt) arithmetic, in units of $10^{-15}$. The [physical audit](audit.py) checks [1,888,320 projections and 132,570 cells](audit.txt) with multiplicity. A [literal integration](review.py) checks [the prices on clipped tests](review.txt).

Use [the external inputs and evaluators](../even420V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
