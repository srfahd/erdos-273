# The two halves and thirds of 180 in Q0 of 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Experiment

Keep the [baseline assumptions of Q0](../q0333T/README.md#scope) including orientation `111` and 270 in region 0. Leave 352 free and omit the physical length at 198, retaining its region. Use the [enlargement lemma](enlargement.md) for a second evaluation of each weight file. The first uses the [original joint bound](../common555D/README.md#joint-bound).

In `99` put 180 outside region 0, including absence. Otherwise fix its binary half $h=0,1$ and the ternary third $t=0,1$ of region 0. The two digits of the filename give $h,t$ in that order. The ninth of 270 is already zero, leaving the two thirds that do not contain this ninth interchangeable. Retain the half and region of 180 in the mixed prices, leaving its third free there.

In the physical calculation add $1/5$ to the compulsory length at 5 on $q\equiv h\bmod2$ and $j\equiv t\bmod3$ in region 0. Cap the length at $4/5$ for the high and pure discount. No additional credit for total lengths greater than one is claimed. In this region 270 changes one ninth and 180 changes three. At least five ninths retain the minimum discount in each binary band. The [ninth comparison](../ninth555T/README.md#compression-and-verification) thus applies.

## Exact results

The [verifier](check.py) evaluates the same mixed price requests, support restrictions and weights twice. It changes only the joint correction for the high and pure bounds. The [fast](fast.txt) and [signed](signed.txt) floors all increase but stay negative in all five cases. The best enlarged fast floor is **−5546898642** in `99`, in units of $10^{-15}$. These weights do not decide whether Q0 is possible. The [combined audit](../expand333T/audit.py) also checks the projections and the normalization.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
(cd ../expand333T && python3 -B audit.py | diff -u audit.txt -)
~~~
