# The common digit of 70 and 210 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Throughout the 35 geometries,

$$
a_{70}\equiv a_{210}\not\equiv a_{10}\pmod5,
\qquad
a_{70}\not\equiv a_{210}\pmod7.
$$

By the [private points in the progression of 42](../exchange0000/README.md#the-digits-at-7), neither class can have the digit of 10 modulo 5. They are distinct modulo 70 since 70 divides 210. Thus it suffices to exclude distinct digits modulo 5. Assume they are distinct in what follows.

## Whole regions

Use the [known locations](../frontier0000/README.md#conditional-theorem). Both 70 and 210 occur. In the transformed coordinates take 30, 60, 66, 150 in region 0 and 42, 126, 210 in region 1. Charge 10, 22, 28, 40, 70, 88, 100 and 250 in both large regions. Each of 198, 270 and 330 is in one of the two regions, independently. Leave 396 unrestricted.

Use the [whole-region prices of branch F](../joint0003/README.md#the-binary-calculation) in all four regions with only the following change to the mixed prices. The high, pure and unlisted bounds retain their usual discounts at 5. There are no additional discounts at 7 or 11.

## Mixed prices in region 1

Apply the [distinct-digit comparison](../digit210/README.md#the-union-event-in-mixed-prices) in region 1 when the cap at 5 is $d/1000$ with $d\le208$. For other tests retain the usual mixed prices. Here the compulsory singleton lengths at 5 in thousandths are

$$
n_q=208+200[q=s]+40[q\equiv p\pmod2].
$$

The quarter $s$ belongs to 40 and the half $p$ to 100. The base is from 10 and 250. All retained rows have full binary width. Since $d\le208\le n_q\le448$, the singleton loss bound $H_q=(n_q-d)/(1000-d)$ is at most $1-2v$ for $v=200/(1000-d)$. Its minimum is $L=(208-d)/(1000-d)$ and its mean is $(278-d)/(1000-d)$. The [sorting argument](../joint0003/README.md#the-binary-calculation) therefore gives the discounts $D=(348-d)/(1000-d)$ at binary rank one and $D=L$ above that rank. Both are in $[0,1-2v]$.

At any point of region 1 on the two low axes 2 and 3, 70 and 210 together impose a single requirement of length $1/7$ at 7 over each of their two distinct digits at 5. The pair loss uses the same input for either digit. The union event has mass at most $2v$. Let $C$ be the pair loss from the labels prime to 5 and $C^+$ its value after inserting one such requirement. Insert the compulsory union first. Each remaining positive-depth event at 5 has upper mass at most $v$, so the extra requirement is present at every positive rank and the rank-zero term is

$$
(1-D-2v) C + v C^+ .
$$

Indeed the constant $C$ has coefficient at most $1-D$ before removing positive ranks. The increment $C^+-C$ has coefficient at most $2v$, including $v$ on the positive ranks. Both coefficients in the displayed expression are nonnegative. On prefixes with spare capacity at 5 suppress only the other targets. The rank-one interpolation then uses the pair loss at one plus the remaining target count. Its slopes and increasing differences obey the [same bounds](../rederive339/README.md#singleton-loss-and-spare-capacity), as in the distinct-digit comparison. This allows the usual compression and telescope on the remaining labels, with the constant contribution assigned to 70 and zero assigned to 210. Both classes are compulsory.

## Verification

The [integer calculation](check.py) inserts a virtual requirement at 7 before the remaining labels. This gives $(1-v) C^+$ at rank zero. Subtract $(1-2v) C^+$ and add $(1-D-2v) C$ there. For each of these corrections the labels used have no condition at 5, so their pair loss is constant across the ranks of 5. Evaluate them by placing those labels first in the price order. Every term is rounded up separately, using a lower bound before subtraction. The [rational calculation](confirm.py) instead uses the explicit compulsory union in [the separate kernel](../digit210/separate.py). It maximizes the combined charges over each label's allowed destinations.

The 35 files contain 2,009 regional tests, including 459 refined tests, and 3,847 shape records. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 60116058560 and 60116058563 units of $10^{-15}$, both in `555T`. Each is positive. This contradicts the nonpositive comparison required for a cover and proves the common digit. The [audit](audit.txt) checks all 16,384 nominal assignments from the geometry and the three region choices, the discounts and the two transcripts. The conclusion restricts this word and leaves open the case of a common digit.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both calculations accept a final `--fast` after building the [ordinary accelerators](../col88/README.md#reproduction) and [special kernel](../digit210/README.md#exact-checks). Compare the first two outputs to the archived transcripts before auditing.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
