// 2nd Universal Cup, Stage 3: Binjiang – H "Hurricane"
// Ideja: vrh je "težak" ako mu je uništeno barem n/2 cesta (2*deg >= n).
//  - dva laka vrha uvijek su na udaljenosti 1 (cesta postoji) ili 2 (cesta uništena);
//  - teških vrhova ima najviše 4m/n, iz svakog pustimo BFS po komplementu u O(n + m).
// Ukupna složenost O((m/n) * (n + m)) = O((n + m) * sqrt(m)).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;

    vector<int> eu(m), ev(m), deg(n, 0);
    for (int i = 0; i < m; i++) {
        scanf("%d %d", &eu[i], &ev[i]);
        eu[i]--; ev[i]--;
        deg[eu[i]]++; deg[ev[i]]++;
    }

    // popis susjedstva grafa uništenih cesta (CSR zapis)
    vector<int> start(n + 1, 0), adj(2 * (size_t)m);
    for (int v = 0; v < n; v++) start[v + 1] = start[v] + deg[v];
    {
        vector<int> pos(start.begin(), start.begin() + n);
        for (int i = 0; i < m; i++) {
            adj[pos[eu[i]]++] = ev[i];
            adj[pos[ev[i]]++] = eu[i];
        }
    }

    vector<char> heavy(n);
    long long light = 0;
    for (int v = 0; v < n; v++) {
        heavy[v] = (2LL * deg[v] >= n);
        if (!heavy[v]) light++;
    }

    vector<long long> ans(n, 0); // ans[k] = broj parova na udaljenosti k

    // parovi dvaju lakih vrhova: udaljenost 2 ako je cesta uništena, inače 1
    long long blockedLight = 0;
    for (int i = 0; i < m; i++)
        if (!heavy[eu[i]] && !heavy[ev[i]]) blockedLight++;
    ans[1] += light * (light - 1) / 2 - blockedLight;
    if (n > 2) ans[2] += blockedLight; // za n = 2 nema lakog para s uništenom cestom

    // BFS po komplementu iz svakog teškog vrha
    vector<int> dist(n), unvis, rest, que(n);
    vector<char> mark(n, 0); // mark[w] = 1 ako je cesta (trenutni vrh, w) uništena
    unvis.reserve(n); rest.reserve(n);
    for (int s = 0; s < n; s++) {
        if (!heavy[s]) continue;
        unvis.clear();
        for (int v = 0; v < n; v++) {
            dist[v] = -1;
            if (v != s) unvis.push_back(v);
        }
        dist[s] = 0;
        int qh = 0, qt = 0;
        que[qt++] = s;
        while (qh < qt && !unvis.empty()) {
            int u = que[qh++];
            for (int i = start[u]; i < start[u + 1]; i++) mark[adj[i]] = 1;
            rest.clear();
            for (int w : unvis) {
                if (mark[w]) {
                    rest.push_back(w);      // cesta u-w je uništena, w ostaje neposjećen
                } else {
                    dist[w] = dist[u] + 1;  // cesta u-w postoji
                    que[qt++] = w;
                }
            }
            unvis.swap(rest);
            for (int i = start[u]; i < start[u + 1]; i++) mark[adj[i]] = 0;
        }
        // par (s, v) brojimo jednom: v lak, ili v težak s većim indeksom
        for (int v = 0; v < n; v++) {
            if (dist[v] <= 0) continue;
            if (!heavy[v] || v > s) ans[dist[v]]++;
        }
    }

    for (int k = 1; k < n; k++) printf("%lld%c", ans[k], k + 1 < n ? ' ' : '\n');
    return 0;
}
