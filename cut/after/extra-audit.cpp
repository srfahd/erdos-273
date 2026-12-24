// Direct comparison at N=64 and Q=29. See extra-audit.py.
// Include the regular code with a smaller first crossing and replace its
// driver.
#define main extra_main
#include "extra.cpp"
#undef main
#include <iomanip>
using Wide = __int128;
constexpr Wide scale = Wide(100000000000000LL) * 100000000000000LL;
Wide sumdirect = 0;
long long matched = 0, eligible = 0;
void walk(int j, int prefix, int crossed, int res, Wide prob) {
  constexpr int wheel = 255255;
  if (ps[j] == 29) {
    if (crossed < 2)
      return;
    eligible++;
    if (std::gcd(1 + 29 * res, wheel) == 1)
      return;
    ++matched;
    sumdirect += prob * 193 / 2900;
    return;
  }
  Wide v = prob;
  int p = ps[j], extraExp = 0;
  for (int e = 0;; ++e) {
    if (j > 0 || e > 0)
      walk(j + 1, prefix, crossed, res, v);
    if (crossed == 0 && prefix * p <= 64)
      prefix *= p;
    else {
      crossed++;
      if (++extraExp > 5)
        break;
    }
    res = (res * p) % wheel;
    v = v * (e == 0 ? as[j] : e == 1 ? bs[j] : 100) / (100 * p);
  }
}
int main() {
  static_assert(N == 64);
  extra::run(29);
  walk(0, 1, 0, 1, scale);
  auto print = [](Wide v) {
    cout << (long long)(v / 1000000000000LL) << setfill('0') << setw(12)
         << (long long)(v % 1000000000000LL);
  };
  cout << "Eligible " << eligible << " matched " << matched
       << " direct (floor per stage, scale 1e28) ";
  print(sumdirect);
  Wide est = Wide(extra::charge) * 10000000000LL;
  assert(est <= sumdirect && sumdirect - est < Wide(4) * 100000000000000LL);
  cout << " rounded ";
  print(est);
  cout << " diff ";
  print(sumdirect - est);
  cout << endl;
}
