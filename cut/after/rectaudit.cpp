// Test the rectangular calculation in the actual conditional search.
// Each test uses one remaining class and one positive grid weight.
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
#define RECTANGLES
#include "../../branches/verify.cpp"
#undef main

int main() {
  namespace cp = conditional_phase;
  H = 16003008000000000LL;
  for (int m = 4; m <= 10000; m += 2) {
    if (find(begin(C), end(C), m) != end(C))
      continue;
    int x = m;
    for (int p : {2, 3, 5, 7})
      while (x % p == 0)
        x /= p;
    if (x != 1)
      continue;
    bool prime = true;
    for (int p = 2; p * p <= m + 1; ++p)
      if ((m + 1) % p == 0)
        prime = false;
    if (prime)
      rest[R].push_back(m);
  }
  prepare();
  setGroups(R, 2);
  assert(groups.size() == cp::N);
  std::mt19937 rnd(131);
  int checks = 0, mixed = 0;
  cp::unit = H / Q / cp::scale;
  assert(cp::unit * Q * cp::scale == H);
  fill_n(cp::assigned, cp::N, true);
  for (int i = 0; i < cp::N; i++) {
    auto &g = groups[i];
    int f = g.m / g.d;
    cp::axis[i] = -1;
    for (int j = 0; j <= 4; j++)
      if (cp::cap[j] % f == 0) {
        cp::axis[i] = j;
        break;
      }
    if (cp::axis[i] < 0)
      ++mixed;
    cp::assigned[i] = false;
    cp::phases[i] = {0};
    for (int sample = 0; sample < 160; sample++) {
      g.peak = counts[divs[g.d]][0] = counts[0][0] = 1 + rnd() % 100;
      cp::occ[0][0] = sample % 31 == 1;
      int remaining = f, width = cp::occ[0][0] ? 0 : 1;
      constexpr int primes[] = {0, 2, 3, 5, 7};
      for (int j = 1; j <= 4; j++) {
        int p = primes[j], n = 1;
        while (remaining % p == 0) {
          n *= p;
          remaining /= p;
        }
        int size = cp::cap[j], taken = sample ? rnd() % (size + 2) : 0;
        cp::occ[0][j] = taken;
        // A class requires a prescribed residue modulo n. To compute
        // the largest possible overlap independently, take residue
        // zero and fill the available positions with multiples of n first.
        int count = 0, left = max(0, size - taken);
        for (int k = 0; k < size; k++)
          if (k % n == 0 && left > 0) {
            ++count;
            --left;
          }
        width *= count;
      }
      assert(remaining == 1);
      I gain = g.peak * (g.coeff - cp::unit * width);
      assert(gain >= 0);
      cp::nodes = 0;
      // The reference gain must pass exactly. One unit more must fail.
      assert(cp::search(size(cp::order), gain));
      assert(!cp::search(size(cp::order), gain + 1));
      ++checks;
    }
    cp::assigned[i] = true;
  }
  assert(mixed == 13);
  cout << checks << " thresholds, " << mixed << " mixed moduli" << endl;
}
