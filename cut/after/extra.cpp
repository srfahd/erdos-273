// Additional first moment deduction on divisors beyond a first crossing.
#include <cstdint>
#include <iostream>
#ifdef NDEBUG
#error Enable assertions
#endif
#define STAGE_LIBRARY
#include "../../adaptive/stages.cpp"
#undef STAGE_LIBRARY
namespace extra {
constexpr int wheel = 3 * 5 * 7 * 11 * 13 * 17;
constexpr int prime_count = sizeof(ps) / sizeof(ps[0]);
constexpr I table = 1000000000000000LL;
using Column = vector<I>;
vector<Column> suffix, repeat;
I charge = 0, visited = 0;
int stop;

I times(I v, int a, int p) {
  assert(v >= 0 && a > 0);
  W t = W(v) * a / (100 * p);
  assert(t <= INT64_MAX);
  return t;
}
void make() {
  suffix.assign(stop + 1, Column(wheel));
  repeat.assign(stop + 1, Column(wheel));
  Column base(wheel), positive(wheel), next(wheel);
  vector<bool> fails(wheel);
  for (int x = 0; x < wheel; x++)
    fails[x] = gcd(x + 1, wheel) > 1;
  for (int j = stop; j >= 0; j--) {
    int p = ps[j];
    for (int x = 0; x < wheel; x++) {
      int y = x * p % wheel;
      I a = times(positive[y], as[j], p);
      I b = times(positive[y], 100, p);
      I total = times(base[y] + positive[y], as[j], p);
      I normal = times(table, as[j], p), repeated = times(table, 100, p);
      for (int k = 2; k <= 5; k++) {
        y = y * p % wheel;
        normal = times(normal, k == 2 ? bs[j] : 100, p);
        repeated = times(repeated, 100, p);
        I all = base[y] + positive[y];
        I add = W(normal) * all / table;
        total += add;
        a += add;
        b += W(repeated) * all / table;
      }
      suffix[j][x] = a + (j == stop ? 0 : suffix[j + 1][x]);
      repeat[j][x] = b;
      next[x] = positive[x] + total;
    }
    positive.swap(next);
    if (p >= 29)
      for (int x = 0; x < wheel; x++)
        if (fails[x * p % wheel])
          base[x] += times(table, as[j], p);
  }
}
void visit(I f, int last, int count, I prob) {
  visited++;
  int first = last;
  for (; first < stop && f * ps[first] <= N; first++) {
    int a = first == last ? (count == 1 ? bs[first] : 100) : as[first];
    visit(f * ps[first], first, first == last ? count + 1 : 1,
          times(prob, a, ps[first]));
  }
  if (first == stop)
    return;
  int x = f % wheel;
  I unit = suffix[first][x];
  if (first == last) {
    unit = suffix[first + 1][x] +
           times(repeat[first][x], count == 1 ? bs[first] : 100, 1);
  }
  W v = W(prob) * unit / table;
  assert(0 <= v && v <= INT64_MAX);
  charge += v;
}
int run(int q) {
  for (stop = 0; stop < prime_count && ps[stop] != q; stop++) {
  }
  assert(stop < prime_count && q >= 29);
  make();
  visit(2, 0, 1, U / 2);
  cout << q << " " << visited << " " << charge << " / " << U << endl;
  return 0;
}
} // namespace extra
int main(int argc, char **argv) {
  assert(argc == 2);
  return extra::run(atoi(argv[1]));
}
