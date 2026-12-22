#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using I = long long;
constexpr int Q = 5040, R = 16, n = 12;
constexpr int C[] = {4,  6,  10, 12, 16, 18, 30,  36,
                     40, 60, 28, 42, 70, 72, 112, 126};
constexpr int w[n][6] = {
    {100, 100, 100, 100, 100, 100}, {100, 100, 100, 82, 100, 96},
    {100, 100, 100, 96, 100, 82},   {100, 100, 100, 75, 100, 90},
    {100, 100, 100, 90, 100, 75},   {100, 100, 100, 84, 100, 100},
    {100, 100, 100, 100, 100, 84},  {100, 100, 100, 85, 100, 85},
    {100, 100, 100, 78, 100, 83},   {100, 100, 100, 83, 100, 78},
    {100, 100, 100, 72, 100, 82},   {100, 100, 100, 82, 100, 72}};
using B = bitset<Q>;
using A = array<I, n>;
map<int, vector<B>> masks;
vector<B> &sets(int d) {
  if (masks[d].empty()) {
    masks[d].resize(d);
    for (int x = 0; x < Q; x++)
      masks[d][x % d].set(x);
  }
  return masks[d];
}
struct Move {
  B high;
  int h;
};
vector<Move> inner, all;
B sortset(B S, vector<Move> &net) {
  for (auto &m : net) {
    B from = S & m.high;
    B to = (from >> m.h) | (from << (Q - m.h));
    to &= ~S;
    S |= to;
    S &= ~((to << m.h) | (to >> (Q - m.h)));
  }
  return S;
}
I H, base, credit, allcost;
struct Shell {
  B mask;
  I f, j;
};
struct Label {
  int type;
  vector<pair<int, I>> weights;
};
vector<Shell> shell;
vector<Label> labels;
vector<array<B, 6>> rows;
vector<int> rest[R + 1];
int path[R];
long long nodes = 0, leaves = 0;
void read() {
  I goal;
  int l;
  cin >> H >> goal >> credit >> l;
  base = H + goal;
  for (int i = 0; i < l; i++) {
    int m;
    cin >> m;
    rest[R].push_back(m);
    base -= H / m;
  }
  for (int i = R - 1; i >= 0; i--) {
    base -= H / C[i];
    rest[i] = rest[i + 1];
    rest[i].push_back(C[i]);
  }
  cin >> l;
  for (int i = 0; i < l; i++) {
    int k;
    I a, b;
    cin >> k >> a >> b;
    B f;
    for (int j = 0; j < Q; j++)
      if (gcd(Q, j) == k)
        f.set(j);
    shell.push_back({f, a, b});
  }
  map<int, int> idx;
  for (int x = 0; x < Q; x++) {
    int u = (x % 16) / 2, v = (x % 9) / 3;
    int g = gcd(8, u) * gcd(3, v) * gcd(35, x);
    if (!idx.count(g)) {
      idx[g] = rows.size();
      rows.push_back({});
    }
    rows[idx.at(g)][x % 6].set(x);
  }
  cin >> l;
  for (int i = 0; i < l; i++) {
    int d, m;
    cin >> d >> m;
    Label t{d, {}};
    for (int j = 0; j < m; j++) {
      int g;
      I v;
      cin >> g >> v;
      t.weights.emplace_back(idx.at(g), v);
    }
    labels.push_back(t);
  }
  for (auto [b, r] : vector<pair<int, int>>{{16, 2},
                                            {16, 4},
                                            {16, 8},
                                            {9, 3},
                                            {9, 1},
                                            {5, 1},
                                            {7, 1},
                                            {16, 1}}) {
    int p = b == 16 ? 2 : b == 9 ? 3 : b, h = 0;
    while (h % b != r)
      h += Q / b;
    for (int end = 1; end < p; end++)
      for (int dig = end; dig >= 1; dig--) {
        B high;
        for (int x = 0; x < Q; x++)
          if (((x % b) / r) % p == dig)
            high.set(x);
        all.push_back({high, h});
        if (r > 1 || p > 3)
          inner.push_back({high, h});
      }
  }
}
bool canonical(int depth, int a) {
  for (int p : {2, 3, 5, 7})
    for (int e = p; C[depth] % e == 0; e *= p) {
      set<int> used;
      for (int j = 0; j < depth; j++)
        if (C[j] % e == 0)
          used.insert(path[j] % e);
      if (used.empty())
        break;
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
A gains(B V, int count) {
  A z{};
  int s3 = (V & sets(6)[3]).count(), s5 = (V & sets(6)[5]).count(),
      total = V.count();
  for (int h = 0; h < count; h++)
    z[h] = 100 * (total - s3 - s5) + s3 * w[h][3] + s5 * w[h][5];
  return z;
}

int split = 0, bucket = 0, pieces = 1;
int ccount[Q + 1][Q];
bool known[Q + 1];
int *project(int d) {
  if (!known[d]) {
    int p = 2;
    while ((Q / d) % p)
      p++;
    int *sub = project(d * p);
    for (int j = 0; j < d; j++)
      ccount[d][j] = sub[j];
    for (int k = 1; k < p; k++)
      for (int j = 0; j < d; j++)
        ccount[d][j] += sub[k * d + j];
    known[d] = true;
  }
  return ccount[d];
}
#ifdef BRANCH_TRANSFERS
#include "../branches/prefix.hpp"
#endif
void visit(B V, int depth, int period) {
  if (depth == 10 && split++ % pieces != bucket)
    return;
  fill(known, known + Q, false);
  known[Q] = true;
  for (int x = 0; x < Q; x++)
    ccount[Q][x] = V[x];

  nodes++;
  int count = depth >= 11 ? n : 1;
  auto fv = gains(V, count);
  A gap{}, childmax{};
  for (int h = 0; h < count; h++)
    gap[h] = base * 100 - fv[h] * (H / Q);
  map<int, A> cache;
  for (int m : rest[depth]) {
    int d = gcd(m, Q);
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
      B S = sortset(V, inner);
      vector<array<int, 6>> cnt(rows.size());
      for (int i = 0; i < rows.size(); i++)
        for (int r = 0; r < 6; r++)
          cnt[i][r] = (S & rows[i][r]).count();
      for (int h = 0; h < count; h++)
        gap[h] -= 100 * (credit + j);
      for (auto &L : labels) {
        I pr[6] = {};
        for (auto [g, k] : L.weights)
          for (int r = 0; r < 6; r++)
            pr[r] += cnt[g][r] * k;
        for (int h = 0; h < count; h++) {
          I opt = 0;
          for (int b = 0; b < L.type; b++) {
            I s = 0;
            for (int r = b; r < 6; r += L.type)
              s += pr[r] * w[h][r];
            opt = max(opt, s);
          }
          gap[h] += opt;
        }
      }
#ifdef BRANCH_TRANSFERS
      if (depth >= 12)
        strengthen(gap, cnt);
#endif
    }
    gap[0] = min(gap[0], scalar);
    if (*min_element(gap.begin(), gap.begin() + count) <= 0)
      return;
  }
  if (depth == R) {
    int h = min_element(gap.begin() + 1, gap.end()) - gap.begin();
    assert(gap[0] % 100 == 0);
    cout << (gap[0] / 100) << " " << gap[h] << " " << 100 - w[h][3] << " "
         << 100 - w[h][5];
    for (int i : path)
      cout << " " << i;
    cout << endl;
    leaves++;
    return;
  }
  int m = C[depth];
  for (int a = 0; a < gcd(m, period); a++) {
    if (!canonical(depth, a))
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
    visit(V & ~Z, depth + 1, lcm(m, period));
  }
}
#ifndef REPLAY_LIBRARY
int main(int argc, char **argv) {
  read();
#ifdef BRANCH_TRANSFERS
  readTransfers();
#endif
  bucket = atoi(argv[1]);
  pieces = atoi(argv[2]);
  visit(~B(), 0, 1);
  cerr << nodes << " " << leaves << endl;
}
#endif
