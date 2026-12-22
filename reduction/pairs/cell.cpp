#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
constexpr int B = 1058400;
int main() {
  vector<int> free(B, 1);
  for (auto [m, r] : vector<pair<int, int>>{
           {4, 0},     {6, 1},     {10, 1},    {12, 9},    {16, 2},
           {18, 5},    {30, 15},   {36, 11},   {40, 14},   {60, 27},
           {28, 26},   {42, 18},   {70, 10},   {72, 65},   {112, 78},
           {126, 53},  {180, 123}, {210, 192}, {240, 22},  {280, 230},
           {336, 330}, {420, 318}, {630, 503}, {1008, 954}})
    for (int j = r; j < B; j += m)
      free[j] = 0;
  for (auto [m, r, p, d] : vector<array<int, 4>>{
           {96, 10, 2, 16}, {108, 17, 3, 9}, {100, 19, 5, 5}, {196, 14, 7, 7}})
    for (int j = r; j < B; j += m / p)
      if (j / d % p == 0)
        free[j] = 0;
  int wt[] = {10000, 0, 8700, 9784, 9570, 8708};
  for (int g = 2; g <= B; g += 2)
    if (B % g == 0) {
      vector<I> a(g, 0);
      for (int j = 0; j < B; j++)
        a[j % g] += free[j] * wt[j % 6];
      cout << g << " " << *max_element(a.begin(), a.end()) * g << "\n";
    }
  for (auto [p, r, pow] : vector<array<int, 3>>{{2, 2, 32},
                                                {2, 4, 32},
                                                {2, 8, 32},
                                                {3, 3, 27},
                                                {5, 1, 25},
                                                {7, 1, 49},
                                                {2, 16, 32},
                                                {3, 9, 27},
                                                {5, 5, 25},
                                                {7, 7, 49}}) {
    vector<int> set(B, -1);
    for (int j = 0; j < B; j++)
      if (j / r % p == 0) {
        int total = 0;
        int idx[7];
        for (int u = 0; u < p; u++) {
          int i = j;
          while (i % pow != (j % pow + u * r))
            i = (i + B / pow) % B;
          total += free[i];
          idx[u] = i;
        }
        for (int u = 0; u < p; u++)
          set[idx[u]] = int(u < total);
      }
    assert(*min_element(set.begin(), set.end()) == 0);
    free = move(set);
  }
  map<int, array<I, 7>> sum;
  for (int j = 0; j < B; j++) {
    auto &z = sum[gcd(j / 2, 16) * gcd(j / 3, 9) * gcd(j, 1225)];
    z[0]++;
    z[1 + j % 6] += free[j];
  }
  for (auto [g, a] : sum) {
    cerr << g;
    for (auto u : a)
      cerr << " " << u;
    cerr << "\n";
  }
}
