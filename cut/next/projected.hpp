// Refine each tariff by retaining projected information on small classes.
// Lowering a count is valid only on shells with an unused extra digit.
namespace projected {
template <size_t R> using Cells = vector<array<I, R>>;
template <size_t R>
Cells<R> grid(const vector<array<B, R>> &row, vector<Move> &net,
              const vector<Layer> &ls, B remove = {}) {
  Cells<R> c(row.size());
  for (auto &[w, Y] : ls)
    if (w) {
      B t = sortset(Y & ~remove, net);
      for (int h = 0; h < row.size(); h++)
        for (int k = 0; k < R; k++)
          c[h][k] += w * (t & row[h][k]).count();
    }
  return c;
}

// A shell falls short at p if at least one of the tested p-digits
// below the new digit is nonzero. This is constant on the shell.
template <size_t R>
Cells<R> adjust(const vector<array<B, R>> &row, vector<Move> &net,
                const vector<Layer> &ls, const Cells<R> &c,
                const B &remove, int scale, int p) {
  auto z = grid(row, net, ls, remove);
  for (int h = 0; h < row.size(); h++) {
    int x = 0;
    while (!row[h][0][x]) {
      x++;
      assert(x < Q);
    }
    bool full = p == 2 ? x % 16 < R / 3 : p == 3 ? x % 9 < 3 : x % p == 0;
    for (int k = 0; k < R; k++) {
      assert(z[h][k] <= c[h][k]);
      z[h][k] = full ? c[h][k] : c[h][k] - (c[h][k] - z[h][k]) / scale;
    }
  }
  return z;
}

// With seven projections fixed, the compressed actual survival indicator
// is bounded pointwise by every one-class version. The shell averages are
// therefore bounded by the coordinatewise minimum of their upper bounds.
vector<Cells<6>> six[7];
vector<Cells<12>> twelve[7];
I initial;
template <size_t R>
Cells<R> combine(vector<Cells<R>> *stored) {
  Cells<R> result;
  for (int i = 0; i < 7; i++) {
    assert(conditional_phase::assigned[i]);
    const auto &c = stored[i].at(conditional_phase::selected[i]);
    assert(!c.empty());
    if (!i)
      result = c;
    else
      for (int h = 0; h < c.size(); h++)
        for (int k = 0; k < R; k++)
          result[h][k] = min(result[h][k], c[h][k]);
  }
  return result;
}
// delta uses 32 proposals and no forest savings. Fee savings from
// different projections are never added, even on different axes.
bool improves(const vector<Layer> &ls, I delta) {
  auto c = grid(rows, inner, ls);
  auto z = grid(rows12, inner12, ls);
  I orig = rowFees(c, z, 32);
  initial = orig;
  auto &discounts = conditional_phase::discounts;
  for (auto &t : discounts)
    t.clear();
  for (int i : {0, 3, 6, 2, 1, 4, 5, 8, 9}) {
    auto &g = groups[i];
    int scale = g.m / g.d, p = 0;
    int factor = scale;
    for (int a : {2, 3, 5, 7})
      if (factor % a == 0) {
        assert(!p);
        p = a;
        while (factor % a == 0)
          factor /= a;
      }
    assert(p && factor == 1 && g.d == gcd(g.m, Q));
    auto &disc = discounts[i];
    disc.assign(g.d, -1);
    if (i < 7) {
      six[i].assign(g.d, {});
      twelve[i].assign(g.d, {});
    }
    assert(depth == 2 && bmod[2] == 0 && g.d <= 210);
    // Root the forest at this modulus to get a certified loss per phase.
    bmod[2] = g.m;
    I sum = forest(delta);
    bmod[2] = 0;
    assert(g.v.size() == g.d);
    I rest = sum - g.v.front().gap;
    I minpay = delta;
    for (auto [gap, r] : g.v) {
      I loss = rest + gap;
      if (loss >= delta)
        continue;
      const auto &b = sets(g.d)[r];
      auto a6 = adjust(rows, inner, ls, c, b, scale, p);
      auto a12 = adjust(rows12, inner12, ls, z, b, scale, p);
      disc[r] = max(0LL, orig - rowFees(a6, a12, 2));
      if (i < 7) {
        six[i][r] = std::move(a6);
        twelve[i][r] = std::move(a12);
      }
      minpay = min(minpay, disc[r] + loss);
      if (disc[r] + loss >= delta)
        disc[r] = -1;
    }
    if (minpay >= delta)
      return true;
  }
  return conditional_phase::closes(delta);
}
} // namespace projected

I conditional_phase::jointSaving() {
  using namespace projected;
  return initial - rowFees(combine(six), combine(twelve), 4);
}
