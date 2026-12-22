// Upper bounds in units of 10^-16. Compile with -ftrapv and assertions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
using W = __int128;
constexpr I U = 10000000000000000LL;
constexpr int M = 40000000, R = 20, J = 7;
vector<bool> isp;
vector<int> ps;
int a(int p) {
  if (p <= 7)
    return 100;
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
  if (p <= 31)
    return 194;
  if (p <= 41)
    return 212;
  if (p <= 53)
    return 240;
  if (p <= 71)
    return 255;
  if (p <= 101)
    return 275;
  return 285;
}
int b(int p) {
  return p == 11   ? 158
         : p == 13 ? 164
         : p == 17 ? 157
         : p == 19 ? 152
         : p == 23 ? 166
         : p == 29 ? 193
                   : 100;
}
I quot(W n, W d, bool up = true) {
  assert(n >= 0 && d > 0);
  W v = (n + (up ? d - 1 : 0)) / d;
  assert(v <= numeric_limits<I>::max());
  return I(v);
}
using Poly = array<I, R>;
Poly mul(Poly x, Poly y, bool up = true) {
  Poly p = {};
  for (int i = 0; i < R; i++) {
    W z = 0;
    for (int j = 0; j <= i; j++)
      z += W(x[j]) * y[i - j];
    p[i] = quot(z, U, up);
  }
  return p;
}
Poly dis(int p, bool up) {
  Poly x = {};
  I w = U;
  for (int i = 0; i < R; i++) {
    int n = !i ? a(p) : i == 1 ? b(p) : 100;
    x[i] = quot(W(w) * (100 * p - n), 100 * p, up);
    w = quot(W(w) * n, 100 * p, up);
  }
  return x;
}
int endq, q;
vector<Poly> lo, hi, suffix;
struct Point {
  int y, pat;
  I upper;
  Poly remove;
};
vector<Point> pts;
vector<pair<int, int>> links;
vector<int> idx;
int cutoff;
// Exact rectangle. Enclose each point probability independently.
void all_y(int i, int y, int r, I l, I u) {
  assert(r < R);
  Point t{y, -1, u, {}};
  t.remove[r] = l;
  pts.push_back(t);
  for (; i < endq && y <= cutoff / ps[i]; i++) {
    int p = ps[i];
    for (I m = y * p, e = 1; m <= cutoff; m *= p, e++) {
      assert(r + e < R);
      all_y(i + 1, int(m), r + e, quot(W(l) * lo[i][e], hi[i][0], false),
            quot(W(u) * hi[i][e], lo[i][0]));
    }
  }
}
void init() {
  pts.clear();
  links.clear();
  idx.assign(cutoff + 1, -1);
  if (cutoff == 0)
    return;
  I lower = U;
  for (int i = 4; i < endq; i++)
    lower = quot(W(lower) * lo[i][0], U, false);
  all_y(4, 1, 0, lower, suffix[4][0]);
  sort(pts.begin(), pts.end(), [](auto &x, auto &y) { return x.y < y.y; });
  for (int i = 0; i < pts.size(); i++)
    idx[pts[i].y] = i;
  for (int k = 4; k < endq; k++) {
    int p = ps[k];
    for (int i = 0; i < pts.size() && pts[i].y <= cutoff / p; i++) {
      int l = idx[pts[i].y * p];
      assert(l > i);
      links.emplace_back(i, l);
    }
  }
  // Sum lower bounds over multiples in descending order.
  for (int t = int(links.size()) - 1; t >= 0; t--) {
    auto [i, j] = links[t];
    for (int r = 0; r < R; r++)
      pts[i].remove[r] += pts[j].remove[r];
  }
}
struct Small {
  int h, g;
  I w;
};
vector<Small> cells;
vector<pair<int, int>> steps;
vector<pair<int, int>> small;
int N, lim;
void grid() {
  cells = {{1, 2, quot(4 * W(U), 35)}};
  steps.clear();
  vector<pair<int, int>> axes;
  for (int p : {2, 3, 5, 7}) {
    int len = int(cells.size());
    I t = 1;
    while (t <= lim / p) {
      t *= p;
      for (int k = 0; k < len; k++) {
        Small x = cells[k];
        int h = int(min<I>(lim + 30001, x.h * t));
        cells.push_back({h, gcd(x.g * int(t), 5040), quot(x.w, t)});
      }
    }
    axes.emplace_back(len, int(cells.size()));
    for (int k = int(cells.size()) - len; k < cells.size(); k++)
      cells[k].w = quot(W(cells[k].w) * p, p - 1);
  }
  for (auto [stride, block] : axes)
    for (int i = 0; i < cells.size(); i++)
      if (i % block >= stride)
        steps.emplace_back(i, i - stride);
  small.clear();
  for (int i = 0; i < cells.size(); i++)
    if (cells[i].h <= lim)
      small.emplace_back(cells[i].h, i);
  sort(small.begin(), small.end());
}
struct Profile {
  int j;
  Poly all = {}, rest = {};
  vector<unsigned short> count;
};
vector<Profile> profiles;
map<pair<int, vector<int>>, int> index_pattern;
// Prefix has the required valuations from the primes preceding index i.
void gen(int i, int v, int j, Poly prefix) {
  vector<int> vec;
  for (auto [h, s] : small) {
    if (h > lim / v)
      break;
    if (isp[h * v * N + 1])
      vec.push_back(s);
  }
  if (!vec.empty()) {
    auto [it, inserted] =
        index_pattern.emplace(make_pair(j, vec), int(profiles.size()));
    int id = it->second;
    if (inserted) {
      assert(j < J);
      Profile u{j};
      u.count.resize(cells.size());
      for (int s : vec)
        u.count[s] = 1;
      for (auto [s, l] : steps) {
        assert(u.count[s] + u.count[l] < 2048);
        u.count[s] += u.count[l];
      }
      profiles.push_back(std::move(u));
    }
    auto &z = profiles[id];
    Poly w = mul(prefix, suffix[i]), sub = {};
    if (v <= cutoff) {
      assert(idx[v] >= 0);
      Point &pt = pts[idx[v]];
      pt.pat = id;
      sub = pt.remove;
    }
    for (int r = 0; r < R; r++) {
      assert(w[r] >= sub[r]);
      z.all[r] += w[r];
      z.rest[r] += w[r] - sub[r];
    }
  }
  for (; i < endq && v <= lim / ps[i]; i++) {
    int p = ps[i];
    Poly y = hi[i];
    for (I m = v * p, e = 1; m <= lim; m *= p, e++) {
      assert(e < R);
      y[e - 1] = 0;
      gen(i + 1, int(m), j + 1, mul(prefix, y));
    }
    prefix = mul(prefix, hi[i]);
  }
}
int C[R][J];
Poly hist[J][2048];
map<int, I> shells;
vector<int> B;
I cell(int s) {
  int top[J] = {};
  int c = a(q);
  int L = (q - 1) * (c - 100);
  bool exact = !pts.empty() && cells[s].h <= 30000;
  W cost = 0;
  if (exact) {
    for (int i = 0; i < pts.size(); i++)
      B[i] = pts[i].pat < 0 ? 0 : profiles[pts[i].pat].count[s];
    for (auto [i, j] : links)
      B[j] += B[i];
    for (int i = 0; i < pts.size(); i++)
      if (c * B[i] > L)
        cost += W(c * B[i] - L) * pts[i].upper;
  }
  for (auto &t : profiles) {
    int j = t.j, b = t.count[s];
    if (!b)
      continue;
    auto &dst = hist[j][b];
    const Poly &amount = exact ? t.rest : t.all;
    for (int r = j; r < R; r++)
      dst[r] += amount[r];
    top[j] = max(top[j], b);
  }
  for (int j = 0; j < J; j++)
    for (int b = top[j] - 1; b > 0; b--)
      for (int r = j; r < R; r++)
        hist[j][b][r] += hist[j][b + 1][r];
  // Each unit layer of group j takes C[r][j] units of threshold.
  // Spend threshold on layers with largest return per unit.
  for (int r = 0; r < R; r++) {
    int m = min(r, J - 1);
    I cnt = 0;
    W all = 0;
    for (int j = 0; j <= m; j++)
      cnt += I(C[r][j]) * top[j];
    if (cnt * c <= L)
      continue;
    for (int j = 0; j <= m; j++)
      for (int b = 1; b <= top[j]; b++)
        all += W(c) * hist[j][b][r];
    int pos[J];
    for (int j = 0; j <= m; j++)
      pos[j] = 1;
    int ell = L;
    while (ell > 0) {
      I best = 0;
      int id = -1, den = 1;
      for (int j = 0; j <= m; j++)
        if (pos[j] <= top[j]) {
          I x = hist[j][pos[j]][r];
          if (W(x) * den > W(best) * C[r][j]) {
            best = x;
            id = j;
            den = C[r][j];
          }
        }
      if (id < 0)
        break;
      all -= W(best) * min(ell, c * den) / den;
      ell -= c * den;
      pos[id]++;
    }
    assert(all >= 0);
    cost += all;
  }
  for (int j = 0; j < J; j++)
    fill_n(&hist[j][1], top[j], Poly{});
  return quot(W(quot(cost, 50LL * N)) * cells[s].w, U);
}
I stage() {
  // Skip an exponent if even the full unrestricted list is below threshold.
  vector<I> powers;
  for (I r = q; r <= M / 2; r *= q) {
    int n = 0;
    if ((M / (2 * r)) * a(q) > (q - 1) * (a(q) - 100))
      for (int m = int(2 * r); m <= M; m += int(2 * r))
        n += isp[m + 1];
    if (n * a(q) > (q - 1) * (a(q) - 100))
      powers.push_back(r);
  }
  if (powers.empty())
    return 0;
  suffix[endq] = {U};
  I prod = U;
  Poly partial = {U};
  for (int i = endq - 1; i >= 4; i--) {
    suffix[i] = mul(hi[i], suffix[i + 1]);
    I p = ps[i];
    I d = 10000 * p * (p - 1);
    prod = quot(W(prod) * (d + a(p) * (100 * (p - 1) + b(p))), d);
    Poly z = lo[i];
    for (int r = 0; r < R; r++)
      z[r] *= r + 1;
    partial = mul(partial, z, false);
  }
  I omitted = prod - accumulate(partial.begin(), partial.end(), I(0));
  assert(omitted >= 0);
  I error = quot(W(omitted) * a(q) * 35, 1600 * (q - 1));
  cutoff = q <= 73 ? 100000000 : q <= 149 ? 25000000 : q <= 229 ? 5000000 : 0;
  init();
  B.resize(pts.size());
  for (I r : powers) {
    N = int(2 * r);
    lim = M / N;
    assert(lim >= 9);
    grid();
    index_pattern.clear();
    profiles.clear();
    for (auto &pt : pts)
      pt.pat = -1;
    gen(4, 1, 0, Poly{U});
    for (int s = 0; s < cells.size(); s++)
      shells[cells[s].g] += cell(s);
  }
  return error;
}
int main(int argc, char **argv) {
  assert(argc == 3);
  int from = atoi(argv[1]), to = atoi(argv[2]);
  assert(from >= 31 && to <= 6500 && from <= to);
  for (int r = 0; r < R; r++) {
    C[r][0] = 1;
    for (int j = 1; j < J; j++)
      C[r][j] = C[r][j - 1] * (r + 1 - j) / j;
  }
  isp.assign(M + 2, true);
  for (int i = 2; i <= 6500; i++)
    if (isp[i]) {
      ps.push_back(i);
      lo.push_back(dis(i, false));
      hi.push_back(dis(i, true));
      if (I(i) * i <= M + 1)
        for (int j = i * i; j <= M + 1; j += i)
          isp[j] = false;
    }
  suffix.resize(ps.size());
  for (endq = 0; endq < ps.size(); endq++) {
    q = ps[endq];
    if (q < from || q > to)
      continue;
    shells.clear();
    I err = stage();
    printf("%d %lld", q, err);
    for (auto [g, x] : shells)
      printf(" %d %lld", g, x);
    puts("");
    fflush(stdout);
  }
}
