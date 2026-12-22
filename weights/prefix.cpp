// Enumerate the normalized core through depth 16, with conditional forests.
// Input: same complete stream as branches/verify.cpp with DOZEN enabled.
// Output: branches/verify.cpp records, with no forest savings carried over.
#define REPLAY_LIBRARY
#include "../adaptive/replay.cpp"
#include <string_view>
#include <unordered_map>
using Cost = array<I, 6>;
#include "../branches/expanded.hpp"

using Layer = pair<int, B>;
#include "../dozen/combined.hpp"

using Key = array<unsigned char, 192>;
struct Entry {
  A prices{}, saved{};
};
struct Hash {
  size_t operator()(const Key &k) const {
    return hash<string_view>{}(
        string_view(reinterpret_cast<const char *>(k.data()), k.size()));
  }
};
unordered_map<Key, Entry, Hash> memo;

// A cache hit requires equality of all 32 x 6 compressed counts.
int payments(A &gap, B v, int depth) {
  B s = sortset(v, inner);
  Key cnt{};
  for (int i = 0; i < 32; i++)
    for (int r = 0; r < 6; r++)
      cnt[i * 6 + r] = (s & rows[i][r]).count();
  if (memo.size() >= 30000)
    memo.clear();
  auto [it, inserted] = memo.try_emplace(cnt);
  auto &result = it->second;
  if (inserted) {
    result.saved.fill(-1);
    for (auto &L : labels) {
      I pr[6] = {};
      for (auto [g, k] : L.weights)
        for (int r = 0; r < 6; r++)
          pr[r] += cnt[6 * g + r] * k;
      if (L.type == 6) {
        I e = max(max(pr[0], pr[1]), max(pr[2], pr[4])) * 100;
        for (int h = 0; h < n; h++)
          result.prices[h] += max(e, max(pr[3] * w[h][3], pr[5] * w[h][5]));
      } else {
        assert(L.type == 2);
        I e = (pr[0] + pr[2] + pr[4]) * 100;
        for (int h = 0; h < n; h++)
          result.prices[h] +=
              max(e, pr[1] * 100 + pr[3] * w[h][3] + pr[5] * w[h][5]);
      }
    }
  }
  for (int h = 0; h < (depth >= 11 ? n : 1); h++)
    gap[h] += result.prices[h];
  if (depth < 12)
    return 0;
  int best = min_element(gap.begin() + 1, gap.end()) - gap.begin();
  if (gap[best] <= 0 || gap[0] <= 0)
    return best;
  for (int h : {best, 0}) {
    if (result.saved[h] < 0) {
      vector<Cost> cells(rows.size());
      for (int i = 0; i < 32; i++)
        for (int r = 0; r < 6; r++)
          cells[i][r] = cnt[i * 6 + r] * w[h][r];
      // Compare with a fresh six-row tariff through 37. The old credit
      // was subtracted in explore(), so undo it before the replacement.
      I cost = 100 * (credit - replacementCredit);
      for (auto &L : highLabels) {
        Cost u{};
        for (auto [g, b] : L.weights)
          for (int r = 0; r < 6; r++)
            u[r] += b * cells[g][r];
        cost += L.type == 2 ? max(u[0] + u[2] + u[4], u[1] + u[3] + u[5])
                            : *max_element(u.begin(), u.end());
      }
      vector<I> bestFees(tariff::six.stages.size(), LLONG_MAX);
      tariff::six.apply(cells, 1, bestFees);
      cost += accumulate(bestFees.begin(), bestFees.end(), 0LL);
      result.saved[h] = max(0LL, result.prices[h] - cost);
    }
    gap[h] -= result.saved[h];
  }
  return best;
}

