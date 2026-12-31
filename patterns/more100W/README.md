# Six placements for a proper first witness set and the shared digit of 100

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 250 and 270](../proper100W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The first witness set is proper and the three classes at 70, 100 and 210 have the same residue modulo 5.

**The class of 280 occurs with odd residue. Each of 240 and 420 occurs in $R_0$ or $R_1$. Each of 330, 336 and 378 occurs in $R_1$.**

## Proof

Use [the seven pairs of quarters](../proper100W/README.md#cases) $(q,s)$ for the location of 88 and omission of 150 respectively. In each tag the pair forms the first and last characters. As in that argument, take 126 in third 0 of region 1. Use 250 on the large parity. Normalize 270 to ninth 0 of region 0.

Write $x=2t$ and $x\equiv z+3j\bmod27$ in region $z$. In the preceding [physical counts](../proper100W/README.md#physical-counts-and-prices) take the set $Y$ empty and increase the nominal length $a$ at 5 in thousandths by

```math
8+200[z=0][j=0].
```

The local replacement on quarter $s$ of region 0 still includes 270 in the row count wherever active. We use its length with multiplicity. There is no assumption about its digit. Use the same shortening rule for the first event of 70. At $a>800$ use the same upper width $U=200/(1000-d)$ as in [the earlier comparison](../cut100W/README.md#changes-on-the-ninth-of-270) at cap $d/1000$, including in pure coefficients. These fibres all lie in region 0.

### Five consequences of each of seven comparisons

With middle character A leave the five labels 240, 280, 336, 378 and 420 unrestricted. None of their positions enter the physical counts. For each of the five separately take the following forbidden set of transformed residues.

| Label | Forbidden residue |
|---|---|
| 240 and 420 | Anything except 0 or 4 modulo 6 |
| 280 | Odd modulo 2 |
| 336 and 378 | Anything except 4 modulo 6 |

Also forbid absence. For each label let $P$ denote its largest aggregate upper price over all projected residues and $D$ the maximum over its forbidden residues and zero. Restricting just this label increases the lower margin by $(P-D)/w$ where $w$ is the total test weight, using the same units as for the other price terms. This follows by replacing the one maximum in the sum of upper prices. The credit is unchanged. The displayed margin is the least of the five resulting margins. All seven minima are positive, proving these five placements in the original cover.

### The class at 330

Now impose those placements and suppose 330 absent or outside $R_1$, using a nominal address on the small parity when absent. In region 1 we can take 378 on ninth 0 or 1 as indicated by the middle character of the tag. This uses the same permutations as before. In that region add $[j=0]$ or $[j=1]$ respectively to the count at 7 before the marks. There are at most four individual columns, leaving room for the joint event of 70 and 210. The same price of 378 applies to all ninths of region 1. All fourteen margins are positive, completing the proof.

## Verification

The [verifier](check.py) uses [14 lists](weights.gz) and 2,760 regional tests per arithmetic mode. The least margin at 0A0 is 6,192,638,072 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 360 nominal placements, 660,912 projected residues and 40,014 physical cells with multiplicity. The [price review](review.txt) uses the occupied strips before averaging. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
