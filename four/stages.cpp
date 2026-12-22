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
constexpr i64 N = 1000000000, H = 1000000, CUT = 500000000000LL;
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

using word = unsigned long long;
struct Filter {
  int p, n;
  vector<word> w;
  Filter(int p) : p(p), n((ds.size() + 63) / 64), w(p * n, ~word(0)) {
    vector<int> inv(p, 0);
    inv[1] = p - 1;
    for (int i = 2; i < p; i++)
      inv[i] = (p - i64(p / i) * inv[p % i] % p) % p;
    for (int i = 1; i < p; i++)
      assert((1 + i64(i) * inv[i]) % p == 0);
    for (int i = 0; i < ds.size(); i++)
      if (ds[i] % p)
        w[inv[ds[i] % p] * n + i / 64] ^= word(1) << (i % 64);
  }
};
vector<Filter> filters;
vector<i64> blocktable(i64 r, int q, i64 R) {
  i64 b = r * q;
  assert(2 * b > 503);
  vector<word> ok((ds.size() + 63) / 64, ~word(0));
  for (auto &f : filters) {
    auto w = f.w.data() + (b % f.p) * f.n;
    for (int i = 0; i < f.n; i++)
      ok[i] &= w[i];
  }
  vector<i64> t(ds.size());
  i64 limit = q < 127 ? 500000000000LL : q < 233 ? 10000000000LL : 49999999LL;
  for (int j = 0; j < ds.size(); j++) {
    if (ds[j] % 15 == 0)
      continue;
    t[j] = R / q / (q - 1);
    if (((ok[j / 64] >> (j % 64)) & 1) &&
        (ds[j] > limit / b || possible(ds[j] * b + 1)))
      t[j] += R / q;
  }
  for (auto [j, k] : steps)
    t[j] += t[k];
  return t;
}
vector<i64> table(i64 r, int q, i64 R, bool block = false) {
  if (block && q >= 59)
    return blocktable(r, q, R);
  vector<i64> t;
  for (i64 d : ds) {
    if (block && d % 15 == 0) {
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
  if (p == 23)
    return 191;
  if (p == 29)
    return 193;
  if (p == 31)
    return 194;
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
  if (p == 11)
    return 158;
  if (p == 13)
    return 164;
  if (p == 17)
    return 157;
  if (p == 19)
    return 152;
  if (p == 23)
    return 166;
  if (p == 29)
    return 193;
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
  i64 cutoff = q <= 929 ? H : 10000;
  vector<Tag> tags;
  for (int p : prev) {
    int a = 0;
    for (i64 r = p; r <= cutoff; r *= p) {
      a++;
      auto tv = table(r, q, R);
      auto f = law(prev, p, a);
      for (int j = 0; j < (int)ds.size(); j++)
        sum[j] += (big)max(0LL, base[j] + 2 * c * tv[j]) * f[1];
      tags.push_back({p, a, r, std::move(tv)});
    }
  }

  // Pairs touching at least one coarsened tag.
  Law coarse{};
  for (int p : prev) {
    int e = 0;
    for (i64 r = p; r <= H; r *= p) {
      ++e;
      if (r <= cutoff)
        continue;
      auto z = law(prev, p, e);
      for (int s = 2; s <= M; s++)
        coarse[s] += z[s] * (s - 1);
    }
  }
  Moments high(coarse, true);
  vector<i64> maxall(ds.size()), maxpair(ds.size());
  for (int j = 0; j < ds.size(); j++) {
    auto d = ds[j];
    if (d % 3 == 0 || __builtin_ctzll(d) % 2) {
      maxall[j] = mode == 1 ? R / q : R / (q - 1);
      if (d % 15)
        maxpair[j] = maxall[j];
    }
  }
  for (auto [j, k] : steps) {
    maxall[j] += maxall[k];
    maxpair[j] += maxpair[k];
  }
  for (int j = 0; j < ds.size(); j++)
    sum[j] += high.eval(base[j], 2 * c * maxall[j], c * maxpair[j], 2);

  auto product = [](const Law &a, const Law &b) {
    Law f{};
    for (int r = 0; r <= M; r++) {
      big z = 0;
      for (int j = 0; j <= r; j++)
        z += big(a[j]) * b[r - j];
      f[r] = up(z, S);
    }
    return f;
  };
  map<int, Law> prefix, suffix, atoms;
  Law unit{};
  unit[0] = S;
  Law z = unit;
  for (int p : prev) {
    prefix[p] = z;
    atoms[p] = law(vector<int>{p});
    z = product(z, atoms[p]);
  }
  z = unit;
  for (int i = prev.size() - 1; i >= 0; i--) {
    int p = prev[i];
    suffix[p] = z;
    z = product(atoms[p], z);
  }
  for (int i = 0; i < tags.size(); i++) {
    auto &x = tags[i];
    Law pre = product(prefix[x.p], law(vector<int>{x.p}, x.p, x.a));
    // The rolling prefix excludes y, and includes the imposed tag of x.
    int last = x.p;
    for (int l = i + 1; l < tags.size(); l++) {
      auto &y = tags[l];
      if (y.p != last && last != x.p)
        pre = product(pre, atoms[last]);
      last = y.p;
      auto mid = law(vector<int>{y.p}, y.p, y.a);
      if (y.p == x.p)
        mid = product(prefix[y.p], mid);
      else
        mid = product(pre, mid);
      Moments mom(product(mid, suffix[y.p]), true);
      vector<i64> h(ds.size());
      if (x.p != y.p)
        h = table(i64(x.power) * i64(y.power), q, R, true);
      for (int j = 0; j < (int)ds.size(); j++)
        sum[j] += mom.eval(base[j], c * (x.t[j] + y.t[j]), c * h[j], 2);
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
  assert(31 <= lo && lo <= hi && hi <= 1301);
  for (int i = 2; i * i < (int)isp.size(); i++)
    if (isp[i])
      for (int j = i * i; j < (int)isp.size(); j += i)
        isp[j] = false;
  setup();
  for (int p = 3; p <= 503; p++)
    if (isp[p])
      filters.emplace_back(p);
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
      if (p >= lo) {
        printf("%d", p);
        for (auto [b, n] : costs)
          printf(" %d %lld", b, n);
        printf("\n");
        fflush(stdout);
        costs.clear();
      }
      prev.push_back(p);
    }
  for (auto [b, n] : costs)
    printf("%d %lld\n", b, n);
}
