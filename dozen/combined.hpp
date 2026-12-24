#include "tariff.hpp"

vector<array<B, 12>> rows12;
vector<Move> inner12;
I replacementCredit;
vector<Label> highLabels;

void loadReplacement() {
  assert(H == 16003008000000000LL && rows.size() == 32);
  inner12 = inner;
  inner12.erase(inner12.begin());
  map<int, int> idx, idx6;
  for (int x = 0; x < Q; x++) {
    int g = gcd(x / 4, 4) * gcd(x / 3, 3) * gcd(x, 35);
    if (!idx.count(g)) {
      idx[g] = rows12.size();
      rows12.push_back({});
    }
    rows12[idx.at(g)][x % 12].set(x);
    g = gcd(x / 2, 8) * gcd(x / 3, 3) * gcd(x, 35);
    if (!idx6.count(g)) {
      int i = idx6.size();
      idx6[g] = i;
    }
    assert(rows[idx6[g]][x % 6].test(x));
  }
  assert(rows12.size() == 24);
  int n;
  assert(cin >> replacementCredit >> n);
  for (int i = 0; i < n; i++) {
    int d, m;
    assert(cin >> d >> m);
    assert(d == 6 || d == 2);
    Label label{d, {}};
    for (int j = 0; j < m; j++) {
      int g;
      I k;
      assert(cin >> g >> k);
      label.weights.emplace_back(idx6.at(g), k);
    }
    highLabels.push_back(label);
  }
  tariff::read();
  assert(tariff::six.stages.size() == 8);
}

#ifdef POWERS
tariff::Family<6> more6;
tariff::Family<12> more12;
void loadPowers(const char *file) {
  ifstream f(file);
  assert(f);
  tariff::Numbers nums(f);
  more6.read(nums);
  more12.read(nums);
  assert(more6.stages.size() == more12.stages.size());
}
#endif

I rowFees(const vector<Cost> &cells, const vector<array<I, 12>> &z, int k) {
  using Key = tuple<vector<Cost>, vector<array<I, 12>>, int>;
  static map<Key, I> cache;
  if (cache.size() >= 8192)
    cache.clear();
  auto [it, fresh] = cache.try_emplace(make_tuple(cells, z, k));
  if (fresh) {
    I cost = 100 * (credit - replacementCredit);
    for (auto &L : highLabels) {
      Cost u{};
      for (auto [g, b] : L.weights)
        for (int r = 0; r < 6; r++)
          u[r] += b * cells[g][r];
      cost += L.type == 2 ? max(u[0] + u[2] + u[4], u[1] + u[3] + u[5])
                          : *max_element(u.begin(), u.end());
    }
    it->second = cost + tariff::fee(cells, z, k);
#ifdef POWERS
    vector<I> best(more6.stages.size(), LLONG_MAX);
    more6.apply(cells, k, best);
    more12.apply(z, k, best);
    it->second += accumulate(best.begin(), best.end(), 0LL);
#endif
  }
  return it->second;
}

// test() starts with the old uniform credit already subtracted.
// Undo it and take the new payment net of the new credit.
I replaceFees(const vector<Layer> &ls, const vector<Cost> &cells, int k) {
  vector<array<I, 12>> z(24);
  for (auto &[w, Y] : ls)
    if (w) {
      B T = sortset(Y, inner12);
      for (int j = 0; j < 24; j++)
        for (int r = 0; r < 12; r++)
          z[j][r] += w * (T & rows12[j][r]).count();
    }
  return rowFees(cells, z, k);
}
