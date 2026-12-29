# More orientations with 270 on the large parity

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Use the [orientation of 40, 60 and 100 relative to 28](../traceOneFull/README.md#proof). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Suppose 70 has no private point in $R_0$.

* In [geometry](../loss0100/README.md#geometry) `555T` the orientations `000`, `001` and `111` are impossible. In `010`, `011`, `100` and `110`, the class at 270 must lie in $R_0$.
* In `553T` the orientation `111` is impossible as well.

## Proof

Use the [location theorem for 555T](../demand270/README.md) or [the one for 553T](../demand553/README.md), including the agreement at 5 and the stated compulsory classes. Thus 270 occurs in $R_0$ or $R_1$. In orientation `111` the large parity for 250 was excluded in [555T](../close270/README.md) and [553T](../close553/README.md). Let C denote `111` with 250 on the small parity or absent. Leave 250 unrestricted in every other orientation considered here.

In the transformed coordinates put 126 on third zero of region 1. In case R put 270 on ninth zero of region 0. In L0 and L1 put 270 on ninth zero and one of region 1 respectively. This uses the [same permutations of thirds and ninths](../close270/README.md#proof), keeping the mixed price of 270 unrestricted within its stated region. The following comparisons use both full large regions and the two small diagrams for the actual geometry.

| Geometry | Orientation | Comparisons |
|---|---|---|
| 555T | 000, 001, C | R, L0, L1 |
| 555T | 010, 011, 100, 110 | L0, L1 |
| 553T | C | R, L0, L1 |

Write $s,h,p$ for the three orientation bits. Use the binary eighth $q$, ternary ninth $j$ and large region $z$. Let $D$ indicate the region and ninth of 270. The individual lengths before the two targets on the common digit satisfy the following lower bounds.

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\bmod 2=p]+200[q\bmod 4=s]\\[1pt]
      &\quad +200[z=0][q\bmod 2=h]+200D,\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

As in [the proof locating 270](../demand270/README.md#proof), omit the price of 70 in region 0 while keeping the original price order. In region 1 use the enlarged common digit with grouped prices when eligible. Use [the binary tests through depth four](../octQ0/README.md#tests-at-depth-four). There is no additional mixed intersection credit.

## Overlap in R

Here $s=h$ in all R comparisons of this table. Apply [the truncated overlap bound](../quarters1103/octaves.md#how-much-can-enter-a-certificate) to a subset of compulsory labels. Use 10, 30, 40, 60, 270, 150 and, in the half of 100, also 100. In particular 250 pays its ordinary price and contributes no compulsory length. Set $d=40+40[s=p]$ in thousandths. With the [physical weights of the overlap correction](../more198Z/README.md#the-overlap-correction), let $A=P_s+P_{s+4}$ and $B=P_{s+2}+P_{s+6}$. The correction added to the demand is

```math
dA+\min\lbrace (200-d)A,dB\rbrace .
```

Indeed on the two eighths of the quarter of 40 in ninth zero, a repeated digit among the five coarse labels loses at least 200 in each cell. The truncation allows $200+d$ there. If all five digits differ, the fine labels lose $d$. Let $u$ be the part of $d$ on the digit of 40. In those same eighths the other eight ninths each lose at least $u$, and in the other quarter of this half in ninth zero the loss is at least $d-u$. The truncation allows $d$ in each of those cells. Thus in the distinct case the saving is at least $dA+8uA+(d-u)B$. Both alternatives give the stated bound because $8d\ge 200-d$ for $d=40,80$. No excess correction is added separately.

## Verification

The [verifier](check.py) uses 17 files in 20 comparisons, recomputing each C file for both geometries. The [audit](audit.txt) checks 629,440 projected residues and 71,406 physical cells with multiplicity. There are 2,512 tests, with 518 omissions in region 0 and 614 grouped prices. The minimum normalized floors in units of $10^{-15}$ are 230712993 in the [fast run](fast.txt) and 230712994 in the [signed run](signed.txt), in `010-L0` of `555T`. Each positive floor contradicts the nonpositive comparison required by a cover. This proves the claims.

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use Python integers for the grouped prices. Run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
