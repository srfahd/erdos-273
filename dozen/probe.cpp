// Fixed 18 phases from branches/probe97.py. Compare whole forest minima.
#define DOZEN
#define DOZEN_PROBE
#include "../branches/verify.cpp"

int main() {
  read();
  readTransfers();
  loadReplacement();
  prepare();
  setGroups(R, 2);
  constexpr int where[R] = {0,  1,  1, 6,  2,  3,  5,   2,
                            17, 47, 1, 21, 23, 14, 101, 81};
  B v = ~B();
  for (int i = 0; i < R; i++)
    v &= ~sets(C[i])[where[i]];
  walk(v & ~sets(180)[15] & ~sets(210)[53], 2);
}
