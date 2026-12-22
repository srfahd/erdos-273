#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using i64 = long long;
using big = __int128;
constexpr int BASE[] = {2, 3, 5, 7};
constexpr i64 N = 1000000000, H = 1000000, CUT = 50000000000LL;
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
int mode = 0;
vector<i64> table(i64 r, int q, i64 R, bool block = false) {
  vector<i64> t;
  for (i64 d : ds) {
    if (block && (d % 3 == 0)) {
      t.push_back(0);
      continue;
    }
    i64 z = mode == 1 ? R / q : R / (q - 1);
    if (block && q > 127 && (big)d * r * q > 10000000000LL) {
      z = ((d % 3) * (r % 3) * (q % 3) % 3 == 2 ? R / q / (q - 1)
                                                : R / (q - 1));
      t.push_back(z);
      continue;
    }
    for (i64 h = mode == 2 ? q * q : q; h <= (mode == 1 ? q : 1000000);
         h *= q) {
      big m = (big)d * r * h;
      if (m < 4000000000000000000LL && !possible(i64(m) + 1))
        z -= (mode == 2 ? q * R : R) / h;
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
constexpr int D = 100;
int cap(int p) {
  if (p == 11)
    return 157;
  if (p == 13)
    return 162;
  if (p == 17)
    return 170;
  if (p == 19)
    return 174;
  if (p <= 31)
    return 191;
  if (p <= 41)
    return 212;
  if (p <= 53)
    return 230;
  if (p <= 89)
    return 239;
  if (p <= 127)
    return 230;
  return 200;
}
int other(int p) {
  if (p <= 53)
    return cap(p);
  return D;
}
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
      i64 mass = e == 0 ? (D * p - cap(p)) * (h / p) * D
                 : e == 1
                     ? cap(p) * (r == h ? D : (D * p - other(p)) * (h / r / p))
                 : r == h ? cap(p) * other(p)
                          : cap(p) * other(p) * (p - 1) * (h / r / p);
      for (int j = e; j <= M; j++)
        t[j] += up((big)f[j - e] * mass, h * D * D);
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
void stage(int q, const vector<int> &prev) {
  i64 c = mode == 2 ? other(q) : cap(q);
  i64 hp = q;
  while (hp * q <= 1000000)
    hp *= q;
  i64 R = hp * (q - 1);
  vector<i64> base = table(1, q, R);
  vector<big> sum(ds.size());
  auto f = law(prev);
  for (int j = 0; j < (int)ds.size(); j++) {
    base[j] = c * base[j] * 2 - (c - D) * R * 2;
    sum[j] = max(0LL, base[j]) * (big)f[0];
  }
  vector<Tag> tags;
  for (int p : prev) {
    int a = 0;
    for (i64 r = p; r <= H; r *= p) {
      a++;
      auto tv = table(r, q, R);
      auto f = law(prev, p, a);
      for (int j = 0; j < (int)ds.size(); j++)
        sum[j] += (big)max(0LL, base[j] + 2 * c * tv[j]) * f[1];
      tags.push_back({p, a, r, std::move(tv)});
    }
  }
  // A pair of powers of the same prime has no two-prime contribution.
  for (int i = 0; i < (int)tags.size(); i++)
    for (int l = 0; l < i; l++) {
      auto &x = tags[i], &y = tags[l];
      Moments mom(law(prev, x.p, x.a, y.p, y.a), true);
      vector<i64> h(ds.size());
      if (x.p != y.p)
        h = table(i64(x.power) * i64(y.power), q, R, true);
      for (int j = 0; j < (int)ds.size(); j++)
        sum[j] += mom.eval(base[j], c * (x.t[j] + y.t[j]), c * h[j], 2);
    }
  for (int j = 0; j < (int)ds.size(); j++) {
    assert(sum[j] >= 0);
    costs[gcd(ds[j], 5040LL)] +=
        up(8 * sum[j] * (mode == 2 ? cap(q) : 1),
           (big)70 * ds[j] * R * D * (mode == 2 ? q * D : 1));
  }
}
int main(int argc, char **argv) {
  if (argc != 2)
    return 2;
  bool high = std::atoi(argv[1]);
  for (int i = 2; i * i < (int)isp.size(); i++)
    if (isp[i])
      for (int j = i * i; j < (int)isp.size(); j += i)
        isp[j] = false;
  setup();
  vector<int> prev;
  for (int p = 11; p <= 709; p++)
    if (isp[p]) {
      if ((p > 409) == high) {
        if (p <= 53) {
          mode = 1;
          stage(p, prev);
          mode = 2;
          stage(p, prev);
        } else {
          mode = 0;
          stage(p, prev);
        }
      }
      prev.push_back(p);
    }
  for (auto [b, n] : costs)
    printf("%d %lld\n", b, n);
}
