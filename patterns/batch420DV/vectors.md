# A limitation of the three fixed comparisons

For each of the twelve tags in [the screen](README.md), there is a **single vector of 544 projected addresses** at which all three comparisons have strictly negative gaps, even after imposing every address simultaneously. The same vector within a tag works for `placements`, `p` and `q`. Different tags may use different vectors.

The [data](vectors.json) give the labels $m$ in increasing order and one integer $r_m$ modulo $\gcd(m,144)$ per label, in the same order. These are transformed coordinates in the normalization of the screen. The [replay](replayVectors.py) reconstructs the label set and verifies every address against the initial domains, the 39 support restrictions and the distinct eighths of 112 and 336. It checks the prescribed thirds of 126 and 270 modulo 9. It recovers the joint coordinate of 280, 336, 420 and 462 from the vector and uses it to rebuild the physical coefficients.

For each list the replay reruns the original comparison with the allowed set for **each** label reduced to the one stated address. It uses neither the exported cuts nor any price-loss calculation. Let $G$ denote the resulting exact gap including the singleton credit, and $W>0$ the sum of regional test weights. The replay verifies $G<0$ directly and reports $\lceil 10^{13}G/W\rceil$. Both evaluators give the same [36 ceilings](replayVectors.txt). The largest is $-182599797$ at `3FS0` for list `q`.

Thus further subdivision of these projected address domains alone cannot eliminate any of the twelve tags with these three fixed comparisons. Indeed, the part containing the vector still permits each of its prices, and a larger permitted charge can only decrease the gap. This statement keeps the physical coefficients and remaining bounds fixed. Reoptimizing the comparisons, incorporating other compulsory marks or imposing further necessary conditions may change the result. The vectors assign only the projected addresses used by this price calculation. They do not specify a covering system or establish feasibility of the underlying constraints.

## Reproduction

The optional [search](findVectors.py) chooses a joint coordinate minimizing the largest of the three exported base-plus-joint scores. It then minimizes, at each label, the sum of the three exact price losses divided by their respective total test weights. Ties are resolved by the least address. This is just a way to produce candidates. The replay independently tests their signs.

With the same inputs and evaluators used for the screen, run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu replayVectors.py "$NOTE25" "$UPDATE" "--$mode" | diff -u replayVectors.txt -
done
python3 -B findVectors.py "$NOTE25" "$UPDATE" --signed | cmp vectors.json -
~~~
