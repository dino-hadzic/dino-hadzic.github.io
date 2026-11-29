// Brute force: za svaki k isprobamo SVA sparivanja bridova težine <= k,
// uzmemo leksikografski najveći vektor (broj bridova težine 1, 2, ..., k)
// i ispišemo njegov zbroj.
#include <bits/stdc++.h>
using namespace std;
int n, q;
vector<array<int,3>> edges; // (x, y, težina)
vector<int> best, cur;
vector<char> usedL, usedR;
int K;
void rec(size_t i) {
    if (i == edges.size() || edges[i][2] > K) {
        if (cur > best) best = cur;
        return;
    }
    rec(i + 1);
    auto [x, y, w] = edges[i];
    if (!usedL[x] && !usedR[y]) {
        usedL[x] = usedR[y] = 1; cur[w - 1]++;
        rec(i + 1);
        usedL[x] = usedR[y] = 0; cur[w - 1]--;
    }
}
int main() {
    scanf("%d %d", &n, &q);
    for (int k = 1; k <= q; k++) {
        int m; scanf("%d", &m);
        while (m--) { int x, y; scanf("%d %d", &x, &y); edges.push_back({x, y, k}); }
    }
    usedL.assign(n + 1, 0); usedR.assign(n + 1, 0);
    for (K = 1; K <= q; K++) {
        best.assign(q, 0); cur.assign(q, 0);
        rec(0);
        printf("%d%c", accumulate(best.begin(), best.end(), 0), K == q ? '\n' : ' ');
    }
    if (q == 0) printf("\n");
}
