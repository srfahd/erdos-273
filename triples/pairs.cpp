#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <limits>
#include <map>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using i64 = long long;
using big = __int128;
constexpr int BASE[] = {2, 3, 5, 7};
constexpr i64 N = 1000000000, H = 1000000, CUT = 1000000000000LL;
constexpr i64 S = 1000000000000000LL;

vector<i64> ds;
vector<pair<int, int>> steps;
void setup() {
  ds = {2};
  for (int p : BASE) {
    int n = ds.size();
    for (int j = 0; j < n; j++) {
      i64 d = ds[j];
      while (d <= N / p) {
        d *= p;
        ds.push_back(d);
      }
    }
  }
  sort(ds.begin(), ds.end());
  map<i64, int> ix;
  for (int j = 0; j < (int)ds.size(); j++)
    ix[ds[j]] = j;
  for (int p : BASE)
    for (int j = 0; j < (int)ds.size(); j++)
      if (ds[j] % (2 * p) == 0)
        steps.emplace_back(j, ix.at(ds[j] / p));
}
vector<bool> isp(50000002, true);
bool possible(i64 x) {
  if (x < (i64)isp.size())
    return isp[x];
  for (int p : {3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97})
    if (x % p == 0)
      return false;
  if (x > CUT)
    return true;
  i64 r = 1, t = 2;
  for (i64 b = x - 1; b; b >>= 1) {
    if (b & 1)
      r = (big)r * t % x;
    t = (big)t * t % x;
  }
  return r == 1;
}
i64 power(int p) {
  i64 v = p;
  while (v <= H / p)
    v *= p;
  return v;
}
i64 up(big x, big y) {
  assert(x >= 0 && y > 0);
  big z = (x + y - 1) / y;
  assert(z <= numeric_limits<i64>::max());
  return i64(z);
}
// R times the weight, summed over all even divisors of each small part.
vector<i64> table(i64 r, int q, i64 R) {
  vector<i64> t;
  for (i64 d : ds) {
    i64 z = R / (q - 1);
    for (i64 h = q; h <= H; h *= q) {
      big m = (big)d * r * h;
      if (m < 4000000000000000000LL && !possible(i64(m) + 1))
        z -= R / h;
    }
    t.push_back(z);
  }
  for (auto [j, k] : steps)
    t[j] += t[k];
  return t;
}
constexpr int M = 24;
struct Tag {
  int p, a;
  i64 power;
  vector<i64> t;
};
using Law = array<i64, M + 2>;
// Upper bounds in S units for the count of active tags, jointly
// with presence of up to two prescribed tags. Missing indices are 0.
Law law(const vector<int> &prev, int x = 0, int a = 0, int y = 0, int b = 0) {
  Law f{};
  f[0] = S;
  for (int p : prev) {
    Law t{};
    int lo = max(x == p ? a : 0, y == p ? b : 0);
    i64 h = power(p);
    for (i64 r = 1, e = 0; r <= h; r *= p, e++) {
      if (e < lo)
        continue;
      i64 mass = e == 0   ? (p - 2) * (h / p)
                 : r == h ? 2
                          : 2 * (p - 1) * (h / r / p);
      for (int j = e; j <= M; j++)
        t[j] += up((big)f[j - e] * mass, h);
    }
    f = t;
  }
  return f;
}
// Suffix sums of the same (upward rounded) coefficient against
// 1, s and s(s-1). The constant A may be negative. We round only
// the common nonnegative weight before summing on the positive range.
struct Moments {
  Law z{}, t{}, u{};
  Moments(Law f, bool pair) {
    for (int s = M; s >= 1 + int(pair); s--) {
      i64 w = up(f[s], pair ? s * (s - 1) / 2 : s);
      z[s] = z[s + 1] + w;
      t[s] = t[s + 1] + w * s;
      u[s] = u[s + 1] + w * s * (s - 1);
    }
  }
  big eval(i64 A, i64 B, i64 C, int lo) {
    if (A + M * B + M * (M - 1) * C <= 0)
      return 0;
    int s = lo;
    while (A + s * B + s * (s - 1) * C <= 0)
      s++;
    return (big)A * z[s] + (big)B * t[s] + (big)C * u[s];
  }
};
map<int, i64> costs;
void stage(int q, const vector<int> &prev, bool loaded) {
  i64 R = power(q) * (q - 1);
  vector<i64> base = table(1, q, R);
  vector<big> sum(ds.size());
  vector<int> v2;
  for (i64 d : ds)
    v2.push_back(__builtin_ctzll(d));
  auto f = law(prev);
  for (int j = 0; j < (int)ds.size(); j++) {
    base[j] = 2 * base[j] - R;
    sum[j] = max(0LL, base[j]) * (big)f[0];
  }
  // Extra load can be present only with at least two active tags.
  i64 extra = loaded ? max(2 * (R / q), up(2 * R, 40)) : 0;
  bool pairs = q <= 151;
  vector<Tag> tags;
  for (int p : prev) {
    int a = 0;
    for (i64 r = p; r <= H; r *= p) {
      a++;
      auto tv = table(r, q, R);
      auto f = law(prev, p, a);
      Moments mom(f, false);
      for (int j = 0; j < (int)ds.size(); j++) {
        if (pairs)
          sum[j] += (big)max(0LL, base[j] + 2 * tv[j]) * f[1];
        else
          sum[j] += mom.eval(base[j] + extra, 2 * tv[j],
                             (v2[j] + 1) / 2 * (R / (q - 1)), 2) +
                    (big)max(0LL, base[j] + 2 * tv[j]) * f[1];
      }
      tags.push_back({p, a, r, std::move(tv)});
    }
  }
  // A pair of powers of the same prime has no two-prime contribution.
  if (pairs)
    for (int i = 0; i < (int)tags.size(); i++)
      for (int l = 0; l < i; l++) {
        auto &x = tags[i], &y = tags[l];
        Moments mom(law(prev, x.p, x.a, y.p, y.a), true);
        i64 h[32] = {};
        if (x.p != y.p)
          for (int a = 1; a < 32; a++) {
            i64 w = R / (q - 1);
            for (i64 v = q; v <= H; v *= q) {
              big m = (big)(1LL << a) * x.power * y.power * v;
              if (m < 4000000000000000000LL && !possible(i64(m) + 1))
                w -= R / v;
            }
            h[a] = h[a - 1] + w;
          }
        for (int j = 0; j < (int)ds.size(); j++)
          sum[j] += mom.eval(base[j] + extra, x.t[j] + y.t[j], h[v2[j]], 2);
      }
  for (int j = 0; j < (int)ds.size(); j++) {
    assert(sum[j] >= 0);
    costs[gcd(ds[j], 5040LL)] += up(8 * sum[j], (big)35 * ds[j] * R);
  }
}
int main(int argc, char **argv) {
  if (argc != 2 || (string(argv[1]) != "count" && string(argv[1]) != "load"))
    return 2;
  bool loaded = string(argv[1]) == "load";
  for (int i = 2; i * i < (int)isp.size(); i++)
    if (isp[i])
      for (int j = i * i; j < (int)isp.size(); j += i)
        isp[j] = false;
  setup();
  vector<int> prev;
  for (int p = 11; p <= 503; p++)
    if (isp[p]) {
      stage(p, prev, loaded);
      prev.push_back(p);
    }
  for (auto [b, n] : costs)
    printf("%d %lld\n", b, n);
}
