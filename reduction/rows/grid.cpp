#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using i64 = long long;
using big = __int128;
const i64 S = 1LL << 57, H = 1000000, SCREEN = 50000001, W = 10000;
const int B = 1058400;
const int ps[] = {2,  3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                  43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97};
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
i64 N = 10000000000LL, OPT = 1000000, KEY = 2000;
int iters = 10;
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
  array<i64, 6> row;
  i64 den;
};
map<int, Price> prices;
const int labels[] = {0, 2, 3, 4, 5};
using Vec = array<i64, 6>;
struct Tag {
  i64 cap;
  int key;
  Vec charge{};
};
struct Node {
  Vec factor{};
  i64 L;
  vector<Tag> m;
};
struct State {
  i64 n, lo, hi, div, A, B;
};
i64 water(vector<Node> &nodes, int groups, i64 D, int q) {
  vector<Vec> cum(groups);
  i64 slack = 0;
  struct Move {
    i64 maxcap, base, unit;
  };
  vector<Move> moves;
  i64 best = INT64_MAX;
  for (int step = 0; step <= iters; step++) {
    slack = 0;
    for (int row : labels) {
      for (int off = 0; off < (int)nodes.size(); off++) {
        int j = step % 2 ? (int)nodes.size() - 1 - off : off;
        auto &state = nodes[j];
        i64 f = state.factor[row];
        if (!f)
          continue;
        i64 left = up((big)state.L * f, D);
        moves.clear();
        i64 totalcap = 0;
        for (auto &m : state.m) {
          int k = (m.key % 2) ? row : (row % 2);
          auto &v = cum[m.key];
          v[k] -= m.charge[row];
          i64 ceiling = 0, sum = 0;
          for (int l = 0; l < 6; l++)
            if (l != k) {
              sum += v[l];
              ceiling = max(v[l], ceiling);
            }
          i64 unit = ceiling + (sum - ceiling) / (1LL << min(30, step));
          i64 cap = down((big)f * m.cap, D);
          totalcap += cap;
          moves.push_back({cap, v[k], unit});
        }
        i64 waste = max(0LL, left - totalcap);
        slack += waste;
        left -= waste;
        i64 residual = left;
        auto pay = [](const Move &u, int ratio) {
          return min<big>(u.maxcap,
                          max<big>(0, (((big)u.unit * ratio) >> 14) - u.base));
        };
        int low = 0, high = 2 << 14;
        if (step && left > 0) {
          while (high - low > 1) {
            int j = (high + low) >> 1;
            i64 t = 0;
            for (auto &u : moves) {
              t += i64(pay(u, j));
              if (t > left)
                break;
            }
            if (t > left)
              high = j;
            else
              low = j;
          }
        }
        for (int i = 0; i < state.m.size(); i++) {
          auto &m = state.m[i];
          auto u = moves[i];
          auto &w = m.charge[row];
          w = i64(pay(u, low));
          residual -= w;
        }
        for (int i = 0; i < state.m.size(); i++) {
          auto &m = state.m[i];
          auto u = moves[i];
          auto &w = m.charge[row];
          i64 plus = min(residual, u.maxcap - w);
          residual -= plus;
          w += plus;
          int k = (m.key % 2) ? row : (row % 2);
          assert(w >= 0 && w <= u.maxcap);
          cum[m.key][k] += w;
        }
        assert(residual == 0);
      }
    }
    i64 cost = slack;
    for (auto &v : cum)
      cost += *max_element(v.begin(), v.end());
    if (step == 0 || step == iters)
      fprintf(stderr, "q%d step%d %.10f\n", q, step, (double)cost / S);
    best = min(cost, best);
  }
  return best;
}
struct Tracked {
  i64 index, wa, wb;
};
i64 stage(int q) {
  vector<State> v{{1, S, S, S, 0, 0}};
  i64 baseA = S, baseB = S;
  for (int p : ps) {
    if (p >= q)
      break;
    i64 a = coef(p), b = denom(p), count = v.size();
    if (p != 3)
      baseA = up((big)baseA * (b * (p - 1) + a), b * (p - 1));
    baseB = up((big)baseB * (b * (p - 1) + a), b * (p - 1));
    for (int j = 0; j < count; j++) {
      auto x = v[j];
      v[j].lo = down((big)x.lo * (p * b - a), p * b);
      v[j].hi = up((big)x.hi * (p * b - a), p * b);
      for (i64 t = p; t <= N / x.n; t *= p) {
        i64 lo = down((big)x.lo * a * (p - 1), b * t * p),
            hi = up((big)x.hi * a * (p - 1), b * t * p),
            dm = down((big)x.div * a, b * t);
        v.push_back({x.n * t, lo, hi, dm, 0, 0});
      }
    }
  }
  sort(v.begin(), v.end(), [](auto a, auto b) { return a.n < b.n; });
  i64 R = q;
  while (R <= H / q)
    R *= q;
  R *= q - 1;
  i64 x = coef(q), y = denom(q), D = y * R;
  i64 tailA = up(baseA, q - 1), tailB = up(baseB, q - 1);
  vector<Tracked> tbl;
  for (auto &t : v) {
    t.A = t.n % 3 ? weight(2 * t.n, q, R) : 0;
    t.B = weight(6 * t.n, q, R);
    if (t.n % 3)
      tailA -= down((big)t.div * (R / (q - 1) - t.A), R);
    tailB -= down((big)t.div * (R / (q - 1) - t.B), R);
    if (t.n <= KEY)
      tbl.push_back({t.n, t.A, t.B});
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
        t.A += v[i].A;
        t.B += v[i].B;
      }
  }
  i64 cost = 0;
  vector<Node> nodes;
  int local = tbl.size();
  for (auto &t : v) {
    tailA -= down((big)t.lo * t.A, R);
    tailB -= down((big)t.lo * t.B, R);
    i64 L = x * (t.A + t.B) - (x - y) * R;
    if (L <= 0)
      continue;
    const auto &p = prices.at(gcd(t.n, i64(B / 6)));
    if (t.n > OPT) {
      i64 av = max(0LL, x * t.A - (x - y) * R), bv = L - av;
      i64 ma = max(p.row[0] + p.row[2] + p.row[4], p.row[3] + p.row[5]);
      i64 mb = *max_element(p.row.begin(), p.row.end());
      cost += up((big)t.hi * ma * av, (big)D * p.den) +
              up((big)t.hi * mb * bv, (big)D * p.den);
    } else {
      Node u;
      u.L = L;
      for (int r : labels)
        u.factor[r] = up((big)t.hi * p.row[r], p.den);
      i64 ra = t.A, rb = t.B;
      vector<Tag> A;
      for (int i = 0; i < tbl.size() && tbl[i].index <= t.n; i++)
        if (t.n % tbl[i].index == 0) {
          auto h = tbl[i];
          if (h.wa)
            A.push_back({x * h.wa, 2 * i});
          if (h.wb)
            u.m.push_back({x * h.wb, 2 * i + 1});
          ra -= h.wa;
          rb -= h.wb;
        }
      assert(ra >= 0 && rb >= 0);
      if (rb)
        u.m.push_back({x * rb, 2 * local + 1});
      u.m.insert(u.m.end(), A.begin(), A.end());
      if (ra)
        u.m.push_back({x * ra, 2 * local});
      local++;
      nodes.push_back(std::move(u));
    }
  }
  assert(tailA >= 0 && tailB >= 0);
  i64 remainder = up((big)x * (3 * tailA + tailB), 6 * y);
  i64 opt = water(nodes, 2 * local, D, q);
  printf("%d %zu %zu %.10f %.10f %.10f ", q, v.size(), nodes.size(),
         (double)opt / S, (double)cost / S, (double)remainder / S);
  return opt + cost + remainder;
}
int main() {
  ifstream file("prices");
  const i64 weights[] = {10000, 0, 8700, 9784, 9570, 8708};
  int shell, den;
  while (file >> shell >> den) {
    auto &p = prices[shell];
    p.den = W * den;
    for (int i = 0; i < 6; i++) {
      i64 a;
      file >> a;
      assert(a >= 0 && 6 * a <= den);
      p.row[i] = a * weights[i];
    }
  }
  assert(prices.size() > 30);
  for (i64 p = 2; p * p <= SCREEN; p++)
    if (isp[p])
      for (i64 i = p * p; i <= SCREEN; i += p)
        isp[i] = false;
  i64 total = 0;
  for (int q : ps)
    if (q >= 11) {
      i64 v = stage(q);
      total += v;
      printf("%.10f %.10f %lld\n", (double)v / S, (double)total / S, v);
      fflush(stdout);
    }
  assert((big)total * 1000000 < 78231 * (big)S);
  printf("total %lld / %lld\n", total, S);
}
