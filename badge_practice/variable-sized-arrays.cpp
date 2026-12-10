#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> arrays(n);
    for (auto &row : arrays) {
        int k;
        cin >> k;
        row.resize(k);
        for (int &value : row) cin >> value;
    }
    while (q--) {
        int i, j;
        cin >> i >> j;
        cout << arrays[i][j] << '\n';
    }
}
