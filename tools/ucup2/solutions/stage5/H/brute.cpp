// Brute force: isproba sve podskupove pristiglih paketa (do ~20 paketa) i
// uzme najveći za koji spremnik nikad ne sadrži više od B paketa.
#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, B;
    scanf("%d %d", &n, &B);
    vector<int> q(n), arr;
    for (int i = 0; i < n; i++) { scanf("%d", &q[i]); if (q[i] != -1) arr.push_back(i); }
    int m = arr.size(), best = -1, bestMask = 0;
    for (int mask = 0; mask < (1 << m); mask++) {
        int pc = __builtin_popcount(mask);
        if (pc <= best) continue;
        vector<int> len(n + 1, 0);
        int tot = 0, a = 0; bool ok = true;
        for (int i = 0; i < n && ok; i++) {
            if (q[i] == -1) {
                for (int k = 1; k <= n; k++) if (len[k]) { len[k]--; tot--; }
            } else {
                if (mask >> a & 1) { len[q[i]]++; tot++; if (tot > B) ok = false; }
                a++;
            }
        }
        if (ok) { best = pc; bestMask = mask; }
    }
    printf("%d\n", best);
    for (int a = 0; a < m; a++) if (bestMask >> a & 1) printf("%d ", arr[a] + 1);
    printf("\n");
}
