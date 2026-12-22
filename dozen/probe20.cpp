// Test one 20-class extension through 109. Compare whole forest minima.
#define DOZEN
#define DOZEN_PROBE
#include "../branches/verify.cpp"

int main() {
  read();
  readTransfers();
  loadReplacement();
  prepare();
  for (int m : {240, 280}) {
    auto it = find(rest[R].begin(), rest[R].end(), m);
    assert(it != rest[R].end());
    rest[R].erase(it);
  }
  setGroups(R, 2);
  constexpr int where[R] = {0,  1,  1, 6,  2,  5,  15, 10,
                            17, 27, 1, 35, 23, 22, 10, 11};
  B v = ~B();
  for (int i = 0; i < R; i++)
    v &= ~sets(C[i])[where[i]];
  walk(v & ~sets(180)[155] & ~sets(210)[3] & ~sets(240)[14] & ~sets(280)[13],
       2);
}
