#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdio>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
constexpr int L = 5040, R = 16;
constexpr int C[R] = {4,  6,  10, 12, 16, 18, 30,  36,
                      40, 60, 28, 42, 70, 72, 112, 126};
I H, goal, delta;
int period[R + 1], pos[R];
using B = bitset<L>;
map<int, vector<B>> masks;
vector<B> &cols(int g) {
  auto &v = masks[g];
  if (v.empty()) {
    v.resize(g);
    for (int x = 0; x < L; x++)
      v[x % g].set(x);
  }
  return v;
}
struct Phase {
  I fee;
  const vector<B> *v;
};
vector<Phase> charges[R + 1];
struct Shell {
  I a, b;
  B mask{};
};
vector<Shell> rates;
struct Row {
  int g;
  B v[6]{};
};
vector<Row> grid;
struct Tag {
  int d;
  vector<pair<int, I>> coeff;
};
vector<Tag> tags;
vector<pair<B, int>> shifts, other;
void read_data() {
  int n;
  cin >> H >> goal >> delta >> n;
  vector<int> extras(n);
  for (auto &m : extras)
    cin >> m;
  for (int i = 0; i <= R; i++) {
    map<int, I> combined;
    auto add = [&](int m) {
      assert(H % lcm(m, L) == 0);
      combined[gcd(m, L)] += H / lcm(m, L);
    };
    for (int m : extras)
      add(m);
    for (int j = i; j < R; j++)
      add(C[j]);
    for (auto [g, z] : combined)
      charges[i].push_back({z, &cols(g)});
    if (i == 0)
      period[i] = 1;
    else
      period[i] = lcm(period[i - 1], C[i - 1]);
  }
  assert(period[R] == L);
  cin >> n;
  while (n--) {
    int g;
    I a, b;
    cin >> g >> a >> b;
    assert(a >= b && b >= 0);
    Shell s{a, b};
    for (int j = 0; j < L; j++)
      if (gcd(j, L) == g)
        s.mask.set(j);
    rates.push_back(s);
  }
  map<int, int> idx;
  for (int g = 1; g <= 840; g++)
    if (840 % g == 0) {
      Row r{g};
      idx[g] = grid.size();
      for (int j = 0; j < L; j++)
        if (gcd(j / 2, 8) * gcd(j / 3, 3) * gcd(j, 35) == g)
          r.v[j % 6].set(j);
      grid.push_back(r);
    }
  cin >> n;
  while (n--) {
    int d, m;
    cin >> d >> m;
    assert(d == 2 || d == 6);
    Tag u{d};
    while (m--) {
      int g;
      I t;
      cin >> g >> t;
      assert(t >= 0);
      u.coeff.emplace_back(idx.at(g), t);
    }
    tags.push_back(std::move(u));
  }
  assert(cin);
  for (auto [p, r] : vector<pair<int, int>>{
           {2, 2}, {2, 4}, {2, 8}, {3, 3}, {3, 1}, {5, 1}, {7, 1}, {2, 1}}) {
    int b = p;
    while (L % (b * p) == 0)
      b *= p;
    int off = 0;
    while (off % b != r)
      off += L / b;
    assert(off < L);
    for (int k = p - 1; k > 0; k--)
      for (int i = 0; i < k; i++) {
        B mask;
        for (int x = 0; x < L; x++)
          if (x / r % p == i)
            mask.set(x);
        shifts.emplace_back(mask, off);
        if (r > 1 || p > 3)
          other.emplace_back(mask, off);
      }
  }
}
inline B compress(B U, const vector<pair<B, int>> &op) {
  for (auto &[m, h] : op) {
    B z = U & m & ~((U >> h) | (U << (L - h)));
    U ^= z | (z << h) | (z >> (L - h));
  }
  return U;
}
constexpr pair<int, int> weights[] = {{18, 4},  {4, 18},  {25, 10}, {10, 25},
                                      {16, 0},  {0, 16},  {15, 15}, {22, 17},
                                      {17, 22}, {28, 18}, {18, 28}};
