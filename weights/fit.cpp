// Single-branch experiment. Search directions use a selected six-row
// tariff and a forest chosen at rounded weights. Only test() at the
// resulting integer layers certifies a cost. No global optimum is asserted.
#define DOZEN
#define DOZEN_PROBE
#define POWERS
#include "../branches/verify.cpp"
#include <cmath>

#include <iomanip>
using D = double;
using Vec = array<D, Q>;
using Matrix = array<array<D, 6>, 32>;
int gid[Q];
vector<pair<int, int>> net;
using Table = tariff::Family<6>::Table;
struct Bill {
  const Table *t;
  array<int, 6> perm;
};
vector<Bill> bills;
D unit;
array<int, Q> compressed(const Vec &v) {
  array<int, Q> z;
  iota(z.begin(), z.end(), 0);
  for (auto [i, j] : net)
    if (v[z[i]] < v[z[j]])
      swap(z[i], z[j]);
  return z;
}
Matrix cells(const Vec &v, const array<int, Q> &z) {
  Matrix m{};
  for (int x = 0; x < Q; x++)
    m[gid[x]][x % 6] += v[z[x]];
  return m;
}
void pick(const Matrix &m) {
  bills.clear();
  for (auto fam : {&tariff::six, &more6})
    for (auto &s : fam->stages) {
      D best = 1e30;
      Bill chosen{};
      vector<Cost> cc(32);
      array<int, 6> p{0, 1, 2, 3, 4, 5};
      for (auto &t : s.tables) {
        array<int, 3> a{0, 2, 4};
        do {
          array<int, 3> b{1, 3, 5};
          do {
            for (int r = 0; r < 3; r++)
              p[r * 2] = a[r], p[r * 2 + 1] = b[r];
            for (int g = 0; g < 32; g++)
              for (int r = 0; r < 6; r++)
                cc[g][r] = llround(100 * m[g][p[r]]);
            auto f = t.pay(cc);
            if (f < best)
              best = f, chosen = {&t, p};
          } while (next_permutation(b.begin(), b.end()));
        } while (next_permutation(a.begin(), a.end()));
      }
      bills.push_back(chosen);
    }
}
using Scores = array<D, 6>;
D price(const Matrix &m, Matrix &delta) {
  D total = 0;
  for (auto &L : highLabels) {
    Scores s{};
    for (auto [g, k] : L.weights)
      for (int r = 0; r < 6; r++)
        s[r % L.type] += m[g][r] * k;
    int winner = max_element(s.begin(), s.begin() + L.type) - s.begin();
    total += s[winner];
    for (auto [g, k] : L.weights)
      for (int r = winner; r < 6; r += L.type)
        delta[g][r] += k;
  }
  for (auto [t, p] : bills)
    for (auto &col : t->columns) {
      Scores s{};
      for (int j = col.start; j < col.end; j++) {
        auto &e = t->coeff[j];
        for (int r = 0; r < 6; r++)
          s[r % col.d] += m[e.g][p[r]] * e.rate[r];
      }
      int winner = max_element(s.begin(), s.begin() + col.d) - s.begin();
      total += s[winner];
      for (int j = col.start; j < col.end; j++) {
        auto &e = t->coeff[j];
        for (int r = winner; r < 6; r += col.d)
          delta[e.g][p[r]] += e.rate[r];
      }
    }
  return total / unit;
}
B survivor;
D overhead;
void assignBest(int i, int p, int addr, Vec &grad) {
  auto &g = groups[i];
  for (int x = addr; x < Q; x += g.d)
    grad[x] += D(g.coeff) / unit;
  for (auto [j, k] : adj[i])
    if (j != p) {
      auto &e = edges[k];
      I best = LLONG_MAX;
      int winner = -1;
      for (auto &t : groups[j].v) {
        if (t.gap >= best)
          break;
        I cost = t.gap + (i == e.i ? pairfee(e, addr, t.addr)
                                   : pairfee(e, t.addr, addr));
        if (cost < best)
          best = cost, winner = t.addr;
      }
      assert(winner >= 0);
      auto d = groups[j].d;
      for (int x = addr; x < Q; x += g.d)
        if (x % d == winner)
          grad[x] -= D(e.unit) / unit;
      assignBest(j, i, winner, grad);
    }
}
void fillGrad(const Vec &w, Vec &grad) {
  for (int x = 0; x < Q; x++)
    counts[0][x] = lround(500 * w[x]);
  projectAll();
  forest(1);
  for (int i = 0; i < groups.size(); i++)
    if (root(i) == i)
      assignBest(i, -1, adj[i].empty() ? groups[i].mn : groups[i].v[0].addr,
                 grad);
}

