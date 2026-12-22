#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using i64 = long long;
constexpr int W = 3 * 5 * 7 * 11 * 13;
int main() {
  constexpr i64 cap = 10000000000000LL;
  vector<i64> ns{2};
  for (int p : {2, 3, 5, 7, 11, 13}) {
    int l = ns.size();
    for (int i = 0; i < l; i++)
      for (i64 x = ns[i]; x <= cap / p;) {
        x *= p;
        ns.push_back(x);
      }
  }
  sort(ns.begin(), ns.end());
  int n = ns.size();
  vector<pair<int, int>> steps;
  vector<int> b(n), tmp(n), ri(n);
  for (int p : {2, 3, 5, 7, 11, 13})
    for (int i = 0; i < n; i++)
      if (ns[i] % (2 * p) == 0)
        steps.emplace_back(i, lower_bound(ns.begin(), ns.end(), ns[i] / p) -
                                  ns.begin());
  for (int i = 0; i < n; i++)
    ri[i] = ns[i] % W;
  int good[W];
  for (int i = 0; i < W; i++)
    good[i] = (gcd(i + 1, W) == 1);
  for (int r = 1; r < W; r++)
    if (gcd(r, W) == 1) {
      for (int i = 0; i < n; i++)
        tmp[i] = good[ri[i] * r % W];
      for (auto [i, j] : steps)
        tmp[i] += tmp[j];
      for (int i = 0; i < n; i++)
        b[i] = max(b[i], tmp[i]);
    }
  for (int i = 0; i < n; i++)
    printf("%lld %d\n", ns[i], b[i]);
}
