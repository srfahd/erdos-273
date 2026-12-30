# Two more odd classes in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for orientation 111 with two and four witnessing quarters](../mirror02/README.md#conditional-theorem), in particular $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The classes at 462 and 600 occur and lie in $R_0$ or $R_1$.**

## Proof

Retain [the five parities and the two half restrictions](../mirror02/README.md). Suppose one of 462 or 600 is absent or even. Give a missing class a nominal even address. A class contained in the progression of 6 can first be deleted without affecting either witness set. In transformed coordinates the tested label has odd parity.

Split by the quarter $r$ of 88. Interchanging quarters 0 and 2 simultaneously in all finer addresses preserves the witness sets, the half of 28, the quarter of 40 and both prescribed halves of 60 and 100. Hence $r=0,1,3$ suffice. When testing 600 with $r=3$ also put 280 in quarter 0, using the same interchange if necessary since this leaves quarter 3 fixed. In every other case relax the quarter restriction of 280 entirely, retaining only its parity. The mixed projection for 420 uses only its two possible regions. No physical mark from 280 or 420 is used here.

Apply the [first five comparisons' construction](../mirror02/README.md#proof) with the one change to compulsory lengths

```math
11c=1+z+[q\bmod4=r].
```

The last term counts the actual column of 88, at transformed residue $2r$ modulo 8. This does not affect the grouped calculation at 7 with 70 and 210, and no mark at 11 is used. Each tag gives the tested modulus and $r$. The six positive comparisons prove the assertion.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 632 regional tests, including 207 grouped tests. No mixed credit is needed. The smallest floors in units of $10^{-15}$ occur at `600-3` and are 1055137912 in [fast](fast.txt) and 1055137913 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks both uses of the quarter symmetry, 188,832 projected residues, 93 physical profiles and 220 rank profiles.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
