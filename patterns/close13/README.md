# A witness of 150 in each half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in $R_0$ and 210 in $R_1$.

**The first witness set $A$ meets both halves.** In particular 150 differs from 60 modulo 5 and from 100 modulo 25. The two distinctions need not be witnessed on the same fibre.

## Proof

The [exclusion of the pair 02 and 0123](../close111/README.md) already gives a witness in the half of 100. If $A$ missed the other half, the [six-quarter bound](../sixQuarters/README.md) would give $A=\lbrace 1,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$. In this case 70 and 210 [agree modulo 5](../allLeft/README.md) and can again be grouped throughout region 1 when the cap permits.

Use [the placement of 126](../force126T/README.md), [the placements of 250, 270, 198, 330, 378 and 396](../place13/README.md), [the parity tests](../parity13/README.md) and [the location of 280, 420 and 600](../halves13/README.md). These give the same restrictions on the other classes as in the [first exclusion](../close02/README.md#proof). Again put 280 in quarter 0, keep 600 free on both large regions and test the three remaining region and half pairs for 420 with all four quarters $r$ of 88. This gives twelve comparisons in each orientation.

Apply the [same physical bounds](../close02/README.md#physical-comparisons) with $d=3$ throughout. Use $\eta=0$ in `101` and $\eta=1$ in `111` for the half of 60. The retained binary interval of 150 still has depth two. It is now the half of 100, since the local choices are on quarters 0 and 2. Thus in $1000a$ replace $40[z=0][q\text{ even}]$ by $40[z=0][q\text{ odd}]$. Use this support in the mixed prices as well. The other lengths and the marks at 7 and 11 are unchanged.

### Smaller sufficient corrections

The full [mixed saving](../halves02/README.md#one-pair-and-additional-marks) is recorded. The following smaller savings already give a contradiction.

* In `111` use only the [singleton excess in region 0](../close111/README.md#a-smaller-sufficient-correction). On ninth zero and quarter 1 the retained lift of 150 adds another $40/1000$, so the excess before normalization is $88/1000$.
* In `101` use only the term $B_0 K$ from the mark at 330 in region 1, restricted to the quarter of 88 and the third of 126. On this part of the grid the compulsory columns of 42 and 126 and, for even $r$, also 28, give $`b\ge b_*=(2+[r\text{ even}])/7`$. The columns of 22, 66 and 88 give $c=3/11$ in the comparison. The following lower bound is independent of the ninth of 378.

```math
B_0 K\ge h_7(b_*)v_5\big(h_{11}(4/11)-h_{11}(3/11)\big).
```

In each test in region 1 multiply this bound by three times the number of sixteenths in the test in quarter $r$, divided by 864. The factor three counts the ninths of the third of 126. Elsewhere use zero. As in the previous exclusion average before sorting with the integer test weights and round down. The reduced margins are all positive.

Hence $A$ meets both halves. In the half occupied by 60 choose a [first-test witness](../liftR1/README.md#private-columns-in-the-progression-of-30). Its active row of 60 cannot contain the lift of 150. The distinction at 100 follows from the witness in the half of 100.

## Verification

The [case check](cases.py) reconstructs all four comparison tables with [68 comparisons and 8,508 regional tests](cases.txt) per arithmetic mode. The final [audit](audit.txt) tests all nine ninths of 378 and 755,328 projected residues. The minimum full floors in units of $10^{-15}$ are 923398382 in [fast](fast.txt) and 923398383 in [signed](signed.txt) arithmetic. The reduced floors have minima 476784676 and 476784677, respectively. The [grouped price check](prefix.txt) compares every grouped request by splitting the support and also integrates sample prefixes directly.

Use the [same inputs and libraries](../oneFull/README.md#running-the-22-tables-together) and run from this directory. The [driver](replay.py) compares fourteen outputs with their stored transcripts. The optional shorter run without `--full` and its two paths omits reevaluation of the inequalities.

~~~sh
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
