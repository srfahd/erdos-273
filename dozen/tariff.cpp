// Tariffs for six or twelve rows. Default: first digit. With POWERS:
// the joint block of all later digits, conditional on the first.
// The input gives a count and that many pairs of reference matrices,
// in first-occurrence shell order. Each matrix is in hundredths and
// has shape 32 x 6 or 24 x 12. References may be chosen arbitrarily.
#ifdef NDEBUG
#error Enable assertions for the tariff verifier
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
constexpr int Q = 5040;
namespace lp {
using i64 = I;
using big = __int128;
const i64 S = 1000000000000000000LL;
constexpr int NR = 12;
constexpr int ps[] = {2,  3,  5,  7,  11, 13, 17, 19, 23, 29, 31, 37, 41,
                      43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97};
constexpr int as[] = {100, 100, 100, 100, 157, 162, 170, 174, 191,
                      193, 194, 212, 214, 234, 244, 268, 251, 260,
                      268, 268, 268, 268, 268, 268, 268};
constexpr int bs[] = {100, 100, 100, 100, 158, 164, 157, 152, 166,
                      193, 194, 228, 246, 257, 260, 265, 200, 203,
                      240, 240, 240, 240, 240, 240, 240};
i64 down(big x, big y) {
  assert(x >= 0 && y > 0);
  big a = x / y;
  assert(a <= numeric_limits<i64>::max());
  return i64(a);
}
i64 up(big x, big y) { return down(x + y - 1, y); }
const vector<int> type = {2, 4, 6, 12};
constexpr int ntype = 4;
vector<int> labels;
using Vec = array<i64, NR>;
int iters;
struct Tag {
  i64 cap;
  int key;
};
struct Node {
  Vec factor{};
  i64 L;
  vector<Tag> m;
};
using Real = double;
using Arr = array<Real, NR>;
struct Input {
  int id;
  i64 cap;
  Real z, h, beta;
};
struct RowNode {
  int row, idx;
  i64 target;
  vector<Input> edges;
};
// Adapted from reduction/twelve/twelve.cpp. Include the fixed contributions
// of large states when proposing a payment vector for each small state.
vector<RowNode> water(vector<Node> &nodes, int groups, i64 D,
                      const vector<Vec> &fixed) {
  vector<RowNode> data;
  vector<Arr> capacity(groups);

  for (auto &u : nodes)
    for (int r : labels) {
      auto f = u.factor[r];
      if (!f)
        continue;
      RowNode a;
      a.row = r;
      a.idx = &u - nodes.data();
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

  // Propose real fractions. Neither convergence nor optimality is assumed.
  for (int step = 1; step <= iters; step++) {
    Real delta =
             0.07 * std::min(1.0, double(iters - step + 2) * 2 / (iters + 1)),
         momentum = (step - 1.0) / (step + 2);

    for (int i = 0; i < groups; i++)
      for (int r = 0; r < 12; r++)
        sums[i][r] = fixed[i][r];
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

      for (auto &e : u.edges) {
        Real w = max(0.0, min(1.0, e.beta + offset));
        e.z = w + (w - e.h) * momentum;
        e.h = w;
      }
    }
  }
  return data;
}

bool composite(I n) {
  for (int p : ps)
    if (n % p == 0 && n != p)
      return true;
  for (int p : {101, 103, 107, 109, 113, 127})
    if (n % p == 0 && n != p)
      return true;
  I x = 2, y = 1;
  for (I t = n - 1; t; t >>= 1) {
    if (t & 1)
      y = (big)x * y % n;
    x = (big)x * x % n;
  }
  return y != 1;
}
struct Smooth {
  I t, w;
  array<I, 4> count;
};
vector<Smooth> terms;
int gid[841], ng, m;
I denom[32];
struct Problem {
  I q, denom, cred = 0;
  int keys, low;
  vector<array<array<I, 2>, 32>> fixed;
  vector<Node> nodes;
  vector<pair<int, I>> weights;
};
vector<Problem> problems;
// Downward-rounded probability of T=t. At most 64 factors are applied.
void build(int i, int j, I n, I w, I M) {
  if (i == j) {
    terms.push_back({n, w, {}});
    return;
  }
  I p = ps[i];
  for (int k = 0;; k++) {
    I a = k == 0 ? as[i] : k == 1 ? bs[i] : 100;
    build(i + 1, j, n, down(big(w) * (100 * p - a), 100 * p), M);
    if (n > M / p)
      break;
    w = down(big(w) * a, 100 * p);
    n *= p;
  }
}
void prepare(int rows, int last, I M, int J, int K, int steps) {
  m = rows;
  iters = steps;
  problems.clear();
  fill_n(gid, 841, -1);
  fill_n(denom, 32, 0);
  ng = 0;
  for (int x = 0; x < Q; x++) {
    int g = gcd(x / (m / 3), 48 / m) * gcd(x / 3, 3) * gcd(x, 35);
    if (gid[g] < 0)
      gid[g] = ng++;
    denom[gid[g]]++;
  }
  assert(ng == (m == 6 ? 32 : 24));
  assert(0 < K && K <= J && J <= M && M <= 400000000000LL / m && last <= 37);
  for (int j = 4; j < size(ps) && ps[j] <= last; j++) {
    I q = ps[j];
#ifdef POWERS
    I a = bs[j];
    I power = q;
    while (power <= 100000000 / q)
      power *= q;
    I R = power * (q - 1), D = 100 * R;
    auto capacity = [&](I n) {
      I cap = power;
      for (I e = q * q; e <= power && n <= 10000000000000000LL / e; e *= q)
        if (composite(n * e + 1))
          cap -= R * q / e;
      assert(cap >= 0);
      return cap;
    };
#else
    I a = as[j], R = q, D = 100 * R;
    auto capacity = [&](I n) -> I { return !composite(n * q + 1); };
#endif
    terms.clear();
    build(0, j, 1, S, M);
    sort(terms.begin(), terms.end(),
         [](auto &x, auto &y) { return x.t < y.t; });
    vector<Smooth> small;
    for (auto &t : terms) {
      for (int k = 0; k < 4; k++)
        t.count[k] = m % type[k] == 0 && gcd(t.t, I(m / type[k])) == 1
                         ? capacity(I(type[k]) * t.t)
                         : 0;
#ifdef POWERS
      t.w = down(big(t.w) * as[j], 100 * q);
#endif
      if (t.t <= K)
        small.push_back(t);
    }
    for (int h = 0; h < j; h++) {
      int p = ps[h], i = 0;
      for (auto &t : terms)
        if (t.t % p == 0) {
          while (terms[i].t < t.t / p)
            i++;
          assert(terms[i].t == t.t / p);
          for (int k = 0; k < 4; k++)
            t.count[k] += terms[i].count[k];
        }
    }
    Problem pp;
    pp.q = q;
    pp.denom = D;
    pp.keys = small.size();
    pp.low = 4 * pp.keys;
    pp.fixed.resize(pp.low + 4);

    for (auto &t : terms) {
      auto L = [&](I n) { return max(0LL, a * n - (a - 100) * R); };
      auto [u, v, w, x] = t.count;
      I due = L(u + v + w + x);
      if (!due)
        continue;
      int g = gid[gcd(t.t, I(Q / m))];
      assert(0 <= g && g < ng);
      // With m=6, v=x=0 and the numerator reduces to 2L(u+w)+4L(u).
      // Each credit rounds down. Terms omitted above M receive no credit.
      I credit =
          down(big(t.w) * (due + L(u + w) + 2 * L(u + v) + 2 * L(u)), 12 * D);
      pp.cred += credit;
      if (t.t <= J) {
        Node nn;
        nn.L = due;
        for (int id = 0; id < small.size() && small[id].t <= t.t; id++)
          if (t.t % small[id].t == 0)
            for (int k = 0; k < 4; k++)
              if (small[id].count[k]) {
                nn.m.push_back({a * small[id].count[k], 4 * id + k});
                t.count[k] -= small[id].count[k];
              }
        for (int k = 0; k < 4; k++) {
          assert(t.count[k] >= 0);
          // Pool untracked labels for one state and type only. Each
          // share is proportional to capacity in every row.
          if (t.count[k])
            nn.m.push_back({I(a) * t.count[k], 4 * pp.keys + k});
        }
        pp.keys++;
        pp.nodes.push_back(std::move(nn));
        pp.weights.push_back({g, t.w + 64});
      } else {

        // Large states use fixed order 12,6,4,2 or 12,4,6,2.
        // The large-state rules do not depend on the row, so untracked
        // payments can be pooled by shell and type.
        I rem[2] = {due, due};
        I due2[2][4] = {};
        for (int s = 0; s < 2; s++) {
          for (int h = 3; h >= 0; h--) {
            int k = s && (h == 1 || h == 2) ? 3 - h : h;
            due2[s][k] = min(rem[s], I(a) * t.count[k]);
            rem[s] -= due2[s][k];
          }
          assert(rem[s] == 0);
        }
        for (int id = 0; id < small.size() && small[id].t <= t.t; id++)
          if (t.t % small[id].t == 0)
            for (int k = 0; k < 4; k++)
              if (small[id].count[k]) {
                t.count[k] -= small[id].count[k];
                for (int s = 0; s < 2; s++) {
                  I pay = min(I(a) * small[id].count[k], due2[s][k]);
                  pp.fixed[4 * id + k][g][s] += up(big(t.w + 64) * pay, D);
                  due2[s][k] -= pay;
                }
              }
        for (int k = 0; k < 4; k++)
          for (int s = 0; s < 2; s++) {
            assert(0 <= due2[s][k] && due2[s][k] <= I(a) * t.count[k]);
            pp.fixed[pp.low + k][g][s] += up(big(t.w + 64) * due2[s][k], D);
          }
      }
    }
    problems.push_back(std::move(pp));
  }
}
using Cells = array<Vec, 32>;

I scale = 16003008000000000LL;
#ifdef POWERS
constexpr I F = 10000;
#else
constexpr I F = 1000000;
#endif
void emit(Problem &p, const Cells &cells) {
  I D = p.denom;
  labels.clear();
  for (int r = 0; r < m; r++)
    labels.push_back(r);
  array<array<I, 4>, 32> peaks{};
  for (int g = 0; g < ng; g++)
    for (int k = 0; k < 4; k++) {
      Vec sums{};
      for (int r : labels)
        sums[r % type[k]] += cells[g][r];
      peaks[g][k] = *max_element(sums.begin(), sums.end());
    }
  vector<Vec> fixed(4 * p.keys);
  vector<map<int, Vec>> table(4 * p.keys + 32 * 4);
  for (int g = 0; g < ng; g++) {
    int s = peaks[g][1] < peaks[g][2];
    for (int k = 0; k < 4; k++) {
      I u = p.fixed[p.low + k][g][s];
      if (u)
        table[4 * p.keys + 4 * g + k][g].fill(u);
    }
    for (int id = 0; id < p.low; id++)
      if (p.fixed[id][g][s]) {
        int d = type[id % 4];
        for (int r : labels) {
          fixed[id][r % d] +=
              up(big(p.fixed[id][g][s]) * cells[g][r], 100 * denom[g]);
          table[id][g][r] += p.fixed[id][g][s];
        }
      }
  }
  for (int i = 0; i < p.nodes.size(); i++) {
    auto [g, w] = p.weights[i];
    for (int r : labels)
      p.nodes[i].factor[r] = up(big(w) * max(1LL, cells[g][r]), 100 * denom[g]);
  }
  auto rows = water(p.nodes, 4 * p.keys, D, fixed);
  vector<array<bool, 12>> seen(p.nodes.size());
  // Convert the proposals to exact payments of 1/(D F) per unit.
  for (auto &row : rows) {
    int i = row.idx, r = row.row;
    auto &n = p.nodes[i];
    auto [g, w] = p.weights[i];
    assert(!seen[i][r]);
    seen[i][r] = true;
    I need = n.L * F;
    vector<I> pay(n.m.size());
    size_t j = 0;
    for (int k = 0; k < n.m.size(); k++) {
      auto t = n.m[k];
      if (j == row.edges.size() || row.edges[j].id != t.key)
        continue;
      auto &e = row.edges[j++];
      assert(isfinite(e.h) && e.h >= 0 && e.h <= 1);
      I x = min(t.cap, n.L) * F;
      pay[k] = min({need, I(e.h * x), x});
      need -= pay[k];
    }
    assert(j == row.edges.size());
    // Repair all deficits, then combine rounded-up payments by shell.
    for (int k = 0; k < n.m.size(); k++) {
      auto t = n.m[k];
      I u = min(need, t.cap * F - pay[k]);
      pay[k] += u;
      need -= u;
      assert(0 <= pay[k] && pay[k] <= t.cap * F);
      if (pay[k])
        table[t.key][g][r] += up(big(w) * pay[k], D * F);
    }
    assert(!need);
  }
  for (auto &row : seen)
    for (int r = 0; r < m; r++)
      assert(row[r]);
  int size = 0;
  for (auto &z : table)
    size += !z.empty();
  cout << size << '\n';
  for (int i = 0; i < table.size(); i++)
    if (!table[i].empty()) {
      cout << type[i % 4] << " " << table[i].size();
      for (auto &[g, vec] : table[i]) {
        cout << " " << g;
        for (int r = 0; r < m; r++)
          cout << " " << up(big(vec[r]) * scale, big(denom[g]) * S);
      }
      cout << "\n";
    }
}

} // namespace lp
// Arguments: largest prime, state bound M, optimized bound J,
// largest individually tracked cofactor index K, gradient iterations.
int main(int argc, char **argv) {
  using namespace lp;
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  assert(argc == 6);
  int n;
  assert(cin >> n && n > 0);
  vector<array<Cells, 2>> refs(n);
  for (auto &x : refs)
    for (int h = 0; h < 2; h++)
      for (int g = 0; g < (h ? 24 : 32); g++)
        for (int r = 0; r < (h ? 12 : 6); r++) {
          auto &v = x[h][g][r];
          assert(cin >> v && v >= 0 && v <= 504000);
        }
  for (int h = 0; h < 2; h++) {
    prepare(h ? 12 : 6, atoi(argv[1]), atoll(argv[2]), atoi(argv[3]),
            atoi(argv[4]), atoi(argv[5]));
    assert(!problems.empty() && problems.back().q == atoi(argv[1]));
    cout << m << " " << problems.size() << " " << n << "\n";
    for (auto &x : refs) {
      for (int g = 0; g < ng; g++)
        for (int r = 0; r < m; r++)
          cout << x[h][g][r] << " ";
      cout << "\n";
    }
    for (auto &p : problems) {
      cout << p.q << " " << down(big(p.cred) * scale, S) << "\n";
      for (auto &x : refs)
        emit(p, x[h]);
    }
  }
}
