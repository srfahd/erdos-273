# Five classes in the progression of 42 when 100 is absent or even in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. If 100 is absent or has an even residue, **each of 126, 198, 210, 330 and 396 occurs in $R_1$ and has a private point**.

## One comparison for all exceptional placements

The [previous step](../even100A/README.md) puts 150 in $R_0$ and 250 on the odd parity. Use its same 35 geometries and fix all its displayed charges, now placing 250 on the two large regions. Continue to use the binary discount of branch `A` from that step, counting the mandatory lengths at 5 from 10, 30, 40, 60 and 150. In particular do not need a compulsory length from 250 or a placement hypothesis on 270.

Let $E=\lbrace 126,198,210,330,396\rbrace$. An exceptional assignment puts some $m\in E$ outside region 1. Assign an absent label a nominal small destination. For a fixed file write $F(m,z)$ for the combined charge of $m$ in region $z$ and $U_m$ for its maximum over all four live regions. Then the maximum contribution of $E$ over all exceptional assignments is

$$
\sum_{m\in E}U_m-\min_{m\in E}\left(U_m-\max_{z\in\lbrace 0,3,5\rbrace}F(m,z)\right).
$$

Indeed select a witness $m$ to the exception and independently maximize the charges of the other four. The formula maximizes over the choice of witness. It also covers assignments with several witnesses.

The [integer calculation](replay.txt) enumerates the fifteen choices of witness and exceptional destination, while the [rational calculation](confirm.txt) uses the displayed formula. The [audit](audit.txt) checks the choices against all $4^5$ tuples. Across all geometries there are $2048(4^5-1)=2095104$ exceptional assignments. The 35 files give 1,160 tests and 3,749 shape records in 960 explicit comparisons. The two minimum normalized floors at scale $10^{15}$ are 922881442 and 922881443, both in `A-335B`. Their positivity contradicts the nonpositive comparison required for a cover. Deleting any redundant member of $E$ would give an excluded assignment in the same word, proving the private point assertion.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
