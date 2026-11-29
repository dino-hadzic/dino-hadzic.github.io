// Brute force: isprobaj sve podskupove vrhova (n <= 20).
#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    vector<int> adj(n, 0);
    for (int i = 0; i < m; i++) {
        int u, v;
        scanf("%d %d", &u, &v);
        u--; v--;
        adj[u] |= 1 << v;
        adj[v] |= 1 << u;
    }
    long long good = 0;
    for (int s = 0; s < (1 << n); s++) {
        int twice = 0;  // dvostruki broj bridova unutar skupa
        for (int i = 0; i < n; i++)
            if (s >> i & 1) twice += __builtin_popcount(adj[i] & s);
        if ((twice / 2) % 2 == 0) good++;
    }
    printf("%lld\n", good % 998244353);
}
