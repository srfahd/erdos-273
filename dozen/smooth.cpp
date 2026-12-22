#include <algorithm>
#include <cassert>
#include <cstdio>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using i64 = long long;
using w128 = __int128;
constexpr int W = 3 * 5 * 7 * 11 * 13;
constexpr i64 S = 1000000000000000000LL;
constexpr i64 limit = 1000000000000LL;

int main() {
  vector<i64> ns{2};
  for (int p : {2, 3, 5, 7, 11, 13}) {
    int m = ns.size();
    for (int i = 0; i < m; i++)
      for (i64 x = ns[i]; x <= limit / p;) {
        x *= p;
        ns.push_back(x);
      }
  }
  sort(ns.begin(), ns.end());
  int n = ns.size();
  assert(n == 100907);
  vector<pair<int, int>> steps;
  vector<int> ri(n);
  vector<i64> w(n);
  for (int p : {2, 3, 5, 7, 11, 13})
    for (int i = 0; i < n; ++i)
      if (ns[i] % (2 * p) == 0) {
        auto it = lower_bound(ns.begin(), ns.end(), ns[i] / p);
        assert(it != ns.end() && *it == ns[i] / p);
        steps.emplace_back(i, it - ns.begin());
      }
  // Point probabilities for the split multipliers at 11 and 13.
  for (int i = 0; i < n; ++i) {
    ri[i] = ns[i] % W;
    w128 a = S, b = ns[i];
    for (int p : {2, 3, 5, 7, 11, 13}) {
      if (p <= 7) {
        a *= p - 1;
        b *= p;
      } else {
        int c = p == 11 ? 157 : 162, d = p == 11 ? 158 : 164;
        a *= ns[i] % p         ? 100 * (100 * p - c)
             : ns[i] % (p * p) ? c * (100 * p - d)
                               : c * d * (p - 1);
        b *= 10000 * p;
      }
    }
    assert(a > 0 && b > 0 && (a + b - 1) / b <= S);
    w[i] = (a + b - 1) / b;
  }
  vector<int> counts(n, 1);
  for (auto [i, k] : steps)
    counts[i] += counts[k];
  int M = *max_element(counts.begin(), counts.end());
  assert(M == 3600);
  vector<i64> phi(M + 2);
  vector<unsigned short> tmp(n);
  int good[W], idx[W];
  for (int i = 0; i < W; i++)
    good[i] = gcd(i + 1, W) == 1;
  for (int r = 1; r < W; r++) {
    if (gcd(r, W) != 1)
      continue;
    for (int j = 0; j < W; j++)
      idx[j] = good[r * j % W];
    for (int i = 0; i < n; i++)
      tmp[i] = idx[ri[i]];
    for (auto [i, k] : steps)
      tmp[i] += tmp[k];
    vector<i64> mass(M + 1);
    for (int i = 0; i < n; i++)
      mass[tmp[i]] += w[i];
    i64 a = 0, b = 0;
    for (int i = M; i >= 0; --i) {
      phi[i] = max(phi[i], b);
      a += mass[i];
      b += a;
    }
  }
  // Decompose the interpolated upper curve into positive parts.
  for (int i = 1; i <= M; i++) {
    i64 weight = phi[i - 1] + phi[i + 1] - 2 * phi[i];
    assert(weight >= 0);
    if (weight > 0)
      printf("%d %lld\n", i, weight);
  }
}
