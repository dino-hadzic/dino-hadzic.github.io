// Brute force: isprobamo sve podskupove jela (n <= 16).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main() {
    int n;
    scanf("%d", &n);
    vector<ll> a(n), b(n);
    for (int i = 0; i < n; i++) scanf("%lld %lld", &a[i], &b[i]);
    vector<ll> best(n + 1, LLONG_MAX);
    for (int m = 1; m < (1 << n); m++) {
        ll s = 0, mx = 0;
        for (int i = 0; i < n; i++)
            if (m >> i & 1) { s += a[i]; mx = max(mx, b[i]); }
        int k = __builtin_popcount(m);
        best[k] = min(best[k], s + mx);
    }
    for (int k = 1; k <= n; k++) printf("%lld\n", best[k]);
}
