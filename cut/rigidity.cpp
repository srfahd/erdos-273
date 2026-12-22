#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 1000000000000000000LL;
constexpr int ps[] = {2,  3,  5,  7,  11, 13,  17,  19,  23,  29,
                      31, 37, 41, 43, 47, 53,  59,  61,  67,  71,
                      73, 79, 83, 89, 97, 101, 103, 107, 109, 113};
constexpr int as[] = {100, 100, 100, 100, 157, 162, 170, 174, 191, 193,
                      194, 212, 214, 234, 244, 268, 251, 260, 268, 268,
                      268, 268, 268, 268, 268, 268, 268, 268, 268, 268};
constexpr int bs[] = {100, 100, 100, 100, 158, 164, 157, 152, 166, 193,
                      194, 228, 246, 257, 260, 265, 200, 203, 240, 240,
                      240, 240, 240, 240, 240, 240, 240, 240, 240, 240};
constexpr I N = 30000000LL;
struct Cell {
  I n, w;
  array<unsigned short, 512> x;
};
vector<Cell> V;
// Enumerate even prefix states. Round probabilities down in U units.
void build(int i, I n, I w) {
  if (i == 30) {
    V.push_back({n, w, {}});
    return;
  }
  I p = ps[i], a = as[i], b = bs[i];
  if (i)
    build(i + 1, n, W(w) * (100 * p - a) / (100 * p));
  for (int e = 1; n <= N / p; e++) {
    n *= p;
    I d = e == 1 ? a : e == 2 ? b : 100;
    w = W(w) * d / (100 * p);
    I t = e == 1 ? b : 100;
    build(i + 1, n, W(w) * (100 * p - t) / (100 * p));
  }
}
constexpr int q = 181;
constexpr int hi[] = {139, 149, 151, 157, 163, 167, 173, 179};
I pw(I a, I b, I m) {
  I v = 1;
  while (b) {
    if (b & 1)
      v = W(v) * a % m;
    a = W(a) * a % m;
    b /= 2;
  }
  return v;
}
// If proven, the order of a modulo m+1 is m by its complete factorization.
bool proven(I m) {
  I p = m + 1;
  for (I i = 2; i <= 80; i++)
    if (p % i == 0)
      return false;
  if (pw(2, m, p) != 1)
    return false;
  for (I a = 2; a <= 10; a++) {
    if (a > 2 && pw(a, m, p) != 1)
      return false;
    bool good = true;
    for (int z : ps)
      if (m % z == 0 && pw(a, m / z, p) == 1)
        good = false;
    for (int z : {127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181})
      if (m % z == 0 && pw(a, m / z, p) == 1)
        good = false;
    if (good)
      return true;
  }
  return false;
}
int main() {
  build(0, 1, U);
  fprintf(stderr, "%zu\n", V.size());
  sort(V.begin(), V.end(), [](auto &a, auto &b) { return a.n < b.n; });
  // High factors 127, 131 and 137 are always present in the comparison.
  // The mask tracks eight optional primes and a second copy of 127.
  for (auto &r : V) {
    if (r.n > 20000)
      break;
    for (int mask = 0; mask < 512; mask++) {
      W v = W(r.n) * q;
      for (int j = 0; j < 8; j++)
        if (mask >> j & 1)
          v *= hi[j];
      if (mask & 256)
        v *= 127 * 127;
      for (int bits = 0; bits < 8; bits++) {
        W z = v;
        if (bits & 1)
          z *= 127;
        if (bits & 2)
          z *= 131;
        if (bits & 4)
          z *= 137;
        if ((bits & 1) && (mask & 256))
          continue;
        if (z <= 9000000000000000000LL && proven(z)) {
          for (int t = 0; t < 512; t++)
            if ((t & mask) == mask)
              r.x[t]++;
        }
      }
    }
  }
  for (int p : ps) {
    size_t i = 0;
    for (auto &r : V) {
      I n = r.n * p;
      if (n > N)
        break;
      while (i < V.size() && V[i].n < n)
        ++i;
      assert(i < V.size() && V[i].n == n);
      for (int j = 0; j < 512; j++) {
        assert(V[i].x[j] + r.x[j] < 65536);
        V[i].x[j] += r.x[j];
      }
    }
  }
  // Actual survivor count in each gcd shell centered on -1.
  constexpr int core[] = {4,  6,  10, 12, 16, 18,  30,  36,  40,
                          60, 28, 42, 70, 72, 112, 126, 180, 210};
  constexpr int phase[] = {0,  1, 1,  6,  2,  3,   5,  9,  27,
                           17, 2, 28, 63, 46, 106, 94, 63, 23};
  int den[5041]{}, num[5041]{};
  for (int y = 0; y < 5040; y++) {
    bool survive = true;
    for (int i = 0; i < 18; i++)
      if (y % core[i] == phase[i])
        survive = false;
    int g = gcd(y + 1, 5040);
    den[g]++;
    num[g] += survive;
  }
  I prob[512];
  for (int t = 0; t < 512; t++) {
    prob[t] = U;
    for (int j = 0; j < 9; j++) {
      I x = j == 8 ? 127 : hi[j], c = j == 8 ? 57 : x == 139 ? 25 : 14;
      I d = min((x - 124) * (x - 124), (x - 126) * (x - 120)) * (100 - c);
      I n = (j == 8 ? 1 : x) * 100;
      assert(n <= d);
      prob[t] = W(prob[t]) * ((t >> j & 1) ? n : d - n) / d;
    }
  }
  // Upper bounds for (1-1/q)^k, then lower bounds for the expected hinge.
  constexpr I unit = 1000000000000000LL;
  vector<I> lower(65536);
  I miss = unit;
  for (int i = 1; i < 65536; i++) {
    miss = (miss * (q - 1) + q - 1) / q;
    lower[i] = max(0LL, unit - 12 * miss);
  }
  I by[5041]{}, total = 0;
  for (auto &r : V) {
    I value = 0;
    for (int j = 0; j < 512; j++)
      if (lower[r.x[j]]) {
        I w = W(r.w) * lower[r.x[j]] / unit;
        value += W(w) * prob[j] / U;
      }
    by[gcd(r.n, 5040LL)] += value;
  }
  for (int g = 1; g <= 5040; g++)
    if (by[g]) {
      assert(den[g]);
      total += W(by[g]) * num[g] / den[g];
    }
  printf("q %d lower %lld / %lld\n", q, total, U);
  assert(total >= 688239307393189LL);
}
