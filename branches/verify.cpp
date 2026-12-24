#define REPLAY_LIBRARY
#include "../adaptive/replay.cpp"
#include <climits>
#include <fstream>
#include <sstream>
#include <string>
struct State {
  I gap;
  int addr;
  bool operator<(const State &o) const {
    return gap < o.gap || (gap == o.gap && addr < o.addr);
  }
};
struct Group {
  int m, d;
  I coeff;
  vector<State> v;
  int peak = 0;
  int mn = 0;
};
struct Edge {
  int i, j, g, rem, b, dx, dy;
  I unit;
};
vector<Group> groups;
vector<Edge> edges;
int divs[Q + 1] = {};
int counts[64][Q];
int order[64], parentd[64], span[64], factors[64], D0 = 0;
#ifdef WIDE
#include "../cut/smooth.hpp"
#endif

void prepare() {
#ifdef WIDE
  extras(2, 0);
#endif
  for (int d = Q; d > 0; d--)
    if (Q % d == 0) {
      int i = D0++;
      divs[d] = i;
      order[i] = d;
      if (d == Q)
        continue;
      int p = 2;
      while ((Q / d) % p)
        p++;
      parentd[i] = divs[d * p];
      span[i] = d;
      factors[i] = p;
    }
  assert(D0 == 60);
}
void projectAll() {
  for (int i = 1; i < D0; i++) {
    auto *x = counts[i];
    auto *y = counts[parentd[i]];
    int d = span[i];
    for (int j = 0; j < d; j++)
      x[j] = y[j];
    for (int a = 1; a < factors[i]; a++)
      for (int j = 0; j < d; j++)
        x[j] += y[d * a + j];
  }
}
void setGroups(int depth, int extra) {
  groups.clear();
  edges.clear();
  for (int m : rest[depth]) {
    if ((m == 180 && extra >= 1) || (m == 210 && extra >= 2))
      continue;
    assert(H % lcm(m, Q) == 0);
    groups.push_back({m, gcd(m, Q), H / lcm(m, Q)});
  }
  for (int i = 0; i < groups.size(); i++)
    for (int j = 0; j < i; j++) {
      auto &x = groups[i], &y = groups[j];
      if (Q % gcd(x.m, y.m))
        continue;
      int g = gcd(x.d, y.d), t = y.d / g, b = 0;
      while ((b * x.d) % y.d != g % y.d)
        b++;
      assert(H % lcm(lcm(Q, x.m), y.m) == 0);
      edges.push_back({i, j, g, t, b, x.d, y.d, H / lcm(lcm(Q, x.m), y.m)});
    }
}
I pairfee(const Edge &e, int a, int b) {
  int delta = b - a;
  if (delta % e.g)
    return 0;
  int r = a + e.dx * ((e.rem + (delta / e.g * e.b) % e.rem) % e.rem);
  return e.unit * counts[divs[e.dx * e.rem]][r];
}
using Arc = pair<int, int>;
vector<Arc> adj[110];
void dp(int i, int p) {
  auto &v = groups[i].v;
  for (auto [j, k] : adj[i])
    if (j != p) {
      dp(j, i);
      auto &e = edges[k];
      for (auto &u : v) {
        I best = LLONG_MAX;
        for (auto &t : groups[j].v) {
          if (t.gap >= best)
            break;
          I w = i == e.i ? pairfee(e, u.addr, t.addr)
                         : pairfee(e, t.addr, u.addr);
          best = min(best, t.gap + w);
        }
        u.gap += best;
      }
    }
  sort(v.begin(), v.end());
}
int parent0[110];
int root(int i) { return i == parent0[i] ? i : parent0[i] = root(parent0[i]); }
bool openAddr[3][210];
int bmod[3] = {180, 210, 0};
int depth;
void fillGroup(int i) {
  auto &t = groups[i];
  if (!t.v.empty())
    return;
  auto *y = counts[divs[t.d]];
  for (int a = 0; a < t.d; a++)
    t.v.push_back({t.coeff * (t.peak - y[a]), a});
  sort(t.v.begin(), t.v.end());
}
// Smaller forests omit edges. All vertex maxima are in the initial deficit.
I forest(I limit, int size = 100) {
  for (int i = 0; i < groups.size(); i++) {
    auto &t = groups[i];
    auto *y = counts[divs[t.d]];
    t.v.clear();
    t.mn = max_element(y, y + t.d) - y;
    t.peak = y[t.mn];
    parent0[i] = i;
    adj[i].clear();
  }
  vector<pair<I, int>> list;
  for (int k = 0; k < edges.size(); k++) {
    auto &e = edges[k];
    if (e.i >= size)
      break;
    if (pairfee(e, groups[e.i].mn, groups[e.j].mn) == 0)
      continue;
    fillGroup(e.i);
    fillGroup(e.j);
    I best = LLONG_MAX;
    for (auto &x : groups[e.i].v) {
      if (x.gap >= best)
        break;
      for (auto &y : groups[e.j].v) {
        I g = x.gap + y.gap;
        if (g >= best)
          break;
        best = min(best, g + pairfee(e, x.addr, y.addr));
      }
    }
    if (best > 0)
      list.emplace_back(best, k);
  }
  sort(list.rbegin(), list.rend());
  for (auto [val, k] : list) {
    auto &e = edges[k];
    int i = e.i, j = e.j;
    if (root(i) == root(j))
      continue;
    parent0[root(i)] = root(j);
    adj[i].emplace_back(j, k);
    adj[j].emplace_back(i, k);
  }
  I ans = 0;
  int r = -1;
  for (int i = 0; i < groups.size(); i++)
    if (groups[i].m == bmod[depth])
      r = i;
  for (int i = 0; i < groups.size(); i++)
    if (root(i) == i && !adj[i].empty() && (r < 0 || root(r) != i)) {
      dp(i, -1);
      ans += groups[i].v[0].gap;
    }
  if (r >= 0) {
    fillGroup(r);
    dp(r, -1);
    for (auto &u : groups[r].v)
      if (ans + u.gap >= limit)
        openAddr[depth][u.addr] = false;
    ans += groups[r].v[0].gap;
  }
  return ans;
}
I baseline(B v) {
  B y = ~sortset(v, all);
  I part = 0;
  for (auto &s : shell)
    part += s.j * I((y & s.mask).count());
  return 100 * (base - credit - part);
}
B cut(B v, int p) {
  B best;
  int value = Q;
  for (auto &c : sets(p)) {
    B a = c & v;
    int size = a.count();
    if (size > 0 && size < value)
      best = a, value = size;
  }
  return v ^ best;
}
using Layer = pair<int, B>;
vector<Layer> makeLayers(B v, int x, int y, int b, int a, int z) {
  auto &X = sets(6);
  return {{100 - x, v & (X[0] | X[2])},
          {x, cut(v & X[0], 7) | cut(v & X[2], 7) | cut(v & X[4], 7)},
          {y, cut(v & X[4], 5)},
          {100 - x - y, v & X[4]},
          {z, v & X[3]},
          {a, cut(v & X[5], 4)},
          {b, cut(v & X[5], 7)}};
}
using Cost = array<I, 6>;
#include "expanded.hpp"
long long nq = 0, nh = 0;
I newFees(const vector<Cost> &cells) {
  static map<vector<Cost>, I> seen;
  nq++;
  auto it = seen.find(cells);
  if (it != seen.end()) {
    nh++;
    return it->second;
  }
  if (seen.size() >= 2048)
    seen.clear();
  I cost = 0;
  vector<Cost> fees(labels.size());
  int ix = 0;
  for (auto &L : labels) {
    auto &z = fees[ix++];
    for (auto [g, k] : L.weights)
      for (int r = 0; r < 6; r++)
        z[r] += k * cells[g][r];
    cost += L.type == 2 ? max(z[0] + z[2] + z[4], z[1] + z[3] + z[5])
                        : *max_element(z.begin(), z.end());
  }
  if (cost > 0) {
    I before = 0, after = 0;
    for (int i = 0; i < fees.size(); i++)
      if (labels[i].type == 6)
        before += *max_element(fees[i].begin(), fees[i].end());
    I saved = improve(cells, fees);
    for (int i = 0; i < fees.size(); i++)
      if (i >= labels.size() || labels[i].type == 6) {
        assert(*min_element(fees[i].begin(), fees[i].end()) >= 0);
        after += *max_element(fees[i].begin(), fees[i].end());
      }
    assert(before - after == saved && saved >= 0);
    cost -= saved;
  }
  seen.emplace(cells, cost);
  return cost;
}
#ifdef DOZEN
#include "../dozen/combined.hpp"
#endif
#ifdef CONDITIONAL
#include "../cut/conditional.hpp"
#ifdef PROJECTED
#include "../cut/next/projected.hpp"
#endif
#endif
I test(B v, I cost, const vector<Layer> &ls, int use = 0) {
  vector<Cost> cells(rows.size());
  int sum[6] = {};
  fill_n(counts[0], Q, 0);
  for (auto &[w, Y] : ls)
    if (w) {
      assert(w > 0 && (Y & ~v).none());
      for (int j = 0; j < 6; j++)
        if ((Y & sets(6)[j]).any()) {
          sum[j] += w;
          assert(sum[j] <= 100);
        }
      cost -= I(w) * I(Y.count()) * (H / Q);
      for (int x = 0; x < Q; x++)
        if (Y[x])
          counts[0][x] += w;
      B T = sortset(Y, inner);
      for (int j = 0; j < rows.size(); j++)
        for (int k = 0; k < 6; k++)
          cells[j][k] += w * (T & rows[j][k]).count();
    }
  projectAll();
#ifdef WIDE
  cost -= outside();
#endif
  for (auto &g : groups) {
    auto *y = counts[divs[g.d]];
    cost += g.coeff * (*max_element(y, y + g.d));
  }
#ifdef DOZEN
  if (use) {
#ifdef POWERS
    // Restore every omitted-state discount before replacing later digits.
    cost += 100 * (base - credit) - baseline(v);
#endif
    cost += replaceFees(ls, cells, use);
  }
  else
#endif
    cost += newFees(cells);
#ifndef DOZEN_PROBE
  if (cost <= 0)
    return cost;
  if (cost <= forest(cost, 15))
    return 0;
#endif
  I gap = cost - forest(cost);
#ifdef CONDITIONAL
  if (depth == 2 && use == 32 && gap > 0) {
#ifdef PROJECTED
    if (projected::improves(ls, cost))
#else
    if (conditional_phase::closes(cost))
#endif
      return 0;
  }
#endif
  return gap;
}
vector<Group> grp[3];
vector<Edge> edg[3];
void swp(int a) {
  swap(groups, grp[a]);
  swap(edges, edg[a]);
}
long long visits[3] = {}, failed[3] = {};
int chosen[2] = {};
I limits[3] = {};
I results[3][64] = {};
// gap is a certified deficit for the complete 16-class prefix from
// the earlier search. It includes no forest or extra small class.
bool walk(B v, int nn, I unweighted = 0, I app = 0, int a = 0, int b = 0) {
  depth = nn;
  visits[nn]++;
  if (nn < 2)
    fill_n(openAddr[nn], bmod[nn], true);
  I best = LLONG_MAX;
  int stage = 0;
  if (nn == 0) {
    for (int j = 0; j < 2; j++) {
      for (int x = 0; x < Q; x++)
        counts[0][x] = v[x] ? (j ? 100
                                 : 100 - (x % 6 == 3   ? a
                                          : x % 6 == 5 ? b
                                                       : 0))
                            : 0;
      projectAll();
      I cost = j ? 100 * unweighted : app;
      if (cost <= forest(cost, 15) || cost <= forest(cost, 25)) {
        results[nn][stage]++;
        return true;
      }
      stage++;
    }
  }
  I base = baseline(v);
#ifdef DOZEN
  vector<vector<Layer>> policies;
  auto try_policy = [&](vector<Layer> ls) {
    policies.push_back(std::move(ls));
    return false;
  };
#else
  auto try_policy = [&](vector<Layer> ls) {
    best = min(best, test(v, base, ls));
    if (best <= 0) {
      results[nn][stage]++;
      return true;
    }
    stage++;
    return false;
  };
#endif
  auto X = sets(6);
  if ((v & X[4]).none())
    swap(X[4], X[0]);
  if (try_policy({{100, v}}))
    return true;
  if (try_policy({{100, v & (X[0] | X[2] | X[4])}, {83, v & (X[3] | X[5])}}))
    return true;
  for (int r : {3, 5}) {
    int s = 8 - r;
    if (try_policy({{100, v & (X[0] | X[2] | X[4])},
                    {86, v & X[r]},
                    {80, cut(v & X[s], 7)}}))
      return true;
  }

  for (int r : {3, 5}) {
    int s = 8 - r;
    if (try_policy({{100, v & ~X[r]}, {80, v & X[r]}}))
      return true;
    if (try_policy({{95, v & (X[2] | X[4] | X[0])},
                    {71, v & X[r]},
                    {29, cut(v & X[r], 7)},
                    {100, v & X[s]}}))
      return true;
  }
  if ((v & X[0]).none()) {
    for (int flipEven = 0; flipEven < 2; flipEven++) {
      if (flipEven)
        swap(X[2], X[4]);

      if (try_policy({{100, v & ~X[4]}, {94, v & X[4]}}))
        return true;
      if (try_policy({{100, v & X[2]},
                      {67, v & X[4]},
                      {33, cut(v & X[4], 7)},
                      {100, cut(v & X[5], 7) | cut(v & X[3], 7)}}))
        return true;
      for (int r : {3, 5}) {
        int s = 8 - r;
        if (try_policy({{86, v & (X[2] | X[4])},
                        {100, v & X[r]},
                        {46, v & X[s]},
                        {47, cut(v & X[s], 7)}}))
          return true;
        if (try_policy({{86, v & (X[2] | X[4])},
                        {100, v & X[r]},
                        {100, cut(v & X[s], 7)}}))
          return true;
        if (try_policy({{100, cut(v & X[2], 5) | cut(v & X[4], 5)},
                        {100, v & X[r]},
                        {100, cut(v & X[s], 7)}}))
          return true;
      }
      if (try_policy({{100, cut(v & X[2], 7) | cut(v & X[3], 7) |
                                cut(v & X[5], 7) | (v & X[4])}}))
        return true;
      if (try_policy({{100, v & (X[2] | X[3] | X[5])},
                      {50, v & X[4]},
                      {50, cut(v & X[4], 7)}}))
        return true;
      for (auto [u, h, t, z, l, p] :
           vector<array<int, 6>>{{100, 0, 31, 69, 0, 7},
                                 {100, 0, 100, 0, 0, 7},
                                 {0, 100, 21, 75, 1, 7},
                                 {0, 100, 0, 100, 1, 7},
                                 {17, 80, 17, 80, 1, 7},
                                 {100, 0, 50, 50, 0, 9},
                                 {100, 0, 33, 67, 0, 9}}) {
        for (int flip = 0; flip <= (l ? 1 : 0); flip++) {
          int r = flip ? 5 : 3, s = 8 - r;
          if (try_policy({{u, v & X[2]},
                          {h, cut(v & X[2], 7)},
                          {t, v & X[4]},
                          {z, cut(v & X[4], p)},
                          {100, l ? v & X[r] : cut(v & X[r], 7)},
                          {100, cut(v & X[s], 7)}}))
            return true;
        }
      }
    }
  } else {
    for (auto [x, y, u, t, z] : vector<array<int, 5>>{{34, 38, 83, 4, 100},
                                                      {0, 0, 89, 0, 100},
                                                      {0, 81, 88, 4, 100},
                                                      {67, 21, 90, 2, 100},
                                                      {25, 56, 95, 2, 100},
                                                      {0, 67, 95, 2, 100},
                                                      {0, 0, 83, 15, 100},
                                                      {67, 10, 79, 14, 100},
                                                      {0, 0, 97, 0, 83},
                                                      {0, 57, 83, 14, 100},
                                                      {0, 20, 85, 15, 100}}) {
      if (try_policy(makeLayers(v, x, y, u, t, z)))
        return true;
    }
  }
#ifdef DOZEN
#ifdef DOZEN_PROBE
  for (int mode = 0; mode <= 3; mode++) {
    I value = LLONG_MAX;
    for (auto &ls : policies)
      value = min(value, test(v, base, ls, mode));
    cout << mode << " " << value << endl;
  }
  return true;
#endif
  // The previous successful policy is a hint only. Even on a hit,
  // redetermine every charge and the forest for this specific mask.
  static map<pair<I, I>, pair<int, int>> hints;
  auto &hint = hints[{unweighted, app}];
  int length = policies.size();
  assert(length > 0 && length < 64);
#ifdef CONDITIONAL
#ifdef RECTANGLES
  vector<pair<I, int>> ranked;
#else
  int retry = 0;
  I retry_cost = LLONG_MAX;
#endif
#endif
  auto attempt = [&](int i, int k) {
    auto value = test(v, base, policies[i], k);
#ifdef CONDITIONAL
#ifdef RECTANGLES
    if (k == 1)
      ranked.emplace_back(value, i);
#else
    if (k == 1 && value < retry_cost)
      retry = i, retry_cost = value;
#endif
#endif
    if (value <= 0) {
      results[nn][i]++;
      hint = {i, k};
      return true;
    }
    best = min(best, value);
    return false;
  };
#ifdef RECTANGLES
  if (nn < 2 && hint.first < length && attempt(hint.first, hint.second))
#else
  if (hint.first < length && attempt(hint.first, hint.second))
#endif
    return true;
  int pick = 0;
  for (int i = 0; i < length; i++) {
    auto prev = best;
    if (attempt(i, 0))
      return true;
    if (best < prev)
      pick = i;
  }
  if (attempt(pick, 1) || attempt(pick, 4))
    return true;
  for (int i = 0; i < length; i++)
    if (i != pick && attempt(i, 1))
      return true;
#ifdef CONDITIONAL
#ifdef RECTANGLES
  if (nn == 2) {
    // At the last depth the hint was skipped. Rank each policy once.
    assert(ranked.size() == length);
    sort(ranked.begin(), ranked.end());
    for (int j = 0; j < min(8, length); ++j)
      if (attempt(ranked[j].second, 32))
        return true;
  }
#else
  if (nn == 2 && attempt(retry, 32))
    return true;
#endif
#endif
#endif
  limits[nn] = max(limits[nn], best);
  failed[nn]++;
  if (nn == 2)
    return false;
  bool ok = true;
  swp(nn);
  swp(nn + 1);
  for (int j = 0; j < bmod[nn]; j++)
    if (openAddr[nn][j]) {
#ifdef EXAMPLE109
      if (j != (nn ? 3 : 155))
        continue;
#endif
      chosen[nn] = j;
      if (!walk(v & ~sets(bmod[nn])[j], nn + 1)) {
        ok = false;
        break;
      }
    }
  swp(nn + 1);
  swp(nn);
  depth = nn;
  return ok;
}
#ifndef DOZEN_PROBE
int main(int argc, char **argv) {
#ifdef POWERS
  assert(argc == 4);
  loadPowers(argv[3]);
#else
  assert(argc == 3);
#endif
  read();
  readTransfers();
#ifdef DOZEN
  loadReplacement();
#endif
  prepare();
  for (int i = 0; i < 3; i++) {
    setGroups(R, i);
    swp(i);
  }
  swp(0);
  ifstream src(argv[1]);
  assert(src);
  int expected = atoi(argv[2]);
  string line;
  while (getline(src, line)) {
    istringstream in(line);
    I n, amount;
    int a, b;
    in >> n >> amount >> a >> b;
    B v = ~B();
    for (int m : C) {
      int i;
      assert(in >> i);
      assert(0 <= i && i < m);
      v &= ~sets(m)[i];
    }
    assert(n > 0 && amount > 0 && a >= 0 && b >= 0 && a <= 100 && b <= 100);
    if (!walk(v, 0, n, amount, a, b)) {
      cout << line << " " << chosen[0] << " " << chosen[1]
#ifdef EXAMPLE109
           << " " << limits[2]
#endif
           << endl;
    }
  }
  assert(src.eof() && visits[0] == expected);
  for (int j = 0; j < 3; j++) {
    assert(accumulate(results[j], results[j] + 64, 0LL) + failed[j] ==
           visits[j]);
    cout << j << " visited " << visits[j] << " failed " << failed[j] << endl;
  }
  return failed[2] ? 1 : 0;
}
#endif
