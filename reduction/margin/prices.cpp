// Price table of reduction/rows/table.py for an arbitrary placement.
// Input, one placement per line: 16 core residues, then "m r" pairs for
// base classes (m divides 5040) and anchors (r modulo gcd(m, 5040), extra
// digit zero). Output: 135 lines "index shell c0 ... c5", then a blank line.
// With the argument 12 the rows are residues modulo 12 and the table is the
// one of reduction/twelve/prices.py, with 108 shells.
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
constexpr int B = 1058400, Q = 5040;
constexpr int core[16] = {4,  6,  10, 12, 16, 18, 30,  36,
                          40, 60, 28, 42, 70, 72, 112, 126};
// (prime, place value, full power) in the order of table.py.
constexpr int steps[10][3] = {{2, 2, 32}, {2, 4, 32}, {2, 8, 32}, {3, 3, 27},
                              {5, 1, 25}, {7, 1, 49}, {2, 16, 32}, {3, 9, 27},
                              {5, 5, 25}, {7, 7, 49}};
int main(int argc, char **argv) {
  const int rows = argc > 1 ? atoi(argv[1]) : 6;
  assert(rows == 6 || rows == 12);
  vector<int> index(B);
  vector<long long> shell(176401, 0);
  for (int x = 0; x < B; x++) {
    index[x] = gcd(x / (rows / 3), 48 / (rows / 2)) * gcd(x / 3, 9) *
               gcd(x, 25) * gcd(x, 49);
    shell[index[x]]++;
  }
  string line;
  while (getline(cin, line)) {
    istringstream in(line);
    vector<char> alive(B, 1);
    for (int m : core) {
      int r;
      in >> r;
      assert(in && 0 <= r && r < m);
      for (int x = r; x < B; x += m)
        alive[x] = 0;
    }
    int m, r;
    while (in >> m >> r) {
      int g = gcd(m, Q);
      assert(0 <= r && r < g);
      if (g == m) {
        for (int x = r; x < B; x += m)
          alive[x] = 0;
        continue;
      }
      int p = m / g, b = 1;
      assert(p == 2 || p == 3 || p == 5 || p == 7);
      while (Q % (b * p) == 0)
        b *= p;
      for (int x = r; x < B; x += g)
        if (x / b % p == 0)
          alive[x] = 0;
    }
    for (auto &s : steps) {
      int p = s[0], place = s[1], full = s[2], stride = 0;
      // Twelve rows also hold the binary digit of place value 2.
      if (rows == 12 && p == 2 && place == 2)
        continue;
      while (stride % full != place)
        stride += B / full;
      for (int x = 0; x < B; x++) {
        if (x / place % p)
          continue;
        int count = 0;
        for (int k = 0; k < p; k++)
          count += alive[(x + (long long)k * stride) % B];
        for (int k = 0; k < p; k++)
          alive[(x + (long long)k * stride) % B] = k < count;
      }
    }
    vector<long long> cnt(176401 * rows, 0);
    for (int x = 0; x < B; x++)
      cnt[index[x] * rows + x % rows] += alive[x];
    for (int e = 1; e <= 176400; e++)
      if (shell[e]) {
        printf("%d %lld", e, shell[e]);
        for (int j = 0; j < rows; j++)
          printf(" %lld", cnt[e * rows + j]);
        puts("");
      }
    puts("");
    fflush(stdout);
  }
}
