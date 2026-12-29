# Successive location restrictions exclude NX

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42 respectively. Suppose the digit of 420 at 5 differs from the [common digit of 70 and 210](../unionR1L/README.md).

**Then 198 is in $R_1$ or 270 is in $R_0$, possibly both.** This excludes [case NX](../limits420/README.md) with no assumption on 396.

## Proof

Suppose both locations fail. Use [the exceptional half](../join420R1/README.md), so 420 lies in $R_1$ and agrees with 28 modulo 4. Take the identical physical terms, mixed comparison, high and pure bounds and address restrictions as in trial E there. In addition disallow region 1 at 198 and region 0 at 270. Either restriction includes absence. No intersection credit is taken. In particular use the union of 70 and 420 in every test confined to the even half of $q$ in region 1 and keep the ordinary target 210 in its original relative order. Here $q$ is the physical eighth in [orientation 111](../side555T/README.md).

Use the following comparisons in order, changing only the allowed addresses. The first nine tests each forbid the indicated destination at the label being tested and retain the destinations forced in earlier steps. Their positive margins contradict the nonpositive comparison required of a cover. Thus at every step the tested label must occur at that destination. A missing label would permit a small location.

| Steps | Labels in order | Forced destination | Suffix |
|---|---|---|---|
| 1 to 5 | 330, 462, 378, 336, 270 | Region 1 | `-1` |
| 6 to 8 | 112, 448, 352 | Both large regions, original residue odd | `-0` |
| 9 | 180 | Region 0 | `-0` |

For 270, forbidding region 1 at step 5 leaves only the small regions. No new contribution from the physical ninth of 270 is used in the subsequent steps. Likewise the other locations above are used only in the address restriction, with no change to physical lengths.

Now suppose the quarter of 88 has odd $q$, or the quarter of 112 has odd $q$. The two files with suffix `-7` forbid these two possibilities separately, each retaining the preceding nine destinations but independent of each other. Both labels therefore lie on the half of 28.

The two even quarters can be exchanged without moving the quarter of 40 or changing any of the restrictions used. This is a permutation of the binary congruence partitions within the half of 28. Put 112 on $q$ congruent to zero modulo 4. The two files `Q0` and `Q2` now specify the quarter of 88. Both give positive margins, exhausting the possibilities. The intermediate restrictions on the nine labels belong only to this contradiction.

## Verification

The [verifier](check.py) reuses the physical bounds and price rules of the exceptional-half comparison with new files of multipliers. The [audit](audit.txt) enumerates 442,368 nominal combinations of regions, parities, the quarter of 88 and the eighth of 112. It records the first failed destination or the final quarter, checks 156 address projections and identifies all 110 uses of the union among 1,315 regional tests. Both the [fast](fast.txt) and [signed](signed.txt) runs give positive normalized floors in all thirteen comparisons. The minima in units of $10^{-15}$ are 436136571 and 436136574 in `88-7`.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
