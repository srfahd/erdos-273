// Read one tilted state per line and upper-bound the sampled hinge ratio.
#include <cassert>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Z = mpz_class;
using U = unsigned long;
constexpr U unit = 1000000000000UL;
static_assert(sizeof(U) >= 8);
bool possible(const Z &n) {
  static constexpr U wheel =
      3UL * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47;
  // The input is odd and exceeds every prime of the wheel.
  if (mpz_gcd_ui(nullptr, n.get_mpz_t(), wheel) != 1)
    return false;
  Z v, m = n - 1;
  mpz_powm(v.get_mpz_t(), Z(2).get_mpz_t(), m.get_mpz_t(), n.get_mpz_t());
  return v == 1;
}
U bound_score(U q, U cap, U n, U h, U first, U second) {
  Z top = Z(20) * n * (Z(first) * q * (q - 1) + Z(second) * (q - 1) + h) -
          Z(7) * h * q * q * (q - 1);
  if (top <= 0)
    return 0;
  Z den = Z(h) * q * q * (Z(20) * cap - 7 * (q - 1));
  assert(top <= den);
  Z val = (top * unit + den - 1) / den;
  return val.get_ui();
}
int main() {
  string line;
  while (getline(cin, line)) {
    if (line == "?") {
      cout << 0 << " " << unit << "\n";
      continue;
    }
    istringstream f(line);
    U q, cap, n, start, target, p, e;
    f >> q >> cap >> n >> start >> target;
    assert(f && n > 0 && n <= cap && target && start < n);
    vector<vector<Z>> blocks;
    U check = 1;
    while (f >> p >> e)
      if (e) {
        vector<Z> powers(1, 1);
        for (U t = 0; t < e; t++)
          powers.push_back(powers.back() * p);
        check *= powers.size();
        blocks.push_back(std::move(powers));
      }
    assert(check == n);
    U h = min(n, target);
    U step = h == n ? 1 : (__uint128_t)n * 618033 / 1000000 + 1;
    while (gcd(step, n) != 1)
      ++step;
    U first = 0, second = 0, index = start;
    for (U j = 0; j < h; j++) {
      U v = index;
      Z d = 2 * q;
      for (const auto &block : blocks) {
        U k = v % block.size();
        if (k)
          d *= block[k];
        v /= block.size();
        if (!v)
          break;
      }
      first += possible(d + 1);
      second += possible(d * q + 1);
      index = (index + step) % n;
    }
    cout << q << " " << bound_score(q, cap, n, h, first, second) << "\n";
  }
}
