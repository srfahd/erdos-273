// Direct tests of the projected counts on enlarged periods.
// Compile from the repository root. See the accompanying note.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <random>
#define main originalmain
#define DOZEN
#define POWERS
#define WIDE
#define CONDITIONAL
#define PROJECTED
#include "../../branches/verify.cpp"
#undef main

namespace {
constexpr int moduli[] = {96, 100, 108, 150, 162, 192, 196, 250, 256};
long long singleChecks = 0, jointChecks = 0, strict = 0, unsafe = 0;
using Grid = vector<unsigned char>;

// Sort a complete digit line by counting ones. The verifier instead uses
// bitset shifts on the original period, without the additional digits.
void sortDigit(Grid &f, int p, int step, int full) {
  int size = int(f.size()), jump = size / full;
  while (jump % full != step)
    jump += size / full;
  for (int x = 0; x < size; ++x) {
    if (x / step % p)
      continue;
    int ones = 0;
    for (int j = 0; j < p; ++j)
      ones += f[(x + j * jump) % size];
    for (int j = 0; j < p; ++j)
      f[(x + j * jump) % size] = j < ones;
  }
}
int power(int size, int p) {
  int b = 1;
  while (size % (p * b) == 0)
    b *= p;
  return b;
}
int shellIndex(int x, int h, int two, int three, int other) {
  return gcd(x / (h / 3), two / (h / 3)) * gcd(x / 3, three / 3) *
         gcd(x, other);
}
vector<Layer> layers(mt19937 &rng) {
  vector<Layer> ls;
  for (int w : {27, 1, 44, 28}) {
    B y;
    for (int x = 0; x < Q; ++x)
      y.set(x, rng() % 7 < 4);
    ls.emplace_back(w, y);
  }
  return ls;
}

template <size_t h>
void direct(const vector<array<B, h>> &row, const vector<Layer> &ls,
            const vector<pair<int, int>> &classes,
            const projected::Cells<h> &original,
            const projected::Cells<h> &bound) {
  // For a full shell at p, a further zero-run length can matter. Retain
  // the extended shell through every extra digit and test it separately.
  int period = Q;
  for (auto [m, a] : classes)
    period = lcm(period, m);
  int two = power(period, 2), three = power(period, 3);
  int five = power(period, 5), seven = power(period, 7);
  assert(period == two * three * five * seven);
  map<int, int> idx;
  for (int x = 0; x < Q; ++x) {
    int g = shellIndex(x, h, 16, 9, 35);
    if (!idx.count(g))
      idx[g] = idx.size();
    assert(row.at(idx.at(g))[x % h][x]);
  }
  Grid sum(period);
  for (auto &[w, Y] : ls) {
    Grid f(period);
    for (int x = 0; x < period; ++x)
      f[x] = Y[x % Q];
    for (auto [m, a] : classes)
      for (int x = a; x < period; x += m)
        f[x] = 0;
    for (int p : {2, 3, 5, 7})
      for (int b = power(Q, p); b < power(period, p); b *= p)
        sortDigit(f, p, b, power(period, p));
    if (h == 6)
      sortDigit(f, 2, 2, two);
    sortDigit(f, 2, 4, two);
    sortDigit(f, 2, 8, two);
    sortDigit(f, 3, 3, three);
    sortDigit(f, 5, 1, five);
    sortDigit(f, 7, 1, seven);
    for (int x = 0; x < period; ++x)
      sum[x] += w * f[x];
  }
  struct Bucket {
    array<long long, h> mass{};
    array<int, h> count{};
  };
  map<int, Bucket> byShell;
  for (int x = 0; x < period; ++x) {
    auto &b = byShell[shellIndex(x, h, two, three, five * seven)];
    b.mass[x % h] += sum[x];
    b.count[x % h]++;
  }
  bool joint = classes.size() > 1;
  for (auto &[extended, b] : byShell) {
    int g = gcd(extended, int(Q / h)), k = idx.at(g);
    for (int r = 0; r < h; ++r) {
      auto size = (long long)row[k][r].count();
      auto den = b.count[r];
      assert(den > 0 && size > 0);
      long long exact = b.mass[r] * size;
      long long high = bound[k][r] * den;
      assert(exact <= high && bound[k][r] <= original[k][r]);
      strict += bound[k][r] < original[k][r];
      // Negative control. One unit less than the rounded bound would
      // underestimate some conditional shell averages.
      unsafe += bound[k][r] > 0 && exact > high - den;
      if (joint) {
        ++jointChecks;
      } else {
        ++singleChecks;
        int m = classes.front().first, p = 2;
        while ((m / gcd(m, Q)) % p)
          ++p;
        if (g % power(int(Q / h), p))
          assert(high - exact < den);
      }
    }
  }
}

template <size_t h>
void audit(vector<array<B, h>> &row, vector<Move> &net,
           vector<projected::Cells<h>> *storage) {
  mt19937 rng(33966);
  for (int m : moduli) {
    int d = gcd(m, Q), scale = m / d, p = 2;
    while (scale % p)
      ++p;
    for (int ex = 0; ex < 6; ++ex) {
      int a = rng() % m;
      auto ls = layers(rng);
      auto c = projected::grid(row, net, ls);
      auto z = projected::adjust(row, net, ls, c, sets(d)[a % d], scale, p);
      direct(row, ls, {{m, a}}, c, z);
    }
  }
  auto ls = layers(rng);
  auto c = projected::grid(row, net, ls);
  vector<pair<int, int>> classes;
  for (int i = 0; i < 7; ++i) {
    int m = moduli[i], a = rng() % m;
    classes.emplace_back(m, a);
    int d = gcd(m, Q), scale = m / d, p = 2;
    while (scale % p)
      ++p;
    storage[i].resize(d);
    storage[i][a % d] =
        projected::adjust(row, net, ls, c, sets(d)[a % d], scale, p);
    conditional_phase::assigned[i] = true;
    conditional_phase::selected[i] = a % d;
  }
  direct(row, ls, classes, c, projected::combine(storage));
}
} // namespace

int main() {
  // Initialize the actual six-row sorting network with empty fee lists.
  istringstream f("16003008000000000 0 0 0 0 0\n");
  auto b = cin.rdbuf(f.rdbuf());
  read();
  cin.rdbuf(b);
  inner12 = inner;
  inner12.erase(inner12.begin());
  map<int, int> idx;
  for (int x = 0; x < Q; ++x) {
    int g = shellIndex(x, 12, 16, 9, 35);
    if (!idx.count(g)) {
      idx[g] = idx.size();
      rows12.push_back({});
    }
    rows12[idx.at(g)][x % 12].set(x);
  }
  audit(rows, inner, projected::six);
  audit(rows12, inner12, projected::twelve);
  assert(strict > 0 && unsafe > 0);
  cout << "single " << singleChecks << " joint " << jointChecks
       << " reduced " << strict << " one unit too low " << unsafe << endl;
}
