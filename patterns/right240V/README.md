# Locating 240 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**If 270 lies in $R_0$, so does 240.**

## Proof

By the preceding placements, 240 lies in one of these two progressions. Suppose 270 lies in $R_0$ and 240 in $R_1$. Use [the mixed restrictions for 180 and 270](../cross180V/README.md#proof) with the following changes. The class at 180 now lies in $R_0$ on the half of 28, giving residue 0 modulo 12. Prescribe residue 4 modulo 6 and $2x$ modulo 16 for 240. Here $x=0,1,2,3$ gives its binary eighth, up to swapping the two eighths in any quarter along with their descendants. No other prescribed binary address distinguishes these two eighths.

In each of the seven domains append a three-character suffix. The first is the digit case `D` or `F` of 270 used in [the comparison with 600](../low600V/README.md#physical-comparison). The second is the third $h=0,1$ of 180 after putting 270 on ninth 0 in $R_0$. These choices distinguish membership in the same third and in different thirds. The third character is $x$. All four combinations of digit and third use the same list of weights at a fixed domain and $x$, recalculating prices for each choice.

Use [the physical comparison with 270 on ninth 0](../cross180V/README.md#proof), including the singleton for 198 in all cases. Remove the contribution of 180 in $R_1$. At binary eighth $t$ and ternary ninth $j$, add the following amount to the nominal length at 5 in thousandths.

```math
200[z=0][t\text{ even}][j\equiv h\pmod3]+200[z=1][t=x].
```

The first term counts 180 and the second 240. Keep the `D` and `F` deletions for 270. Write $a$ for the shortened length in thousandths and $s$ for its reduction. On odd eighths of $R_0$ use the same rule for $a>800$ as before. On even eighths of $R_0$, if $a>800$, the possible pairs $(a,s)$ are $(848,0),(808,40),(808,0)$. Here there is a compulsory singleton at 7. Use the ordinary pure bound with the capped discount at 5. Take credit $s/(1000-d)$ at cap $d/1000$, since $d\le800<a$. No smaller pure coefficient is used on these even eighths.

In $R_1$ the new length is at most 648, so [the rectangle at 462](../charge462V/README.md#reproduction) applies unchanged with two marks at 7 and one at 11. Place 126 on third 0. Take the third of 198 and the ninth of 378 independently in $0,1,2$. Every ninth in each third gives the same sorted comparison, since only 378 distinguishes those ninths in this region. Take upper bounds on high and pure terms and lower bounds on the credit separately over these choices. Retain the [weighted test in region 3](../fifth180V/weighted3.md), adding the two charges at a common address there. All 112 comparisons are strict, proving the claim.

## Verification

The [verifier](check.py) uses [28 integer lists](weights.gz) in 12,120 regional tests with multiplicity, including 2,484 grouped tests. The smallest margins at `013-3-D01` are 34,075,207,545 [fast](fast.txt) and 34,075,207,546 [signed](signed.txt) in units of $10^{-15}$. The [audit](audit.py) checks addresses, physical profiles, rank sorting, the rectangle at 462 and mixed prices. See [the audit transcript](audit.txt). A [separate transport check](transport.py) covers [5,184 assignments and 80,640 physical cells](transport.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B transport.py | diff -u transport.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
