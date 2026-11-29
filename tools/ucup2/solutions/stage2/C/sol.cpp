// 2nd Universal Cup, Stage 2: SPb – C "Many Many Cycles"
// Odgovor = gcd duljina svih ciklusa koji imaju najviše dva brida izvan razapinjuće šume.
// Ekvivalentno: gcd svih duljina osnovnih ciklusa L_e i svih brojeva 2 * |P_e ∩ P_f|,
// gdje je P_e put u stablu između krajeva brida e koji nije u stablu.
// Koristimo DFS stablo: tada je svaki P_e "okomit" (od vrha do njegova pretka),
// pa je presjek dvaju putova dio jednog lanca i duljina mu je razlika težinskih dubina.
// Složenost: O(k * (n + k)) za k = broj bridova izvan šume, memorija O(n + m).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    vector<int> ea(m), eb(m);
    vector<ll> ec(m);
    vector<vector<pair<int, int>>> adj(n + 1); // (susjed, indeks brida)
    for (int i = 0; i < m; i++) {
        scanf("%d %d %lld", &ea[i], &eb[i], &ec[i]);
        adj[ea[i]].push_back({eb[i], i});
        adj[eb[i]].push_back({ea[i], i});
    }

    // --- iterativni DFS: roditelj, dubina, težinska dubina wd, redoslijed obilaska ---
    vector<int> par(n + 1, 0), dep(n + 1, 0), it(n + 1, 0), order;
    vector<ll> wd(n + 1, 0);
    vector<char> seen(n + 1, 0), isTree(m, 0);
    order.reserve(n);
    for (int r = 1; r <= n; r++) {
        if (seen[r]) continue;
        seen[r] = 1;
        vector<int> st = {r};
        order.push_back(r);
        while (!st.empty()) {
            int v = st.back();
            if (it[v] == (int)adj[v].size()) { st.pop_back(); continue; }
            auto [to, id] = adj[v][it[v]++];
            if (seen[to]) continue;
            seen[to] = 1;
            isTree[id] = 1;
            par[to] = v;
            dep[to] = dep[v] + 1;
            wd[to] = wd[v] + ec[id];
            order.push_back(to);
            st.push_back(to);
        }
    }

    // --- bridovi izvan stabla: u DFS stablu uvijek spajaju vrh (lo) s njegovim pretkom (hi) ---
    vector<int> lo, hi;
    ll g = 0;
    for (int i = 0; i < m; i++) {
        if (isTree[i]) continue;
        int a = ea[i], b = eb[i];
        if (dep[a] < dep[b]) swap(a, b);
        lo.push_back(a);
        hi.push_back(b);
        g = __gcd(g, wd[a] - wd[b] + ec[i]); // duljina osnovnog ciklusa
    }
    int k = lo.size();

    // --- parovi bridova izvan stabla ---
    // Za fiksni e = (u, v): wl[x] = težinska dubina vrha lca(u, x) (ili -1 ako su u različitim stablima).
    // Presjek putova P_e i P_f, f = (x, y), ima duljinu wl[x] - max(wd[v], wd[y]) ako je to pozitivno.
    vector<ll> wl(n + 1);
    vector<char> onPath(n + 1, 0);
    for (int e = 0; e < k; e++) {
        int u = lo[e];
        for (int v = u; v != 0; v = par[v]) onPath[v] = 1;
        for (int x : order) { // roditelj je u poretku uvijek prije djeteta
            if (onPath[x]) wl[x] = wd[x];
            else wl[x] = par[x] ? wl[par[x]] : -1;
        }
        for (int v = u; v != 0; v = par[v]) onPath[v] = 0;

        ll top = wd[hi[e]];
        for (int f = e + 1; f < k; f++) {
            ll len = wl[lo[f]] - max(top, wd[hi[f]]);
            if (len <= 0) continue;          // putovi nemaju zajednički brid
            len *= 2;
            if (g == 0 || len % g != 0) g = __gcd(g, len); // gcd se mijenja samo O(log) puta
        }
    }
    printf("%lld\n", g);
    return 0;
}
