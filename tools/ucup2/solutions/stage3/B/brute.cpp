// Brute force: za svaki par (x, y) ispiše put i izračuna najdulji palindromski podniz (O(n^2 * L^2)).
#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    scanf("%d", &n);
    vector<int> c(n + 1);
    for (int i = 1; i <= n; i++) scanf("%d", &c[i]);
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    int best = 0;
    for (int x = 1; x <= n; x++) {
        // roditelji u stablu ukorijenjenom u x
        vector<int> par(n + 1, 0), q = {x};
        par[x] = -1;
        for (size_t i = 0; i < q.size(); i++)
            for (int w : adj[q[i]])
                if (!par[w]) { par[w] = q[i]; q.push_back(w); }
        for (int y = 1; y <= n; y++) {
            vector<int> s;
            for (int v = y; v != -1; v = par[v]) s.push_back(c[v]);
            int L = s.size();
            vector<vector<int>> dp(L + 1, vector<int>(L + 1, 0));   // dp[i][j] za s[i..j)
            for (int len = 1; len <= L; len++)
                for (int i = 0; i + len <= L; i++) {
                    int j = i + len;
                    if (len == 1) { dp[i][j] = 1; continue; }
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1]);
                    if (s[i] == s[j - 1]) dp[i][j] = max(dp[i][j], dp[i + 1][j - 1] + 2);
                }
            best = max(best, dp[0][L]);
        }
    }
    printf("%d\n", best);
}
