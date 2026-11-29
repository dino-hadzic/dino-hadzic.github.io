// Brute force: provjeri svaki neprazan podskup vrhova (n <= 20).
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
    long long cnt = 0;
    for (int S = 1; S < (1 << n); S++) {
        bool ok = true;
        for (int v = 0; v < n && ok; v++)
            if ((S >> v & 1) && ((S ^ (1 << v)) & ~adj[v])) ok = false;
        if (ok) cnt++;
    }
    printf("%lld\n", cnt % 1000000007LL);
}
