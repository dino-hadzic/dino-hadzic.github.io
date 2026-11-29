// Brute force: izravna simulacija k koraka (DP po koracima nad svim dijagramima).
#include <bits/stdc++.h>
using namespace std;
const long long MOD = 998244353;
typedef vector<int> P;
P rd() { int n; scanf("%d", &n); P p(n); for (auto& x : p) scanf("%d", &x); return p; }
int main() {
    P A = rd(), B = rd();
    int k; scanf("%d", &k);
    int sb = accumulate(B.begin(), B.end(), 0);
    map<P, long long> cur; cur[A] = 1;
    for (int s = 0; s < k; s++) {
        map<P, long long> nx;
        int left = k - s - 1;
        for (auto& [p, w] : cur) {
            int sz = accumulate(p.begin(), p.end(), 0);
            int n = p.size();
            // povećaj element i (uključujući prvu nulu)
            if (sz + 1 - sb <= left)
                for (int i = 0; i <= n; i++) {
                    int v = i < n ? p[i] : 0;
                    if (i > 0 && p[i - 1] < v + 1) continue;
                    P q = p; if (i == n) q.push_back(1); else q[i]++;
                    (nx[q] += w) %= MOD;
                }
            // smanji element i
            for (int i = 0; i < n; i++) {
                int nxt = i + 1 < n ? p[i + 1] : 0;
                if (p[i] - 1 < nxt) continue;
                P q = p; q[i]--; if (q[i] == 0) q.pop_back();
                (nx[q] += w) %= MOD;
            }
        }
        cur.swap(nx);
    }
    printf("%lld\n", cur.count(B) ? cur[B] : 0LL);
}
