# Reoptimizing seven leaves without assignment bounds

Retain the [original tree](../halves339/cert.json.gz) and its hypotheses on the low labels. In each leaf discard all assignment terms (type `W`). Keeping every other multiplier unchanged works for 31 of the 38 leaves. For the other seven, [replacement.json.gz](replacement.json.gz) supplies a list of pairs. Each pair consists of the original path and the complete replacement list of multipliers. The path gives the half of 40 and the assigned regions of the other indicated labels. Each path is unchanged. No new branch or placement restriction is needed.

The new certificates use only the ordinary test weights and the first, mixed and increment differences derived in the [reconstruction](README.md). Together the seven lists have 638 regional tests. Their smallest normalized deficit, multiplied by $10^{15}$ and rounded down, is 3559258371. The conclusion still assumes the high cell bounds and their single error budget.

## Reproducing the search

The [optional optimizer](reoptimize.py) uses the [half solver](../halves339/search.py) with assignment cuts disabled both at initialization and during refinement. It includes the ordinary tests of the original leaf and the earlier solver's initial tests. The solver can read auxiliary files for choosing orders even though the exported certificates contain no assignment terms. Its floating-point objective and its choice of multipliers play no part in the verification.

With the [search dependencies](../even339/README.md#replay) installed, including the integer accelerator, run the following in this directory.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu reoptimize.py "$NOTE25" /tmp/replacements.json.gz
~~~

Regeneration may depend on the machine or the LP solver. Verification uses only the stored integer multipliers.

## Cross-check with the earlier verifier

The optional [cross-check](cross.py) reads both certificates, discards every earlier assignment term, replaces each of the seven leaves exactly once and uses the [earlier verifier](../halves339/check.py) on the resulting tree. This run uses the archive's pricing code, unlike the independent reconstruction. With NOTE25 prepared as for the original verification, run

~~~sh
python3 -Bu cross.py "$NOTE25" --fast
~~~

Compare [cross.txt](cross.txt). Removing the fast option uses the Python integer prices. The 38 leaves use 3969 regional tests in total.
