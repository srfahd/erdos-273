# Reusing the earlier vectors after the disjunction modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Experiment with certified one-sided bounds

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. The [restriction modulo 4](../end1110Y/README.md) leaves four keys in each of the nine tuples. The first three bits give disagreement with 28 modulo 4 at 40, 60 and 100. The fourth symbol `2` leaves both 198 and 270 unrestricted.

Reuse the [seven T](../allT/README.md) and [two D](../bothD/README.md) collections. For each of the 36 pairs of tuple and key take all the old vectors with that same pair, a total of 63 vectors. Recompute the prices with 112 on the large parity when 40 agrees with 28, or in the half of 28 with its physical length included when 40 differs. Test all four parity choices LL, LS, SL and SS at 352 and 448. Leave the lengths of 198 and 270 unmarked.

For $m=198,270$ the original unrestricted price is the maximum of the six sums $L_m(r)$ at transformed addresses $r$ modulo 6, divided by the common scale $S$. This follows from $\gcd(24,m)=6$. Let $r_z$ be the unique address with $3(r_z\bmod 2)+(r_z\bmod3)=z$. For fixed regions $x,y$ of the two classes, replace their two unrestricted maxima by the individual sums at $r_x,r_y$. For a vector of total regional weight $V$ this increases the normalized margin by

$$
\frac{\max_r L_{198}(r)-L_{198}(r_x)+\max_r L_{270}(r)-L_{270}(r_y)}{SV}.
$$

Absent or unused classes may be assigned nominal destinations. Round the old margin and the increment down separately after multiplying each by $10^{15}$. Take the best resulting lower bound for each choice of parities.

## Results

The [calculation](verify.py) checks 576 nominal assignments, each with four parity pairs. Of [2,304 lower bounds](replay.txt), 868 are positive, all in blocks of four. This excludes 217 assignments, all with 270 on the small parity. For `0102`, `0112`, `1002` and `1102` respectively the counts are 37, 36, 72 and 72. All 288 assignments with 270 in a large region have negative results using these vectors. A negative lower bound does not certify feasibility.

The next step [changes the weights for the first two keys](../small270F/README.md) and [retains the unrestricted price of 198 for the last two](../small270E/README.md). Together they supersede these 217 exclusions.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
