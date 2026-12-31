# Locating 270 and 250 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for the 023 comparison](../try023/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T`, 150 is with 30 in $R_0$ and 210 with 42 in $R_1$ modulo 6. Work in orientation `101` with [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) $A=\lbrace0,2,3\rbrace$, $B=\lbrace0,1,2,3\rbrace$.

**Both 270 and 250 occur and are odd. The class of 270 lies in one of $R_0,R_1$.**

## Proof

Use [the position of 420](../try023/README.md#proof). Keep the same physical counts, supports, prices and grouped pair at 7 as there, with the half bit of 60 equal to zero. Allow the transformed residues of 420 to be either 0 or 4 modulo 6. No physical mark for 420 is needed. The quarter $r$ of 88 can again be taken to be 0, 1 or 3 by permuting quarters 0 and 2 with all their descendants. These permutations preserve the two witness sets.

For the label under test use a nominal even address if it is absent. Thus it has odd transformed residue and affects neither large region. The first three comparisons, `2700X`, `2701X` and `2703X`, exclude this possibility as well as an even class at 270 for all three choices of $r$. If an odd class at 270 were in the progression of 6, deleting it would preserve the entire cover and both tests on the large regions. This proves the assertion about 270.

Now test for 250 even or absent. For $r=0,1$, comparisons `2500N` and `2501N` even allow the position of 270 to be unrestricted in the prices, with no contribution to the physical counts. For $r=3$, distinguish the following cases. Use third zero for 126 in $R_1$.

| Case | Region of 270 | Normalized ninth |
|---|---|---|
| `2503L` | $R_0$ | 0 |
| `2503B` | $R_1$, third of 126 | 0 |
| `2503C` | $R_1$, other third | 1 |

In $R_0$ we can permute all thirds, in $R_1$ the two other thirds. Within each third we can permute its three ninths, always transporting descendants as well. This gives exactly the representatives shown. In the [physical lengths](../try023/README.md#proof) add 200 to $1000a$ on this ninth of the indicated region. Use the same ternary address in the count of 126 before sorting. The prices for 270 are restricted only to its region. The same list of weights works for all three representatives, recomputing the physical coefficients and prices in each case.

All eight margins are strictly positive. This finishes the proof.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz). There are 389 regional tests for 270 and 672 for 250, counted with multiplicity. Of these 119 and 186 respectively use the grouped price. The minimum floor, in units of $10^{-15}$, is 1925570892 at `2503L` in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [251,776 projected residues, 143 physical profiles and 353 rank profiles](audit.txt) as well as the varying support of 150. It splits all 183 distinct grouped requests and checks direct integration at each observed depth. There is no whole-region test requiring an average at 150. Use [the same external files and evaluators](../try023/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