// The forest includes the remaining core and all 83 extra moduli.
constexpr int N = 83, firstDepth = 12, maxVertices = N + R - firstDepth;
struct Vertex {
  int m, d;
  I unit;
  struct Item {
    I loss;
    int a;
    bool operator<(const Item &o) const { return loss < o.loss; }
  };
  vector<Item> lst;
  int addr, congr, peak;
};
struct Edge {
  int i, j, g, rem, b, dx, dy;
  I unit;
};
struct Woods {
  vector<Vertex> t;
  vector<Edge> e;
  void init(int depth) {
    for (int i = depth; i < R; i++)
      add(C[i]);
    for (int j = 0; j < N; j++)
      add(rest[R][j]);
  }
  void add(int m) {
    int i = t.size(), d = gcd(m, Q);
    assert(i < maxVertices && H % lcm(m, Q) == 0 && d % 2 == 0);
    t.push_back({m, d, H / lcm(m, Q), {}, 0, 0, 0});
    for (int j = 0; j < i; j++) {
      auto &y = t[j];
      if (Q % gcd(m, y.m))
        continue;
      int g = gcd(d, y.d), rem = y.d / g, b = 0;
      while ((b * d) % y.d != g % y.d)
        b++;
      assert(H % lcm(lcm(Q, m), y.m) == 0);
      e.push_back({i, j, g, rem, b, d, y.d, H / lcm(lcm(Q, m), y.m)});
    }
  }
  I overlap(const Edge &x, int a, int b) {
    int delta = b - a;
    if (delta % x.g)
      return 0;
    int r = a + x.dx * ((x.rem + (delta / x.g * x.b) % x.rem) % x.rem);
    return x.unit * value(x.dx * x.rem, r);
  }
  int h;
  int value(int d, int a) {
    if (d % 6 == 0)
      return project(d)[a] * w[h][a % 6];
    int *p = project(d * 3);
    return p[a] * w[h][a % 6] + p[a + d] * w[h][(a + d) % 6] +
           p[a + 2 * d] * w[h][(a + 2 * d) % 6];
  }
  vector<pair<int, int>> adj[maxVertices];
  int parent[maxVertices];
  int findRoot(int i) {
    return i == parent[i] ? i : parent[i] = findRoot(parent[i]);
  }
  // Each state contains its own vertex loss and the optimum of every
  // processed subtree, conditional on its phase. All terms are nonnegative.
  void dp(int i, int p) {
    auto &v = t[i].lst;
    for (auto [j, k] : adj[i])
      if (j != p) {
        dp(j, i);
        auto &x = e[k];
        for (auto &u : v) {
          I best = cap;
          for (auto &z : t[j].lst) {
            if (z.loss >= best)
              break;
            I fee = i == x.i ? overlap(x, u.a, z.a) : overlap(x, z.a, u.a);
            best = min(best, z.loss + fee);
          }
          u.loss = min(cap, u.loss + best);
        }
      }
    sort(v.begin(), v.end());
  }
  vector<pair<I, int>> list;
  // Saturating at the positive deficit preserves the decision. Missing
  // states have vertex loss at least cap and may never decrease a minimum.
  I cap;
  void fillGroup(int i) {
    auto &s = t[i];
    if (!s.lst.empty())
      return;
    for (int j = 0; j < s.d; j++) {
      I loss = (s.peak - value(s.d, j)) * s.unit;
      if (loss < cap)
        s.lst.push_back({loss, j});
    }
    sort(s.lst.begin(), s.lst.end());
  }
  I forest(int wt, I limit, bool child, I *profile) {
    assert(limit > 0);
    cap = limit;
    h = wt;
    for (int i = 0; i < t.size(); i++) {
      auto &s = t[i];

      s.peak = -1;
      s.lst.clear();
      for (int j = 0; j < s.d; j++) {
        int z = value(s.d, j);
        if (z > s.peak) {
          s.peak = z;
          s.addr = j;
          s.congr = s.d;
        } else if (z == s.peak && s.congr != 1)
          s.congr = gcd(s.congr, j - s.addr);
      }
      parent[i] = i;
      adj[i].clear();
    }
    list.clear();
    for (int k = 0; k < e.size(); k++) {
      auto &x = e[k];
      auto &a = t[x.i], &b = t[x.j];
      // Different maximizing phases modulo the common divisor would
      // give a zero score. This filter affects only edge selection.
      if (a.congr % x.g || b.congr % x.g)
        continue;
      I best = min(cap, overlap(x, a.addr, b.addr));
      if (!best)
        continue;
      fillGroup(x.i);
      fillGroup(x.j);
      auto &u = t[x.i].lst, &v = t[x.j].lst;
      for (auto &a : u) {
        if (a.loss >= best)
          break;
        for (auto &b : v) {
          if (a.loss + b.loss >= best)
            break;
          best = min(best, a.loss + b.loss + overlap(x, a.a, b.a));
        }
      }
      if (best)
        list.emplace_back(best, k);
    }
    // Scores select edges only. The certificate uses the tree DP.
    sort(list.rbegin(), list.rend());
    for (auto [score, k] : list) {
      int i = e[k].i, j = e[k].j;
      if (findRoot(i) == findRoot(j))
        continue;
      parent[findRoot(i)] = findRoot(j);
      adj[i].emplace_back(j, k);
      adj[j].emplace_back(i, k);
    }
    // An edge with zero score can charge some phases of the next
    // modulus. Attaching isolated vertices to it preserves acyclicity.
    if (child)
      for (int k = 0; k < e.size(); k++) {
        auto &x = e[k];
        if (x.j || !adj[x.i].empty() || t[x.i].congr % x.g)
          continue;
        fillGroup(x.i);
        parent[x.i] = findRoot(0);
        adj[x.i].emplace_back(0, k);
        adj[0].emplace_back(x.i, k);
      }
    I ans = 0;
    for (int i = 0; i < t.size(); i++)
      if (parent[i] == i && !adj[i].empty() && (!child || findRoot(0) != i)) {
        dp(i, -1);
        ans += t[i].lst[0].loss;
        if (ans >= cap)
          return cap;
      }
    // The next core modulus is vertex 0. Its profile includes all other
    // components and its own phase loss, so no additional fee is added.
    if (child) {
      fillGroup(0);
      dp(0, -1);
      fill_n(profile, t[0].d, cap);
      for (auto &u : t[0].lst)
        profile[u.a] = min(cap, ans + u.loss);
      ans += t[0].lst[0].loss;
    }
    return ans;
  }
} tree[R + 1];

