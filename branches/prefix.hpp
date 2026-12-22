using Cost = array<I, 6>;
#include "transfers.hpp"
void strengthen(A &gap, const vector<array<int, 6>> &cnt) {
  int h = min_element(gap.begin() + 1, gap.end()) - gap.begin();
  if (gap[h] <= 0)
    return;
  vector<Cost> cells(rows.size()), fees(labels.size());
  for (int i = 0; i < rows.size(); i++)
    for (int r = 0; r < 6; r++)
      cells[i][r] = cnt[i][r] * w[h][r];
  for (int j = 0; j < labels.size(); j++)
    if (labels[j].type == 6)
      for (auto [g, k] : labels[j].weights)
        for (int r = 0; r < 6; r++)
          fees[j][r] += cells[g][r] * k;
  gap[h] -= improve(cells, fees);
}
