#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr int K = 14, B = 1058400;
constexpr I D = 1000000000000000LL;
constexpr I U = 100000000000000000LL;
constexpr I smoothCap = 1000000000000LL;
using Poly = array<I, K + 1>;
struct Law {
  Poly lo, hi;
};
constexpr int M = 24;
struct Costs {
  array<Poly, M> A;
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
// For every valuation count k, bound the mass of all v <= N above,
// and the sum over v producing a prime below, at each smooth divisor.
Costs mass{};
void scan(int v, int k, int first, int q, I lo, I hi) {
  static_assert(numeric_limits<unsigned>::digits == 32);
  int g = 4 * int((31 - __builtin_clz(v)) / 5) + 2 * (v % 3 - 1) + int(isp[v]);
  assert(g >= 0 && g < M);
  mass.A[g][k] += hi;
  for (int j = 0; j < smooth.size() && smooth[j] <= N / v; j++) {
    int i = v * smooth[j];
    if (isp[i])
      F[j].A[g][k] += lo;
  }
  for (int j = first; j < primes.size() && primes[j].p < q; j++) {
    auto [p, a, b] = primes[j];
    if (p > N / v)
      break;
    for (I i = p, t = 1; i <= N / v && k + t <= K; i *= p, t++)
      scan(i * v, k + t, j + 1, q, narrow(W(lo) * a / (b * i)),
           narrow((W(hi) * a + b * i - 1) / (b * i)));
  }
}
int main(int argc, char **argv) {
  assert(argc == 4);
  N = atoi(argv[1]);
  Q = atoi(argv[2]);
  assert(Q <= 2000 && N <= 1000000000 && N > 0 && Q >= 101);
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
      if (q >= 101 && q >= atoi(argv[3])) {
        sieve(q);
        F.assign(smooth.size(), Costs{});

        mass = {};
        scan(1, 0, 4, q, D, D);
        I sum = 0;
        for (int g = 0; g < M; g++)
          for (int k = 0; k <= K; k++)
            if (mass.A[g][k]) {
              for (auto [i, j] : steps)
                F[j].A[g][k] += F[i].A[g][k];
              for (int i = 0; i < smooth.size(); i++)
                if (F[i].A[g][k]) {
                  W num = 0;
                  for (int r = 0; r <= K; r++) {
                    W x =
                        20 * W(F[i].A[g][k]) - ((W(7) * (q - 1) * mass.A[g][k] +
                                                 (1LL << (k + r)) - 1) >>
                                                (k + r));
                    if (x > 0)
                      num += x * z.lo[r];
                  }
                  sum += narrow(4 * (num / D) * (U / D) /
                                (W(35) * smooth[i] * 13 * q));
                }
            }
        total += sum;
        printf("%d %lld %lld %.14f\n", q, sum, total, double(total) / U);
        fflush(stdout);
      }
      z = addprime(z, pr);
    }
}
