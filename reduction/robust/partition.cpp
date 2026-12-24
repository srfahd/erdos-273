#include <algorithm>
#include <array>
#include <cassert>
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
constexpr I D = 10000000000000000LL;
constexpr I U = 100000000000000000LL;
I smoothCap;
using Poly = array<I, K + 1>;
struct Law {
  Poly lo, hi;
};
struct Prime {
  int p, a, b;
};
vector<Prime> primes;
vector<I> smooth;
vector<pair<int, int>> steps;
int N, Q;
I narrow(W x) {
  assert(0 <= x && x <= numeric_limits<I>::max());
  return static_cast<I>(x);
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

using ull = unsigned long long;
using u128 = __uint128_t;
static_assert(numeric_limits<ull>::digits == 64);

// Montgomery arithmetic in the odd modulus n with radix 2^64.
// inv*n = -1 modulo 2^64, and r represents the integer 1.
struct Arith {
  ull n, inv, r;
  Arith(ull x) : n(x), inv(1) {
    for (int i = 0; i < 6; i++)
      inv *= 2 - n * inv;
    inv = -inv;
    assert((n & 1) && n < (1ULL << 58) && inv * n + 1 == 0);
    r = (0ULL - n) % n;
  }
  ull mul(ull a, ull b) const {
    u128 p = u128(a) * b;
    ull v = (p + u128(ull(p) * inv) * n) >> 64;
    return v >= n ? v - n : v;
  }
  ull power(ull x, ull e) const {
    ull y = r;
    x = (r * x) % n;
    while (e) {
      if (e & 1)
        y = mul(y, x);
      x = mul(x, x);
      e >>= 1;
    }
    return y;
  }
};

// Accept only numbers with a certificate proving n-1 divides phi(n).
// Every prime factor of n-1 is one of 2,3,5,7,q or a divisor of r.
bool prime(ull n, int q, int r) {
  for (int p : {3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97})
    if (n % p == 0)
      return false;
  Arith a(n);
  if (a.power(2, n - 1) != a.r)
    return false;
  int f[24] = {2, 3, 5, 7, q};
  int k = 5, t = r;
  for (int p = 11; p * p <= t; p += 2)
    if (t % p == 0) {
      f[k++] = p;
      do {
        t /= p;
      } while (t % p == 0);
    }
  if (t > 1)
    f[k++] = t;
  ull rem = n - 1;
  bool tested[38] = {};
  for (int j = 0; j < k; j++) {
    int p = f[j];
    if (rem % p)
      continue;
    do {
      rem /= p;
    } while (rem % p == 0);
    bool ok = false;
    for (int b : {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}) {
      if (a.power(b, (n - 1) / p) == a.r)
        continue;
      if (b != 2 && !tested[b]) {
        if (a.power(b, n - 1) != a.r)
          return false;
        tested[b] = true;
      }
      ok = true;
      break;
    }
    if (!ok)
      return false;
  }
  assert(rem == 1);
  return true;
}

I good = 0, big = 0;
vector<int> X, Y;
vector<I> piA, piB;
I hist[5000];

// For each r supported on 11..q-1, compute the two counts on smooth
// states by divisor summation, then pool equal counts before pricing.
I scan(I r, int t, int first, int q, const Law &z) {
  big++;
  for (int j = 0; j < smooth.size(); j++) {
    ull n = 2 * r * smooth[j] * q;
    X[j] = smooth[j] % 3 != 0 && prime(n + 1, q, r);
    Y[j] = X[j] + prime(3 * n + 1, q, r);
    good += Y[j];
  }
  for (auto [i, j] : steps) {
    X[j] += X[i];
    Y[j] += Y[i];
  }
  int m = 0;
  for (int i = 0; i < smooth.size(); i++) {
    m = max(m, Y[i]);
    assert(m < 5000);
    hist[X[i]] += piA[i];
    hist[Y[i]] += piB[i];
  }
  W ans = 0;
  for (int k = t; k <= K; k++) {
    W u = 0;
    for (int h = max(1, (7 * q) / (20 << k) + 1); h <= m; h++)
      u += W(hist[h]) * ((20LL << k) * h - 7 * q);
    ans += u / (13LL * q << k) * z.lo[k];
  }
  fill_n(hist, m + 1, 0LL);
  I result = narrow(ans / D);
  for (int u = first; u < primes.size() && primes[u].p < q; u++) {
    int p = primes[u].p;
    if (p > N / r)
      break;
    for (I i = p, e = 1; i <= N / r && t + e <= K; i *= p, e++) {
      auto Z = divisible(z, primes[u], e, i, t);
      result += scan(i * r, t + e, u + 1, q, Z);
    }
  }
  return result;
}
struct Row {
  I den;
  array<I, 6> v;
};
map<int, Row> rows;
int main(int argc, char **argv) {
  assert(argc == 5);
  smoothCap = atoll(argv[3]);
  int start = atoi(argv[4]);
  N = atoi(argv[1]);
  Q = atoi(argv[2]);
  assert(101 <= start && start <= Q && Q <= 2000);
  assert(0 < N && N <= 150000 && 0 < smoothCap && smoothCap <= 700000);
  ifstream inp("prices");
  int g, den;
  int wt[6] = {10000, 0, 10000, 9400, 10000, 10000};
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
  int P = Q;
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
  X.resize(smooth.size());
  Y.resize(smooth.size());
  for (I h : smooth) {
    auto &r = rows.at(gcd(h, I(B / 6)));
    I beta = *max_element(r.v.begin(), r.v.end());
    I alpha = max(r.v[0] + r.v[2] + r.v[4], r.v[1] + r.v[3] + r.v[5]);
    piA.push_back(narrow(W(8) * U * (alpha - beta) / (W(35) * h * r.den)));
    piB.push_back(narrow(W(8) * U * beta / (W(35) * h * r.den)));
  }
  Law z{};
  z.lo[0] = D;
  z.hi[0] = D;
  I total = 0;
  for (auto pr : primes)
    if (pr.p > 7 && pr.p <= Q) {
      int q = pr.p;
      if (q >= start) {
        good = big = 0;
        I gain = scan(1, 0, 4, q, z);
        total += gain;
        printf("%d %lld %lld %lld %lld\n", q, big, good, gain, total);
        fflush(stdout);
      }
      z = addprime(z, pr);
    }
}
