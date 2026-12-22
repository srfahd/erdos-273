struct TransferTerm {
  int label;
  I paid, spare;
};
struct Transfer {
  int g;
  vector<TransferTerm> v;
};
vector<Transfer> schedule;
void readTransfers() {
  map<int, int> idx;
  for (int j = 0; j < rows.size(); j++) {
    int x = 0;
    while (x < Q && !rows[j][0][x])
      ++x;
    assert(x < Q);
    idx[gcd(x / 2, 8) * gcd(x / 3, 3) * gcd(x, 35)] = j;
  }
  int num;
  cin >> num;
  while (num--) {
    int g, m;
    cin >> g >> m;
    Transfer tr{idx.at(g)};
    while (m--) {
      int id;
      I paid, spare;
      cin >> id >> paid >> spare;
      assert(labels.at(id).type == 6 && labels.at(id).weights.size() > 1);
      tr.v.push_back({id, paid, spare});
    }
    schedule.push_back(std::move(tr));
  }
  assert(cin);
}
I improve(const vector<Cost> &cells, vector<Cost> &fees) {
  I saved = 0;
  for (auto &tr : schedule)
    for (int r = 0; r < 6; r++) {
      I mult = cells[tr.g][r];
      if (!mult)
        continue;
      int pos = 0;
      I room = 0;
      for (auto &src : tr.v) {
        if (!src.paid)
          continue;
        auto &x = fees[src.label];
        I second = 0;
        for (int j = 0; j < 6; j++)
          if (j != r)
            second = max(second, x[j]);
        I left = min(src.paid * mult, x[r] - second);
        while (left > 0 && pos < tr.v.size()) {
          auto &dst = tr.v[pos];
          auto &y = fees[dst.label];
          if (!room)
            room =
                min(dst.spare * mult, *max_element(y.begin(), y.end()) - y[r]);
          I amount = min(left, room);
          x[r] -= amount;
          y[r] += amount;
          left -= amount;
          room -= amount;
          saved += amount;
          if (!room)
            pos++;
        }
      }
    }
  return saved;
}
