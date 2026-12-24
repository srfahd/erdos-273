// For fixed x mod Q, a class with d = gcd(m,Q) and m/d = p^e
// selects a fraction 1/p^e along one extra prime direction. Bound the
// union along each direction by its sum capped at one. Those bounds
// combine by independence across directions. We branch only on the
// projected phase mod d, so no extra digits need to be enumerated.
namespace conditional_phase {
constexpr int N = 81;
constexpr int cap[] = {1, 32, 81, 25, 49};
constexpr int scale = 32 * 81 * 25 * 49;
constexpr int order[] = {1,  2,  3,  4, 0,  6,  5,  8,  18, 27, 19, 31, 9,
                         13, 16, 10, 7, 17, 14, 21, 22, 28, 12, 15, 20, 11};
vector<int> phases[N];
int residual[5][Q];
int occ[Q][5], axis[N], nodes;
bool assigned[N];
I unit;
int available(int x, int a) {
  if (occ[x][0])
    return 0;
  int product = 1;
  for (int j = 1; j <= 4; j++)
    product *= j == a ? cap[j] : max(0, cap[j] - occ[x][j]);
  return product;
}
// delta is the deficit before subtracting any forest, adjusted for
// all assigned vertices by replacing maxima with incremental payments.
#ifdef PROJECTED
// A negative entry excludes a phase already proved by a separate forest.
vector<I> discounts[N];
int selected[N];
I jointSaving();
#endif
bool search(int level, I delta, I saving = 0) {
#ifdef RECTANGLES
  if (++nodes > 90000)
#else
  if (++nodes > 40000)
#endif
    return false;
  I remaining = delta - saving;
  int next = level < int(size(order)) ? order[level] : -1;
  vector<I> costs;
  for (int x = 0; x < Q; x++) {
    int w = counts[0][x];
    if (!w)
      continue;
    for (int j = 0; j < 5; j++)
      residual[j][x] = w * available(x, j);
  }
  for (int i = 0; i < N; i++) {
    if (assigned[i])
      continue;
    auto &g = groups[i];
    int a = axis[i], factor = g.m / g.d;
#ifdef RECTANGLES
    // At level seven also reduce mixed factors. The four cap
    // values are coprime. A class fixes 1/gcd(cap[j], factor)
    // of axis j, hence at most width[j] extra digits there.
    if (a < 0 && level < 7)
      continue;
    int width[5];
    if (a < 0) {
      assert(scale % factor == 0);
      for (int j = 1; j <= 4; j++)
        width[j] = cap[j] / gcd(cap[j], factor);
    }
#else
    // Leave mixed factors at their original maxima.
    if (a < 0)
      continue;
#endif
    I best = 0;
    if (i == next)
      costs.resize(g.d);
    auto *w = counts[divs[g.d]];
    for (int r : phases[i]) {
#ifdef PROJECTED
      if (!discounts[i].empty() && discounts[i][r] < 0)
        continue;
#endif
      if (i != next && w[r] * g.coeff <= best)
        break;
      I paid = 0;
#ifdef RECTANGLES
      // Enlarge the union of assigned slices separately on each
      // axis to its capped sum. Intersect the remaining rectangle
      // with this class. For a single axis the charge equals the
      // increase in the enlarged union on assigning this phase.
      for (int x = r; x < Q; x += g.d) {
        if (a == 0) {
          paid += residual[0][x];
        } else if (a > 0) {
          int left = max(0, cap[a] - occ[x][a]);
          paid += residual[a][x] / cap[a] * min(cap[a] / factor, left);
        } else if (residual[0][x]) {
          int amount = counts[0][x];
          for (int j = 1; j <= 4; j++)
            amount *= min(cap[j] - occ[x][j], width[j]);
          paid += amount;
        }
      }
      paid *= unit;
#else
      for (int x = r; x < Q; x += g.d)
        paid += residual[a][x];
      assert(paid % factor == 0);
      paid = paid / factor * unit;
#endif
      best = max(best, paid);
      if (i == next)
        costs[r] = paid;
    }
    assert(best <= g.peak * g.coeff);
    remaining -= g.peak * g.coeff - best;
    if (remaining <= 0)
      return true;
  }
#ifdef PROJECTED
  if (level == 7) {
    I combined = max(saving, jointSaving());
    remaining -= combined - saving;
    saving = combined;
    if (remaining <= 0)
      return true;
  }
#endif
  if (next < 0)
    return false;
  auto &g = groups[next];
  int a = axis[next], inc = cap[a] / (g.m / g.d);
  I best = *max_element(costs.begin(), costs.end());
  assigned[next] = true;
  for (int r = 0; r < g.d; r++) {
    if (best - costs[r] >= remaining)
      continue;
    I nextSaving = saving;
#ifdef PROJECTED
    if (!discounts[next].empty()) {
      if (discounts[next][r] < 0)
        continue;
      nextSaving = max(saving, discounts[next][r]);
    }
#endif
#ifdef PROJECTED
    selected[next] = r;
#endif
    for (int x = r; x < Q; x += g.d)
      occ[x][a] += inc;
    if (!search(level + 1, delta - (g.peak * g.coeff - costs[r]), nextSaving))
      return false;
    for (int x = r; x < Q; x += g.d)
      occ[x][a] -= inc;
  }
  assigned[next] = false;
  return true;
}
bool closes(I delta) {
  assert(groups.size() == N && H % (I(Q) * scale) == 0);
  unit = H / Q / scale;
  for (auto &v : residual)
    fill_n(v, Q, 0);
  for (auto &row : occ)
    fill_n(row, 5, 0);
  for (int i = 0; i < N; i++) {
    auto &g = groups[i];
    assigned[i] = false;
    phases[i].resize(g.d);
    iota(phases[i].begin(), phases[i].end(), 0);
    auto *w = counts[divs[g.d]];
    sort(phases[i].begin(), phases[i].end(),
         [&](int a, int b) { return w[a] > w[b]; });

    axis[i] = -1;
    for (int j = 0; j <= 4; j++)
      if (cap[j] % (g.m / g.d) == 0) {
        axis[i] = j;
        break;
      }
  }
  bool seen[N] = {};
  for (int i : order) {
    assert(i >= 0 && i < N && axis[i] >= 0 && !seen[i]);
    seen[i] = true;
  }
  nodes = 0;
  bool ok = search(0, delta);

  return ok;
}
} // namespace conditional_phase