constexpr int W = size(weights);
I pay(B X, I *multi = nullptr) {
  I tot = 0;
  vector<array<int, 6>> prices(grid.size());
  for (int i = 0; i < grid.size(); i++)
    for (int j = 0; j < 6; j++)
      prices[i][j] = (X & grid[i].v[j]).count();
  for (auto &tag : tags) {
    I z[6] = {};
    for (auto [g, x] : tag.coeff) {
      for (int j = 0; j < 6; j++)
        z[j] += x * prices[g][j];
    }
    if (multi) {
      I e = tag.d == 2 ? z[0] + z[2] + z[4] : max({z[0], z[2], z[4], z[1]});
      for (int k = 0; k < W; k++) {
        auto [a, b] = weights[k];
        I z3 = z[3] * (100 - a), z5 = z[5] * (100 - b);
        I v = tag.d == 2 ? max(100 * e, z[1] * 100 + z3 + z5)
                         : max({100 * e, z3, z5});
        multi[k] += v;
      }
    }
    tot += tag.d == 2 ? max(z[0] + z[2] + z[4], z[1] + z[3] + z[5])
                      : *max_element(z, z + 6);
  }
  return tot;
}
bool weighted(B U, I need, int i, I *vals) {
  auto &rows = cols(6);
  int f3 = (~U & rows[3]).count(), f5 = (~U & rows[5]).count();
  for (int k = 0; k < W; k++) {
    auto [a, b] = weights[k];
    vals[k] += 100 * need + (a * f3 + b * f5) * (H / L);
  }
  B V = ~U, V3 = V & rows[3], V5 = V & rows[5];
  for (auto &entry : charges[i]) {
    int best[W] = {}, peak = 0;
    if (entry.v->size() % 6 == 0) {
      int high[6] = {}, e = 0, j = 0;
      for (auto &m : *entry.v) {
        int u = (m & V).count();
        high[j % 6] = max(high[j % 6], u);
        j++;
      }
      e = max({high[0], high[1], high[2], high[4]});
      peak = max({e, high[3], high[5]});
      for (int k = 0; k < W; k++) {
        auto [a, b] = weights[k];
        best[k] = max({100 * e, (100 - a) * high[3], (100 - b) * high[5]});
      }
    } else {
      for (auto &m : *entry.v) {
        int u = (m & V).count(), s = (m & V3).count(), t = (m & V5).count();
        peak = max(peak, u);
        for (int k = 0; k < W; k++) {
          auto [a, b] = weights[k];
          best[k] = max(best[k], 100 * u - a * s - b * t);
        }
      }
    }
    for (int k = 0; k < W; k++)
      vals[k] -= entry.fee * (100 * peak - best[k]);
    if (*min_element(vals, vals + W) <= 0)
      return true;
  }
  return false;
}
bool ok(int i, int a) {
  int d = gcd(C[i], period[i]);
  for (int p : {2, 3, 5, 7})
    for (int h = p; d % h == 0; h *= p) {
      unsigned mask = 0;
      for (int k = 0; k < i; k++)
        if (C[k] % h == 0)
          mask |= 1U << (pos[k] % h);
      if (mask & (1U << (a % h)))
        continue;
      for (int j = a % h - h / p; j >= 0; j -= h / p)
        if (!(mask & (1U << j)))
          return false;
    }
  return true;
}
I nodes = 0, local = 0, leaves = 0;
void search(int i, B U, I loss) {
  nodes++;
  I need = goal - loss;
  I vals[W] = {};
  bool active = false;
  for (auto &entry : charges[i]) {
    int low = L;
    for (auto &m : *entry.v) {
      low = min(low, int((m & U).count()));
      if (!low)
        break;
    }
    need -= entry.fee * low;
    if (need <= 0)
      return;
  }
  if (i >= 9) {
    B V = compress(U, shifts);
    I full = 0, part = 0;
    for (auto &s : rates) {
      int k = (V & s.mask).count();
      full += s.a * k;
      part += s.b * k;
    }
    if (full >= need)
      return;
    I save = full;
    if (i >= 10) {
      local++;
      active = i >= 11;
      save = max(save, part + delta -
                           pay(~compress(U, other), active ? vals : nullptr));
    }
    if (active && need > save && weighted(U, need - part - delta, i, vals))
      return;
    need -= save;
    if (need <= 0)
      return;
  }
  if (i == R) {
    leaves++;
    printf("%lld", need);
    int k = min_element(vals, vals + W) - vals;
    printf(" %lld %d %d", vals[k], weights[k].first, weights[k].second);
    for (int a : pos)
      printf(" %d", a);
    puts("");
    return;
  }
  int m = C[i], g = gcd(m, period[i]);
  auto &v = cols(m);
  I price[L];
  I low = H;
  for (int j = 0; j < g; j++) {
    price[j] = (H / L) * (U & v[j]).count();
    low = min(low, price[j]);
  }
  int best[W] = {};
  int sizes[W][126];
  if (active) {
    auto &rows = cols(6);
    B V = ~U;
    for (int j = 0; j < g; j++) {
      B x = V & v[j];
      int n = x.count(), a = (x & rows[3]).count(), b = (x & rows[5]).count();
      for (int k = 0; k < W; k++) {
        sizes[k][j] = 100 * n - weights[k].first * a - weights[k].second * b;
        best[k] = max(best[k], sizes[k][j]);
      }
    }
  }
  for (int j = 0; j < g; j++)
    if (price[j] - low < need && ok(i, j)) {
      bool eliminated = false;
      if (active)
        for (int k = 0; k < W; k++)
          if ((best[k] - sizes[k][j]) * (H / L) >= vals[k])
            eliminated = true;
      if (eliminated)
        continue;
      pos[i] = j;
      search(i + 1, U | v[j], loss + price[j]);
    }
}
int main() {
  read_data();
  search(0, B(), 0);
  fprintf(stderr, "visits %lld policies %lld residual %lld\n", nodes, local,
          leaves);
}
