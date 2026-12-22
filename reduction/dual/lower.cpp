#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr int K = 14, B = 1058400;
constexpr I D = 10000000000000000LL;
constexpr I U = 100000000000000000LL;
constexpr I smoothCap = 1000000000000LL;
using Poly = array<I, K + 1>;
struct Law {
  Poly lo, hi;
};
struct Costs {
  Poly A, Z;
};
struct Prime {
  int p, a, b;
};
vector<Prime> primes;
vector<I> smooth;
vector<pair<int, int>> steps;
int N, Q;
vector<bool> isp;
vector<Costs> F;
I narrow(W x) {
  assert(0 <= x && x <= numeric_limits<I>::max());
  return static_cast<I>(x);
}
int inv(int n, int m) {
  if (n == 1)
    return 1;
  return (1 + I(m) * (n - inv(m % n, n))) / n;
}
int inverse(int x, int p) {
  int y = inv(x % p, p);
  assert(I(y) * x % p == 1);
  return y;
}
// isp[i] records primality of 2*i*q+1 for 1<=i<=N.
void sieve(int q) {
  isp.assign(N + 1, true);
  for (auto pr : primes) {
    I p = pr.p;
    if (p * p > 2LL * N * q + 1)
      break;
    if (p == 2 || p == q)
      continue;
    int x = p - inverse(2 * q, p);
    if (2LL * q * x + 1 == p)
      x += p;
    for (int i = x; i <= N; i += p)
      isp[i] = false;
  }
}
// Insert the unrestricted generating function at p.
Law addprime(const Law &z, Prime pr) {
  Law u{};
  auto [p, a, b] = pr;
  for (int k = 0; k <= K; k++) {
    u.lo[k] = narrow(((b * p - a) * W(z.lo[k]) +
                      (k ? (a - b) * W(z.lo[k - 1]) + b * W(u.lo[k - 1]) : 0)) /
                     (b * p));
    u.hi[k] = narrow(((b * p - a) * W(z.hi[k]) +
                      (k ? (a - b) * W(z.hi[k - 1]) + b * W(u.hi[k - 1]) : 0) +
                      b * p - 1) /
                     (b * p));
  }
  return u;
}
// Replace the unrestricted factor at p with its tail from exponent e.
// Higher and lower approximations switch roles in the subtracted term.
Law divisible(const Law &z, Prime pr, int e, int pe, int terms) {
  auto [p, a, b] = pr;
  Law u{};
  for (int k = terms + e; k <= K; k++) {
    W x = (a * W(p - 1) * z.lo[k - e]) / pe - (a - b) * W(u.hi[k - 1]);
    W y = (a * W(p - 1) * z.hi[k - e] + pe - 1) / pe - (a - b) * W(u.lo[k - 1]);
    assert(y >= 0);
    u.lo[k] = narrow(max(W(0), x) / (b * p - a));
    u.hi[k] = narrow((y + b * p - a - 1) / (b * p - a));
  }
  return u;
}
I good = 0, big = 0;
// Group candidate cofactors by the part r supported on primes 11..q-1.
void scan(int r, int t, int first, int q, const Law &z) {
  big++;
  for (int j = 0; j < smooth.size() && smooth[j] <= N / r; j++) {
    int i = r * smooth[j];
    bool a = i % 3 != 0 && isp[i], b = i <= N / 3 && isp[3 * i];
    if (a || b) {
      good++;
      for (int k = t; k <= K; k++) {
        if (a)
          F[j].A[k] += z.lo[k];
        F[j].Z[k] += (a + b) * z.lo[k];
      }
    }
  }
  for (int u = first; u < primes.size() && primes[u].p < q; u++) {
    int p = primes[u].p;
    if (p > N / r)
      break;
    for (I i = p, e = 1; i <= N / r && t + e <= K; i *= p, e++) {
      auto Z = divisible(z, primes[u], e, i, t);
      scan(i * r, t + e, u + 1, q, Z);
    }
  }
}
struct Row {
  I den;
  array<I, 6> v;
};
map<int, Row> rows;
int main(int argc, char **argv) {
  assert(argc == 3);
  N = atoi(argv[1]);
  Q = atoi(argv[2]);
  assert(Q <= 2000 && N <= 1000000000 && N > 0 && Q >= 101);
  ifstream inp("prices");
  int g, den;
  int wt[6] = {10000, 0, 8700, 9784, 9570, 8708};
  assert(inp);
  while (inp >> g >> den) {
    auto &r = rows[g];
    r.den = I(den) * 10000;
    for (int j = 0; j < 6; j++) {
      int t;
      inp >> t;
      assert(inp && t >= 0 && 6 * t <= den);
      r.v[j] = I(t) * wt[j];
    }
  }
  assert(rows.size() == 135);
  int P = max(Q, 1 + int(sqrt(2LL * N * Q + 1)));
  vector<bool> ok(P + 1, true);
  for (int i = 2; i <= P; i++)
    if (ok[i]) {
      for (I j = I(i) * i; j <= P; j += i)
        ok[j] = false;
      int a = 100, b = 100;
      if (i > 7 && i <= 37)
        a = map<int, int>{{11, 148}, {13, 149}, {17, 152}, {19, 147},
                          {23, 161}, {29, 159}, {31, 157}, {37, 160}}
                .at(i);
      if (i > 37)
        a = 20, b = 13;
      primes.push_back({i, a, b});
    }
  assert(I(P) * P >= 2LL * N * Q + 1);
  smooth.push_back(1);
  for (int p : {2, 3, 5, 7}) {
    int L = smooth.size();
    for (int j = 0; j < L; j++)
      for (I h = smooth[j] * p; h <= smoothCap; h *= p)
        smooth.push_back(h);
  }
  sort(smooth.begin(), smooth.end());
  for (int p : {2, 3, 5, 7}) {
    int j = 0;
    for (int i = 0; i < smooth.size() && smooth[i] * p <= smoothCap; i++) {
      while (smooth[j] < smooth[i] * p)
        ++j;
      assert(smooth[j] == smooth[i] * p);
      steps.emplace_back(i, j);
    }
  }
  Law z{};
  z.lo[0] = D;
  z.hi[0] = D;
  I total = 0;
  for (auto pr : primes)
    if (pr.p > 7 && pr.p <= Q) {
      int q = pr.p;
      if (q >= 101) {
        sieve(q);
        F.assign(smooth.size(), Costs{});
        good = big = 0;
        scan(1, 0, 4, q, z);
        for (auto [i, j] : steps)
          for (int k = 0; k <= K; k++) {
            F[j].A[k] += F[i].A[k];
            F[j].Z[k] += F[i].Z[k];
          }
        array<I, 6> v{};
        for (int i = 0; i < smooth.size(); i++) {
          auto &r = rows.at(gcd(smooth[i], I(B / 6)));
          W A = 0, Z = 0;
          for (int k = 0; k <= K; k++) {
            A += max(W(0), 20 * W(F[i].A[k]) - 7 * q * W(z.hi[k]));
            Z += max(W(0), 20 * W(F[i].Z[k]) - 7 * q * W(z.hi[k]));
          }
          // P(smooth[i]) = 8/(35*smooth[i]).
          for (int j = 0; j < 6; j++) {
            I m = r.v[(j + 2) % 6] + r.v[(j + 4) % 6];
            v[j] += narrow((8 * (U / D) * (m * A + r.v[j] * Z)) /
                           (W(13) * 35 * q * r.den * smooth[i]));
          }
        }
        int best = max_element(v.begin(), v.end()) - v.begin();
        total += v[best];
        printf("%d %lld %lld %d %lld %lld %.12f\n", q, big, good, best, v[best],
               total, double(total) / U);
        fflush(stdout);
      }
      z = addprime(z, pr);
    }
  if (N == 100000000 && Q == 997)
    assert(total == 549324980908840LL);
}
