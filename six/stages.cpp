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
constexpr i64 N = 1000000000, H = 1000000;
i64 CUT;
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
    if ((q <= 293 && r > 1 && d % 105 == 0) ||
        (block && ((d % 3 == 0) + (d % 5 == 0) + (d % 7 == 0) >= 2))) {
      t.push_back(0);
      continue;
    }
    i64 z = mode == 1 ? R / q : R / (q - 1);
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
// 1, s, s(s-1), and s(s-1)(s-2). The constant A may be negative. We round only
// the common nonnegative weight before summing on the positive range.
struct Moments {
  Law z{}, t{}, u{}, v{};
  Moments(Law f, bool pair) {
    for (int s = M; s >= 1 + int(pair); s--) {
      i64 w = up(f[s], pair ? s * (s - 1) / 2 : s);
      z[s] = z[s + 1] + w;
      t[s] = t[s + 1] + w * s;
      v[s] = v[s + 1] + w * s * (s - 1) * (s - 2);
      u[s] = u[s + 1] + w * s * (s - 1);
    }
  }
  big eval(i64 A, i64 B, i64 C, int lo, i64 W) {
    if (A + M * B + M * (M - 1) * (C + (M - 2) * W) <= 0)
      return 0;
    int s = lo;
    while (A + s * B + s * (s - 1) * (C + (s - 2) * W) <= 0)
      s++;
    return (big)A * z[s] + (big)B * t[s] + (big)C * u[s] + (big)W * v[s];
  }
};
map<int, i64> costs;
void stage(int q, const vector<int> &prev) {
  CUT = q <= 449 ? 50000000000LL : 50000000LL;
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

      Law f = law(prev, x.p, x.a, y.p, y.a);
      auto h = vector<i64>(ds.size());
      if (x.p != y.p)
        h = table(i64(x.power) * i64(y.power), q, R, true);
      // For each possible two-adic order a use a chord between zero
      // and ceil(a/2)*U. mf[a][k] adds the expected amount for a
      // third prime r at depth k, normalized by Pr(T_r=0)*U.
      constexpr int A = 30;
      constexpr int T = 14;
      Law mf[A + 1]{};
      i64 U = mode == 1 ? R / q : R / (q - 1);
      constexpr i64 scale = 10000000000LL;
      if (x.p != y.p) {

        for (int r : prev)
          if (r != x.p && r != y.p) {
            i64 t = power(r), V = 1;
            i64 Mx[A + 1]{};
            for (int k = 1; V < t; k++) {
              V *= r;
              i64 mass =
                  k == 1
                      ? cap(r) * (t == V ? D : (D * r - other(r)) * (t / V / r))
                  : t == V ? cap(r) * other(r)
                           : cap(r) * other(r) * (r - 1) * (t / V / r);
              i64 den = (D * r - cap(r)) * (t / r) * D;
              i64 u = up((big)scale * mass, den);
              i64 accum = 0;
              for (int a = 1; a <= A; a++) {
                if (q <= 449 && a <= T && V <= 10000 &&
                    x.power * y.power * V <= 50000000) {
                  big mod = (big)x.power * y.power * V * (1LL << a);
                  i64 acc = U;
                  for (i64 z = mode == 2 ? q * q : q;
                       z <= (mode == 1 ? q : 1000000); z *= q)
                    if (mod * z < 4000000000000000000LL &&
                        !possible(i64(mod * z) + 1))
                      acc -= (mode == 2 ? q * R : R) / z;
                  accum += acc;
                } else if (a % 2)
                  accum += U;
                Mx[a] += min(accum, ((a + 1) / 2) * U);
                mf[a][k] += up((big)u * Mx[a], U);
              }
            }
          }
      }
      // f[s-k] dominates the probability of the pair at s-k with
      // T_r=0. Thus the chord's high-end mass is at most Z[s].
      // Both endpoints are nonnegative and ordered.
      vector<Moments> reduced, full;
      reduced.emplace_back(f, true);
      full.emplace_back(f, true);
      for (int a = 1; a <= A; a++) {
        Law Z{};
        for (int s = 3; s <= M; s++) {
          big J = 0;
          for (int k = 1; k <= s - 2; k++)
            J += (big)f[s - k] * mf[a][k];
          Z[s] = min(f[s], up(J, (big)scale * (s - 2) * ((a + 1) / 2)));
        }
        Law Y{};
        for (int s = 2; s <= M; s++)
          Y[s] = f[s] - Z[s];
        reduced.emplace_back(Y, true);
        full.emplace_back(Z, true);
      }
      for (int j = 0; j < (int)ds.size(); j++) {
        int a = __builtin_ctzll(ds[j]);
        sum[j] +=
            reduced[a].eval(base[j], c * (x.t[j] + y.t[j]), c * h[j], 2, 0);
        sum[j] += full[a].eval(base[j], c * (x.t[j] + y.t[j]), c * h[j], 2,
                               (c * ((a + 1) / 2) * U + 2) / 3);
      }
    }
  for (int j = 0; j < (int)ds.size(); j++) {
    assert(sum[j] >= 0);
    costs[gcd(ds[j], 5040LL)] +=
        up(8 * sum[j] * (mode == 2 ? cap(q) : 1),
           (big)70 * ds[j] * R * D * (mode == 2 ? q * D : 1));
  }
}
int main(int argc, char **argv) {
  if (argc != 3)
    return 2;
  int lo = atoi(argv[1]), hi = atoi(argv[2]);
  assert(31 <= lo && lo <= hi && hi <= 709);
  for (int i = 2; i * i < (int)isp.size(); i++)
    if (isp[i])
      for (int j = i * i; j < (int)isp.size(); j += i)
        isp[j] = false;
  setup();
  vector<int> prev;
  for (int p = 11; p <= hi; p++)
    if (isp[p]) {
      if (p >= lo) {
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
      i64 z = 0;
      for (auto [b, n] : costs)
        z += n;
      fprintf(stderr, "%d %.12f\n", p, z * 1e-15);
      prev.push_back(p);
    }
  for (auto [b, n] : costs)
    printf("%d %lld\n", b, n);
}
