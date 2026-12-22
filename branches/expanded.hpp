struct TransferTerm {
  int label, old;
  I paid, spare;
};
struct Transfer {
  int g;
  vector<TransferTerm> v;
};
vector<Transfer> schedule;
int targetLabels;
void readTransfers() {
  map<int, int> idx;
  for (int j = 0; j < rows.size(); j++) {
    int x = 0;
    while (x < Q && !rows[j][0][x])
      ++x;
    assert(x < Q);
    idx[gcd(x / 2, 8) * gcd(x / 3, 3) * gcd(x, 35)] = j;
  }
  int num, base;
  cin >> base >> targetLabels >> num;
  assert(base == labels.size());
  while (num--) {
    int g, m;
    cin >> g >> m;
    Transfer tr{idx.at(g)};
    while (m--) {
      int id, old;
      I paid, spare;
      cin >> id >> old >> paid >> spare;
      assert(id >= labels.size() || labels.at(id).type == 6);
      tr.v.push_back({id, old, paid, spare});
    }
    schedule.push_back(std::move(tr));
  }
  assert(cin);
}
I improve(const vector<Cost> &cells, vector<Cost> &fees) {
  I saved = 0;
  vector<Cost> room(1000);
  for (auto &x : fees)
    saved += *max_element(x.begin(), x.end());
  fees.resize(targetLabels);
  for (auto &tr : schedule)
    for (auto &t : tr.v)
      if (t.old >= 0) {
        for (int r = 0; r < 6; r++) {
          I amt = t.paid * cells[tr.g][r];
          fees[t.old][r] -= amt;
          assert(fees[t.old][r] >= 0);
          fees[t.label][r] += amt;
        }
      }
  for (auto &x : fees)
    saved -= *max_element(x.begin(), x.end());
  for (auto &tr : schedule) {
    int n = tr.v.size();
    auto &mult = cells[tr.g];
    Cost sum = {};
    for (int i = 0; i < n; i++) {
      auto &term = tr.v[i];
      auto &x = fees[term.label];
      I maxx = *max_element(x.begin(), x.end());
      for (int r = 0; r < 6; r++) {
        I val = min(maxx - x[r], term.spare * mult[r]);
        room[i][r] = val;
        sum[r] += val;
      }
    }
    for (int i = 0; i < n; i++) {
      auto &term = tr.v[i];
      if (!term.paid)
        continue;
      auto &x = fees[term.label];
      I cur = *max_element(x.begin(), x.end()), target = 0;
      for (int r = 0; r < 6; r++)
        target =
            max(target, x[r] - min(term.paid * mult[r], sum[r] - room[i][r]));
      if (target == cur)
        continue;
      for (int r = 0; r < 6; r++) {
        I left = max(0LL, x[r] - target);
        x[r] -= left;
        sum[r] -= room[i][r] + left;
        room[i][r] = min(room[i][r], target - x[r]);
        sum[r] += room[i][r];
        for (int j = 0; left && j < n; j++)
          if (j != i) {
            I move = min(left, room[j][r]);
            room[j][r] -= move;
            left -= move;
            fees[tr.v[j].label][r] += move;
          }
        assert(!left);
      }
      saved += cur - target;
    }
  }
  return saved;
}
