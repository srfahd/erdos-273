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
  v &= ~sets(180)[155] & ~sets(210)[3] & ~sets(240)[14] & ~sets(280)[13];
  depth = 2;
  const auto &X = sets(6);
  B a = v & X[2], b = v & X[3], c = v & X[4], d = v & X[5];
  vector<Layer> layers = {
      {41, a},         {47, cut(a, 7)}, {6, a & ~sets(16)[6]}, {29, b},
      {68, cut(b, 7)}, {17, c},         {83, cut(c, 7)},       {100, d}};
  auto bill = test(v, baseline(v), layers, 3);
  cout << "eight layers " << bill << endl;
  assert(bill < 0);
}