// Every modulus is even. For an odd prime the unused children of a
// residue may therefore be permuted independently on each parity. This
// acts on whole congruence classes, including future ones. Only digits
// modulo gcd(C[depth], period) are fixed before translation by period.
bool localCanonical(int depth, int a, int period) {
  for (int p : {2, 3, 5, 7})
    for (int e = p; C[depth] % e == 0; e *= p) {
      if (period % e)
        break;
      set<int> used;
      for (int j = 0; j < depth; j++)
        if (C[j] % e == 0 && (p == 2 || path[j] % 2 == a % 2))
          used.insert(path[j] % e);
      if (used.count(a % e))
        continue;
      int v = a % (e / p);
      while (used.count(v))
        v += e / p;
      if (a % e != v)
        return false;
    }
  return true;
}

void explore(B V, int depth, int period) {
  if (depth == 10 && split++ % pieces != bucket)
    return;
  fill(known, known + Q, false);
  known[Q] = true;
  for (int x = 0; x < Q; x++)
    ccount[Q][x] = V[x];

  nodes++;
  int hmain = 0;
  int count = depth >= 11 ? n : 1;
  auto fv = gains(V, count);
  A gap{}, childmax{};
  for (int h = 0; h < count; h++)
    gap[h] = base * 100 - fv[h] * (H / Q);
  map<int, A> cache;
  for (int m : rest[depth]) {
    int d = gcd(m, Q);
    assert(H % lcm(m, Q) == 0);
    I coeff = H / lcm(m, Q);
    if (!cache.count(d)) {
      A best{};

      int *s = project(d);
      if (!(d % 6)) {
        int peaks[6] = {};
        for (int j = 0; j < d; j++)
          peaks[j % 6] = max(peaks[j % 6], s[j]);
        for (int h = 0; h < count; h++)
          for (int r = 0; r < 6; r++)
            best[h] = max(best[h], I(peaks[r]) * w[h][r]);
      } else {
        assert(d % 2 == 0);
        int *t = project(d * 3);
        for (int j = 0; j < d; j++) {
          int r3 = 0, r5 = 0;
          for (int x = j; x < 3 * d; x += d) {
            if (x % 6 == 3)
              r3 = t[x];
            if (x % 6 == 5)
              r5 = t[x];
          }
          for (int h = 0; h < count; h++)
            best[h] = max(best[h], I(100 * (s[j] - r3 - r5) + w[h][3] * r3 +
                                     w[h][5] * r5));
        }
      }
      cache[d] = best;
    }
    for (int h = 0; h < count; h++)
      gap[h] += coeff * cache[d][h];
    if (depth < R && m == C[depth])
      childmax = cache[d];
  }
  if (*min_element(gap.begin(), gap.begin() + count) <= 0)
    return;
  if (depth >= 9) {
    B T = sortset(V, all);
    I f = 0, j = 0;
    for (auto &g : shell) {
      I k = (~T & g.mask).count();
      f += k * g.f;
      j += k * g.j;
    }
    I scalar = gap[0] - 100 * f;
    if (scalar <= 0)
      return;
    if (depth >= 10) {
      for (int h = 0; h < count; h++)
        gap[h] -= 100 * (credit + j);
      hmain = payments(gap, V, depth);
    }
    gap[0] = min(gap[0], scalar);
    if (*min_element(gap.begin(), gap.begin() + count) <= 0)
      return;
  }

  I prof[2][126];
  if (depth >= firstDepth) {
    if (tree[depth].forest(hmain, gap[hmain], depth < R, prof[1]) >= gap[hmain])
      return;
    if (tree[depth].forest(0, gap[0], depth < R, prof[0]) >= gap[0])
      return;
  }
  if (depth == R) {
    int h = min_element(gap.begin() + 1, gap.end()) - gap.begin();

    assert(gap[0] % 100 == 0);
    cout << (gap[0] / 100) << " " << gap[h] << " " << 100 - w[h][3] << " "
         << 100 - w[h][5];
    for (int i : path)
      cout << " " << i;
    cout << '\n';
    leaves++;
    return;
  }
  int m = C[depth];
  for (int a = 0; a < gcd(m, period); a++) {
    if (depth >= firstDepth &&
        (prof[0][a] >= gap[0] || prof[1][a] >= gap[hmain]))
      continue;
#ifdef EXAMPLE109
    constexpr int fixed[R] = {0,  1,  1, 6,  2,  3,  5,  10,
                              17, 47, 1, 21, 23, 22, 42, 45};
    if (a != fixed[depth])
      continue;
#endif
    if (!localCanonical(depth, a, period))
      continue;
    auto &Z = sets(m)[a];
    auto c = gains(V & Z, count);
    bool stop = false;
    for (int h = 0; h < count; h++)
      if (gap[h] <= (childmax[h] - c[h]) * (H / Q))
        stop = true;
    if (stop)
      continue;
    path[depth] = a;
    explore(V & ~Z, depth + 1, lcm(m, period));
  }
}
int main(int argc, char **argv) {
  assert(argc == 3);
  read();
  readTransfers();
  loadReplacement();
  assert(rows.size() == 32 && rest[R].size() == N);
  for (auto &row : rows)
    for (auto &cell : row)
      assert(cell.count() <= 255);
  for (int m : C)
    assert(m % 2 == 0 && m <= 126 && Q % m == 0);
  for (int j = firstDepth; j <= R; j++)
    tree[j].init(j);
  bucket = atoi(argv[1]);
  pieces = atoi(argv[2]);
  assert(0 <= bucket && bucket < pieces);
  explore(~B(), 0, 1);
  cerr << nodes << " " << leaves << endl;
}
