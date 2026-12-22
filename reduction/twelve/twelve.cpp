// Independent payments on the 12 rows, using floating point only to suggest
// payments.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>

#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using i64 = long long;
using big = __int128;
const i64 S = 1LL << 57, H = 1000000, SCREEN = 50000001, W = 10000;
constexpr int NR = 12, NT = 4, B = 1058400;
const int ps[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
int coef(int p) {
  switch (p) {
  case 2:
  case 3:
  case 5:
  case 7:
    return 100;
  case 11:
    return 148;
  case 13:
    return 149;
  case 17:
    return 152;
  case 19:
    return 147;
  case 23:
    return 161;
  case 29:
    return 159;
  case 31:
    return 157;
  case 37:
    return 160;
  default:
    return 20;
  }
}
int denom(int p) { return p <= 37 ? 100 : 13; }
constexpr i64 N = 10000000000LL, KEY = 2000;
i64 OPT;
int iters;
i64 down(big x, big y) {
  assert(x >= 0 && y > 0);
  big a = x / y;
  assert(a <= numeric_limits<i64>::max());
  return i64(a);
}
i64 up(big x, big y) { return down(x + y - 1, y); }
vector<bool> isp(SCREEN + 1, true);
bool possible(i64 x) {
  if (x <= SCREEN)
    return isp[x];
  for (int p : {3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97})
    if (x % p == 0)
      return false;
  if (x > 10000000000000LL)
    return true;
  i64 r = 1, t = 2;
  for (i64 b = x - 1; b; b >>= 1) {
    if (b & 1)
      r = (big)r * t % x;
    t = (big)t * t % x;
  }
  return r == 1;
}
i64 weight(i64 f, int p, i64 R) {
  i64 v = R / (p - 1);
  for (i64 x = p; x <= H; x *= p) {
    assert((big)f * x < 9000000000000000000LL);
    if (!possible(f * x + 1))
      v -= R / x;
  }
  return v;
}
struct Price {
  array<i64, NR> row;
  i64 den;
};
map<int, Price> prices;
vector<int> labels;
vector<int> type;
int ntype;
using Vec = array<i64, NR>;
struct Tag {
  i64 cap;
  int key;
};
struct Node {
  Vec factor{};
  i64 L;
  vector<Tag> m;
};
struct State {
  i64 n, lo, hi, div;
  array<i64, NT> A{};
};
using Real = double;
using Arr = array<Real, NR>;
struct Input {
  int id;
  i64 cap;
  Real z, h, beta;
};
struct RowNode {
  int row;
  i64 target;
  vector<Input> edges;
};
i64 water(vector<Node> &nodes, int groups, i64 D, int q) {
  vector<RowNode> data;
  vector<Arr> capacity(groups);
  i64 slack = 0;
  for (auto &u : nodes)
    for (int r : labels) {
      auto f = u.factor[r];
      if (!f)
        continue;
      RowNode a;
      a.row = r;
      a.edges.reserve(u.m.size());
      i64 total = 0;
      a.target = up((big)u.L * f, D);
      for (auto &m : u.m) {
        auto cap = min(a.target, down((big)f * m.cap, D));
        if (!cap)
          continue;
        auto id = m.key;
        int b = r % type[id % ntype];
        total += cap;
        a.edges.push_back({id, cap, 0, 0, 0});
        capacity[id][b] += double(cap);
      }
      slack += max<i64>(0, a.target - total);
      a.target = min(a.target, total);
      if (!a.target)
        continue;
      for (auto &e : a.edges)
        e.h = e.z = Real(a.target) / total;
      data.push_back(std::move(a));
    }
  vector<Real> scale(groups);
  for (int j = 0; j < groups; j++)
    scale[j] = *max_element(capacity[j].begin(), capacity[j].end());
  vector<Arr> sums(groups);
  vector<Vec> charge(groups);
  i64 best = INT64_MAX;
  // Propose real fractions. Neither convergence nor optimality is assumed.
  for (int step = 1; step <= iters; step++) {
    Real delta =
             0.07 * std::min(1.0, double(iters - step + 2) * 2 / (iters + 1)),
         momentum = (step - 1.0) / (step + 2);
    fill(sums.begin(), sums.end(), Arr{});
    for (auto &u : data)
      for (auto &e : u.edges)
        sums[e.id][u.row % type[e.id % ntype]] += e.z * e.cap;
    for (int j = 0; j < groups; j++) {
      if (!scale[j])
        continue;
      int d = type[j % ntype];
      auto &row = sums[j];
      Real threshold =
          *max_element(row.begin(), row.begin() + d) - delta * scale[j];
      for (int k = 0; k < d; k++) {
        Real sum = -delta * scale[j];
        int count = 0;
        for (int b = 0; b < d; b++)
          if (row[b] > threshold) {
            sum += row[b];
            count++;
          }
        if (!count)
          break;
        Real cand = sum / count;
        if (cand <= threshold) {
          break;
        }
        threshold = cand;
      }
      for (int b = 0; b < d; b++)
        row[b] = max(0.0, (row[b] - threshold) / scale[j]);
    }
    bool check = (step % 20 == 0 || step == iters);
    i64 waste = slack;
    if (check)
      fill(charge.begin(), charge.end(), Vec{});
    for (auto &u : data) {
      Real offset = 0;
      for (auto &e : u.edges)
        e.beta = e.z - sums[e.id][u.row % type[e.id % ntype]];
      Real lo = -2, hi = 2;
      for (int k = 0; k < 13; k++) {
        Real deriv = 0, x = -double(u.target);
        for (auto &e : u.edges) {
          Real v = e.beta + offset;
          if (v >= 1)
            x += e.cap;
          else if (v > 0)
            x += e.cap * v, deriv += e.cap;
        }
        if (abs(x) < 1e-12 * u.target)
          break;
        if (x < 0)
          lo = offset;
        else
          hi = offset;
        Real next = deriv > 0 ? offset - x / deriv : lo;
        if (!(next > lo && next < hi))
          next = (lo + hi) / 2;
        offset = next;
      }
      i64 paid = 0;
      for (auto &e : u.edges) {
        Real w = max(0.0, min(1.0, e.beta + offset));
        e.z = w + (w - e.h) * momentum;
        e.h = w;
        if (check) {
          // Exact integer verification. Overspending can only raise the bound.
          assert(isfinite(w) && w >= 0 && w <= 1 && e.cap < S);
          i64 a = max<i64>(0, min<i64>(e.cap, i64(w * e.cap)));
          assert(0 <= a && a <= e.cap);
          paid += a;
          charge[e.id][u.row % type[e.id % ntype]] += a;
        }
      }
      // Pay any deficit in full without relying on an address.
      if (check)
        waste += max<i64>(0, u.target - paid);
    }
    if (check) {
      i64 cost = waste;
      for (auto &v : charge)
        cost += *max_element(v.begin(), v.end());
      best = min(best, cost);
    }
  }
  return best;
}
using Type = array<i64, NT>;
struct Tracked {
  i64 index;
  Type a;
};
i64 stage(int q) {
  vector<State> v{{1, S, S, S}};
  Type base;
  base.fill(S);
  for (int p : ps) {
    if (p >= q)
      break;
    i64 a = coef(p), b = denom(p), count = v.size();
    for (int k = 0; k < ntype; k++)
      if ((NR / type[k]) % p)
        base[k] = up((big)base[k] * (b * (p - 1) + a), b * (p - 1));
    for (int j = 0; j < count; j++) {
      auto x = v[j];
      v[j].lo = down((big)x.lo * (p * b - a), p * b);
      v[j].hi = up((big)x.hi * (p * b - a), p * b);
      for (i64 t = p; t <= N / x.n; t *= p) {
        i64 lo = down((big)x.lo * a * (p - 1), b * t * p),
            hi = up((big)x.hi * a * (p - 1), b * t * p),
            dm = down((big)x.div * a, b * t);
        v.push_back({x.n * t, lo, hi, dm});
      }
    }
  }
  sort(v.begin(), v.end(), [](auto a, auto b) { return a.n < b.n; });
  i64 R = q;
  while (R <= H / q)
    R *= q;
  R *= q - 1;
  i64 x = coef(q), y = denom(q), D = y * R;
  Type tail;
  for (int k = 0; k < ntype; k++)
    tail[k] = up(base[k], q - 1);
  vector<Tracked> tbl;
  for (auto &t : v) {
    for (int k = 0; k < ntype; k++)
      if (gcd(i64(NR / type[k]), t.n) == 1) {
        t.A[k] = weight(type[k] * t.n, q, R);
        tail[k] -= down((big)t.div * (R / (q - 1) - t.A[k]), R);
      }
    if (t.n <= KEY)
      tbl.push_back({t.n, t.A});
  }
  for (int p : ps) {
    if (p >= q)
      break;
    int i = 0;
    for (auto &t : v)
      if (t.n % p == 0) {
        while (v[i].n < t.n / p)
          i++;
        assert(v[i].n == t.n / p);
        for (int k = 0; k < ntype; k++)
          t.A[k] += v[i].A[k];
      }
  }
  i64 cost = 0;
  vector<Node> nodes;
  int local = tbl.size();
  for (auto &t : v) {
    i64 L = -(x - y) * R;
    for (int k = 0; k < ntype; k++) {
      tail[k] -= down((big)t.lo * t.A[k], R);
      L += x * t.A[k];
    }
    if (L <= 0)
      continue;
    const auto &p = prices.at(gcd(t.n, i64(B / NR)));
    if (t.n > OPT) {
      vector<pair<i64, i64>> a;
      for (int k = 0; k < ntype; k++) {
        Vec sums{};
        for (int r : labels)
          sums[r % type[k]] += p.row[r];
        a.emplace_back(*max_element(sums.begin(), sums.end()), t.A[k]);
      }
      sort(a.begin(), a.end());
      for (auto [ma, v] : a) {
        i64 u = min(L, x * v);
        cost += up((big)t.hi * ma * u, (big)D * p.den);
        L -= u;
        if (!L)
          break;
      }
      assert(!L);
    } else {
      Node u;
      u.L = L;
      for (int r : labels)
        u.factor[r] = up((big)t.hi * p.row[r], p.den);
      Type ra = t.A;
      vector<int> divs;
      for (int i = 0; i < tbl.size() && tbl[i].index <= t.n; i++)
        if (t.n % tbl[i].index == 0)
          divs.push_back(i);
      for (int k = ntype - 1; k >= 0; k--) {
        for (auto i : divs) {
          i64 a = tbl[i].a[k];
          if (a)
            u.m.push_back({x * a, ntype * i + k});
          ra[k] -= a;
        }
        assert(ra[k] >= 0);
        if (ra[k])
          u.m.push_back({x * ra[k], ntype * local + k});
      }
      local++;
      nodes.push_back(std::move(u));
    }
  }
  i64 remainder = 0;
  for (int k = 0; k < ntype; k++) {
    assert(tail[k] >= 0);
    remainder += up((big)x * tail[k], type[k] * y);
  }
  i64 opt = water(nodes, ntype * local, D, q);
  printf("%d %zu %zu %.10f %.10f %.10f ", q, v.size(), nodes.size(),
         (double)opt / S, (double)cost / S, (double)remainder / S);
  return opt + cost + remainder;
}
int main() {
  const i64 weights[] = {10000, 0, 8700, 9784, 9570, 8708};
  int shell, den;
  for (int i = 2; i <= NR; i += 2)
    if (NR % i == 0)
      type.push_back(i);
  ntype = type.size();
  assert(NT >= ntype);
  while (cin >> shell >> den) {
    auto &p = prices[shell];
    p.den = W * den;
    for (int i = 0; i < NR; i++) {
      i64 a;
      cin >> a;
      assert(cin);
      assert(a >= 0 && NR * a <= den);
      p.row[i] = a * weights[i % 6];
    }
  }
  for (int i = 0; i < NR; i++)
    if (any_of(prices.begin(), prices.end(),
               [&](const auto &p) { return p.second.row[i] != 0; }))
      labels.push_back(i);
  assert(labels.size() == 6 && prices.size() == 108);
  for (i64 p = 2; p * p <= SCREEN; p++)
    if (isp[p])
      for (i64 i = p * p; i <= SCREEN; i += p)
        isp[i] = false;
  i64 total = 0;

  for (int q : ps)
    if (q >= 11) {
      OPT = q <= 19 ? 3000000 : 1500000;
      iters = q <= 19 ? 120 : 80;
      i64 v = stage(q);
      total += v;
      printf("%.10f %.10f %lld\n", (double)v / S, (double)total / S, v);
      fflush(stdout);
    }
  printf("total %lld / %lld\n", total, S);
  assert((big)total * 1000000 < (big)S * 59833);
}
