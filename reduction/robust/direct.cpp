#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using i64 = long long;
using w = __int128_t;
constexpr i64 D = 1000000000000000000LL;
constexpr int K = 14;
using law = array<i64, K + 1>;
vector<int> ps;
bool simple(int q) {
  for (int p = 2; p * p <= q; p++)
    if (q % p == 0)
      return false;
  return true;
}
i64 powmod(w a, i64 e, i64 n) {
  w y = 1;
  for (; e; e >>= 1) {
    if (e & 1)
      y = y * a % n;
    a = a * a % n;
  }
  return i64(y);
}
bool cert(i64 n, int q) {
  for (int p : ps) {
    if (p > 97)
      break;
    if (n % p == 0)
      return false;
  }
  if (powmod(2, n - 1, n) != 1)
    return false;
  i64 r = n - 1;
  for (int p : ps) {
    if (r % p)
      continue;
    do {
      r /= p;
    } while (r % p == 0);
    bool ok = false;
    for (int b : ps) {
      if (b > 37)
        break;
      if (powmod(b, (n - 1) / p, n) != 1 && powmod(b, n - 1, n) == 1) {
        ok = true;
        break;
      }
    }
    if (!ok)
      return false;
  }
  assert(r == 1);
  return true;
}
law prob(int r, int q) {
  law f{};
  f[0] = D;
  const int pp[] = {148, 149, 152, 147, 161, 159, 157, 160};
  for (int i = 4; ps[i] < q; i++) {
    int p = ps[i];
    int a = i < 12 ? pp[i - 4] : 20, b = i < 12 ? 100 : 13;
    int e = 0;
    while (r % p == 0)
      r /= p, e++;
    law z{}, h{};
    if (e == 0)
      z[0] = w(D) * (b * p - a) / (b * p);
    i64 m = w(D) * a * (p - 1) / (b * p);
    for (int j = 1; j <= K; j++) {
      m /= p;
      if (j >= e)
        z[j] = m;
    }
    for (int j = 0; j <= K; j++) {
      w x = 0;
      for (int k = 0; k <= j; k++)
        x += w(f[k]) * z[j - k];
      h[j] = x / D;
    }
    f = h;
  }
  assert(r == 1);
  return f;
}
int main(int argc, char **argv) {
  int q = atoi(argv[1]);
  assert(q == 101 || q == 509 || q == 1009);
  assert(simple(q));
  for (int p = 2; p <= q; p++)
    if (simple(p))
      ps.push_back(p);
  int N = q <= 503   ? 150000
          : q <= 997 ? 30000
                     : 15000,
      M = q <= 503 ? 700000 : 50000;
  map<int, pair<w, w>> weights;
  ifstream in("prices");
  int g, den;
  while (in >> g >> den) {
    i64 v[6];
    for (auto &x : v) {
      in >> x;
      x *= 100;
    }
    v[1] = 0;
    v[3] = v[3] * 94 / 100;
    i64 a = max(v[0] + v[2] + v[4], v[1] + v[3] + v[5]),
        b = *max_element(v, v + 6);
    weights[g] = make_pair(w(D) * 8 * (a - b) / (3500LL * den),
                           w(D) * 8 * b / (3500LL * den));
  }
  vector<int> hs;
  vector<i64> X, Y;
  vector<vector<int>> divlist;
  for (int s = 1; s <= M; s++) {
    int v = s;
    for (int p : {2, 3, 5, 7})
      while (v % p == 0)
        v /= p;
    if (v != 1)
      continue;
    hs.push_back(s);
    vector<int> d;
    for (int j = 0; j < hs.size(); j++)
      if (s % hs[j] == 0)
        d.push_back(j);
    divlist.push_back(d);
    auto [x, y] = weights.at(gcd(176400, s));
    X.push_back(x / s);
    Y.push_back(y / s);
  }
  int size = hs.size();
  i64 total = 0, big = 0, good = 0;
  vector<int> A(size), B(size);
  for (int r = 1; r <= N; r++) {
    if (gcd(r, 210) > 1)
      continue;
    int t = r;
    for (int p : ps)
      if (p < q)
        while (t % p == 0)
          t /= p;
    if (t != 1)
      continue;
    ++big;
    auto f = prob(r, q);
    for (int j = 0; j < size; j++) {
      i64 n = 2LL * r * q * hs[j];
      A[j] = (hs[j] % 3 != 0) && cert(n + 1, q);
      B[j] = A[j] + cert(3 * n + 1, q);
      good += B[j];
    }
    map<int, i64> dist;
    for (int j = 0; j < size; j++) {
      int u = 0, v = 0;
      for (int k : divlist[j])
        u += A[k], v += B[k];
      dist[u] += X[j];
      dist[v] += Y[j];
    }
    w h = 0;
    for (int k = 0; k <= K; k++) {
      i64 H = 1 << k;
      w a = 0;
      for (auto [j, x] : dist)
        a += max(0LL, 20 * H * j - 7 * q) * w(x);
      h += (a / (13 * q * H)) * f[k];
    }
    total += h / D;
  }
  printf("%d %lld %lld %lld\n", q, big, good, total);
  fflush(stdout);
}
