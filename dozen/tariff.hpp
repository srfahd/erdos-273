#pragma once
#include <climits>
namespace tariff {
// The tariff section is the last part of the text input. Read it in
// blocks to avoid formatted extraction of millions of integers.
struct Numbers {
  streambuf *input;
  char buf[65536];
  int first = 0, last = 0;
  explicit Numbers(istream &s) : input(s.rdbuf()) {}
  int next() {
    if (first == last) {
      first = 0;
      last = input->sgetn(buf, sizeof(buf));
      if (!last)
        return -1;
    }
    return buf[first++];
  }
  template <class T> Numbers &operator>>(T &value) {
    int c = next();
    while (c >= 0 && c <= ' ')
      c = next();
    assert(c >= '0' && c <= '9');
    value = 0;
    do {
      value = value * 10 + (c - '0');
      c = next();
    } while (c >= '0' && c <= '9');
    assert(c <= ' ');
    return *this;
  }
};
// The coefficients of a column can depend on the row. The maximizing
// address is nevertheless fixed across all of its entries.
template <int R> struct Family {
  using Row = array<I, R>;
  using Cells = vector<Row>;
  struct Entry {
    int g;
    Row rate;
  };
  struct Column {
    int d, start, end;
  };
  struct Table {
    vector<Entry> coeff;
    vector<Column> columns;
    I pay(const Cells &c) const {
      I sum = 0;
      for (const Column &col : columns) {
        Row u{};
        for (int k = col.start; k < col.end; k++) {
          const Entry &z = coeff[k];
          const Row &x = c[z.g];
          for (int r = 0; r < R; r++)
            u[r] += z.rate[r] * x[r];
        }
        for (int r = R - 1; r >= col.d; r--)
          u[r - col.d] += u[r];
        sum += *max_element(u.begin(), u.begin() + col.d);
      }
      return sum;
    }
  };
  struct Stage {
    I credit;
    vector<Table> tables;
  };
  vector<Stage> stages;
  vector<Cells> refs;
  vector<I> weight;
  void read(Numbers &in) {
    constexpr int G = R == 6 ? 32 : 24;
    int rows, m, n;
    in >> rows >> m >> n;
    assert(rows == R && n > 0 && m > 0);
    refs.assign(n, Cells(G));
    stages.resize(m);
    weight.assign(G, 0);
    for (auto &ref : refs)
      for (auto &row : ref)
        for (I &x : row)
          in >> x;
    const int primes[] = {11, 13, 17, 19, 23, 29, 31, 37};
    assert(m <= 8);
    for (int j = 0; j < m; j++) {
      auto &stage = stages[j];
      int q;
      in >> q >> stage.credit;
      assert(q == primes[j]);
      stage.tables.resize(n);
      for (int i = 0; i < n; i++) {
        auto &t = stage.tables[i];
        int l;
        in >> l;
        t.columns.reserve(l);
        while (l--) {
          int d, h;
          in >> d >> h;
          assert(d >= 2 && R % d == 0 && h > 0 && h <= G);
          int offset = t.coeff.size();
          t.columns.push_back({d, offset, offset + h});
          while (h--) {
            Entry z;
            in >> z.g;
            assert(0 <= z.g && z.g < G);
            for (auto &v : z.rate)
              in >> v;
            if (i == 0)
              weight[z.g] += z.rate[0];
            t.coeff.push_back(z);
          }
        }
      }
    }
    for (I &w : weight)
      w = 1 + w / 1000000;
  }
  // Weighted distance is a heuristic only. Any subset gives a valid bound.
  void apply(const Cells &c, int k, vector<I> &best) const {
    assert(c.size() == weight.size() && k > 0);
    // Within each parity, permute the three residues modulo 6 and
    // (for twelve rows) the two modulo 4 independently. These operations
    // permute the addresses of each type, preserving their common use.
    struct Match {
      I distance;
      int ref;
      array<int, R> perm;
      bool operator<(const Match &z) const {
        return distance < z.distance || (distance == z.distance && ref < z.ref);
      }
    };
    vector<Match> order;
    order.reserve(refs.size());
    auto index = [](int parity, int h, int j) {
      return parity + 2 * (R == 6 ? j : (3 * h + 4 * j) % 6);
    };
    for (int i = 0; i < refs.size(); i++) {
      Match m{0, i, {}};
      for (int p = 0; p < 2; p++) {
        I dist[R][R] = {};
        for (int g = 0; g < c.size(); g++) {
          for (int r = p; r < R; r += 2)
            for (int s = p; s < R; s += 2)
              dist[r][s] += weight[g] * abs(refs[i][g][r] - c[g][s]);
        }
        I bestcost = LLONG_MAX;
        int jmap[3] = {0, 1, 2};
        do {
          for (int flip = 0; flip < R / 6; flip++) {
            I cost = 0;
            for (int h = 0; h < R / 6; h++)
              for (int j = 0; j < 3; j++)
                cost += dist[index(p, h, j)][index(p, flip ^ h, jmap[j])];
            if (cost < bestcost) {
              bestcost = cost;
              for (int h = 0; h < R / 6; h++)
                for (int j = 0; j < 3; j++)
                  m.perm[index(p, h, j)] = index(p, flip ^ h, jmap[j]);
            }
          }
        } while (next_permutation(jmap, jmap + 3));
        m.distance += bestcost;
      }
      order.push_back(m);
    }
    k = min(k, int(order.size()));
    partial_sort(order.begin(), order.begin() + k, order.end());
    Cells reordered(c.size());
    for (int i = 0; i < k; i++) {
      const auto &m = order[i];
      for (int g = 0; g < c.size(); g++)
        for (int r = 0; r < R; r++)
          reordered[g][r] = c[g][m.perm[r]];
      for (int j = 0; j < stages.size(); j++) {
        const auto &s = stages[j];
        I x = s.tables[m.ref].pay(reordered) - 100 * s.credit;
        best[j] = min(best[j], x);
      }
    }
  }
};
Family<6> six;
Family<12> twelve;
void read(istream &in = cin) {
  Numbers nums(in);
  six.read(nums);
  twelve.read(nums);
  assert(six.stages.size() == twelve.stages.size());
}
// Returns the optimized first-digit payment minus its scalar credit in
// units of 1/(100H), already minimized separately for each included prime.
I fee(const Family<6>::Cells &a, const Family<12>::Cells &b, int k = 1) {
  vector<I> best(six.stages.size(), LLONG_MAX);
#ifdef DOZEN_PROBE
  if (k != 2)
    six.apply(a, 32, best);
  if (k != 1)
    twelve.apply(b, 32, best);
#else
  six.apply(a, k, best);
  twelve.apply(b, k, best);
#endif
  return accumulate(best.begin(), best.end(), 0LL);
}
} // namespace tariff
