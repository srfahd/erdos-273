// Diagnostic on fixed 18-tuples. No early-prefix deficit is reused.
#define WIDE
#define CONDITIONAL
#define DOZEN
#define POWERS
#define main sweep
#include "../../branches/verify.cpp"
#undef main

int main(int argc, char **argv) {
  assert(argc == 3);
  loadPowers(argv[1]);
  read();
  readTransfers();
  loadReplacement();
  prepare();
  setGroups(R, 2);
  ifstream f(argv[2]);
  assert(f);
  int n = 0;
  string line;
  while (getline(f, line)) {
    istringstream in(line);
    B v = ~B();
    auto fix = [&](int m) {
      int r;
      assert(in >> r);
      assert(r >= 0 && r < m);
      v &= ~sets(m)[r];
    };
    for (int m : C)
      fix(m);
    fix(180);
    fix(210);
    limits[2] = 0;
    bool closed = walk(v, 2);
    cout << ++n << " " << (closed ? "closed" : "unresolved") << " " << limits[2]
         << endl;
  }
  assert(f.eof() && n == 21);
}