D gradient(const Vec &w, Vec &grad, bool repick) {
  auto z = compressed(w);
  auto m = cells(w, z);
  if (repick)
    pick(m);
  Matrix b{};
  price(m, b);
  for (int j = 0; j < Q; j++) {
    grad[z[j]] = b[gid[j]][j % 6] / unit - 1;
  }
  fillGrad(w, grad);
  auto cost = overhead + inner_product(w.begin(), w.end(), grad.begin(), 0.);
  return cost / Q;
}
void solve(int count) {
  for (int g = 0; g < 32; g++)
    for (int x = 0; x < Q; x++)
      if (rows[g][x % 6].test(x))
        gid[x] = g;
  for (auto &m : inner)
    for (int x = 0; x < Q; x++)
      if (m.high[x])
        net.push_back({(x + Q - m.h) % Q, x});
  unit = H / Q;
  overhead = D(base - replacementCredit) / unit;
  for (auto fam : {&tariff::six, &more6})
    for (auto &s : fam->stages)
      overhead -= s.credit / unit;
  Vec w{}, g{}, ema{}, wbest{};
  for (int x = 0; x < Q; x++)
    w[x] = survivor[x];
  D best = 100;
  Vec avg = w;
  for (int j = 0; j <= count; j++) {
    D f = gradient(w, g, j == 0);
    if (f < best)
      best = f, wbest = w;
    for (int x = 0; x < Q; x++)
      avg[x] = .93 * avg[x] + .07 * w[x];
    if (j % 25 == 0) {
      Vec dummy;
      D h = gradient(avg, dummy, 0);
      if (h < best)
        best = h, wbest = avg;
    }
    if (j == count) {
      vector<Layer> ls;
      for (int level = 1; level <= 100; level++) {
        B mask;
        for (int x = 0; x < Q; x++)
          if (round(100 * wbest[x]) >= level)
            mask.set(x);
        if (mask.none())
          break;
        if (ls.size() && ls.back().second == mask)
          ls.back().first++;
        else
          ls.push_back({1, mask});
      }
      auto exact = test(survivor, baseline(survivor), ls, 3);
      cout << "steps " << j << " layers " << ls.size() << " exact " << exact
           << " scaled " << setprecision(12) << D(exact) / (100 * H) << endl;
    }
    for (int x = 0; x < Q; x++)
      if (survivor[x]) {
        ema[x] = .8 * ema[x] + .2 * g[x];
        w[x] = min(
            1., max(0., w[x] - 0.015 * pow(1. - .998 * j / count, 2) * ema[x]));
      }
  }
}
int main(int argc, char **argv) {
  assert(argc == 3);
  read();
  readTransfers();
  loadReplacement();
  loadPowers(argv[1]);
  prepare();
  setGroups(R, 2);
  depth = 2;
  constexpr int where[R] = {0,  1,  1, 6,  2,  3,  5,   9,
                            27, 17, 2, 28, 63, 46, 106, 94};
  survivor = ~B();
  for (int i = 0; i < R; i++)
    survivor &= ~sets(C[i])[where[i]];
  survivor &= ~sets(180)[63] & ~sets(210)[23];
  walk(survivor, 2);
  if (atoi(argv[2]) > 0)
    solve(atoi(argv[2]));
}
