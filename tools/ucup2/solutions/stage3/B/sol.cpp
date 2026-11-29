// Palindromic Beads (2nd Universal Cup, Stage 3: Binjiang, zadatak B)
// Parovi istobojnih vrhova obrađuju se silazno po udaljenosti; f[i] = 2 + max f[j] po svim
// već obrađenim parovima čiji put sadrži put para i. Uvjet "put sadrži put" postaje upit
// najveće vrijednosti u pravokutniku nad točkama (st[a], st[b]) -> stablo segmenata u
// čijem svakom čvoru je još jedno stablo segmenata. Složenost O(n log^2 n).
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> adj;
vector<int> st, en, dep;      // st[v] = redni broj u DFS obilasku, en[v] = najveći st u podstablu
vector<vector<int>> up;       // up[k][v] = 2^k-ti predak vrha v (binarno podizanje)
int LOG = 1;

int lca(int a, int b) {
    if (dep[a] < dep[b]) swap(a, b);
    int diff = dep[a] - dep[b];
    for (int k = 0; k < LOG; k++)
        if (diff >> k & 1) a = up[k][a];
    if (a == b) return a;
    for (int k = LOG - 1; k >= 0; k--)
        if (up[k][a] != up[k][b]) { a = up[k][a]; b = up[k][b]; }
    return up[0][a];
}

// ---- dvodimenzionalna struktura: ubaci točku s vrijednošću, najveća vrijednost u pravokutniku ----
// Točke su unaprijed poznate i poredane po x (rang 0..m-1). Na razini k blok b pokriva rangove
// [b*2^k, (b+1)*2^k); u njemu su y-koordinate sortirane (ys[k]) i nad njima je malo stablo
// segmenata za maksimum (seg[k], blok s početkom s i duljinom L zauzima seg[k][2s .. 2s+2L-1]).
int m;                         // broj točaka (parova)
int LEV;                       // broj razina
vector<int> xs;                // x-koordinate po rangu (rastuće)
vector<vector<int>> ys, seg;

void build2d(const vector<pair<int, int>>& pts) {   // pts sortirane po x
    m = pts.size();
    LEV = 1;
    while ((1 << (LEV - 1)) < m) LEV++;
    xs.resize(m);
    ys.assign(LEV, vector<int>(m));
    seg.assign(LEV, vector<int>(2 * m, 0));
    for (int i = 0; i < m; i++) { xs[i] = pts[i].first; ys[0][i] = pts[i].second; }
    for (int k = 1; k < LEV; k++) {
        int half = 1 << (k - 1);
        for (int s = 0; s < m; s += 2 * half) {
            int mid = min(m, s + half), e = min(m, s + 2 * half);
            merge(ys[k - 1].begin() + s, ys[k - 1].begin() + mid,
                  ys[k - 1].begin() + mid, ys[k - 1].begin() + e, ys[k].begin() + s);
        }
    }
}

// točka ranga r s y-koordinatom y dobiva vrijednost val
void update2d(int r, int y, int val) {
    for (int k = 0; k < LEV; k++) {
        int s = (r >> k) << k, L = min(1 << k, m - s);
        int pos = lower_bound(ys[k].begin() + s, ys[k].begin() + s + L, y) - (ys[k].begin() + s);
        int* t = seg[k].data() + 2 * s;
        for (int i = pos + L; i >= 1; i >>= 1) t[i] = max(t[i], val);
    }
}

// najveća vrijednost u bloku b razine k među točkama s y u [ylo, yhi]
int queryBlock(int k, int b, int ylo, int yhi) {
    int s = b << k, L = min(1 << k, m - s);
    auto first = ys[k].begin() + s;
    int l = lower_bound(first, first + L, ylo) - first;
    int r = upper_bound(first, first + L, yhi) - first;
    const int* t = seg[k].data() + 2 * s;
    int res = 0;
    for (l += L, r += L; l < r; l >>= 1, r >>= 1) {
        if (l & 1) res = max(res, t[l++]);
        if (r & 1) res = max(res, t[--r]);
    }
    return res;
}

// najveća vrijednost među ubačenim točkama s x u [xlo, xhi] i y u [ylo, yhi] (0 ako ih nema)
int query2d(int xlo, int xhi, int ylo, int yhi) {
    if (xlo > xhi || ylo > yhi) return 0;
    int l = lower_bound(xs.begin(), xs.end(), xlo) - xs.begin();
    int r = upper_bound(xs.begin(), xs.end(), xhi) - xs.begin();
    int res = 0;
    for (int k = 0; l < r; k++, l >>= 1, r >>= 1) {
        if (l & 1) res = max(res, queryBlock(k, l++, ylo, yhi));
        if (r & 1) res = max(res, queryBlock(k, --r, ylo, yhi));
    }
    return res;
}

int main() {
    scanf("%d", &n);
    vector<int> first(n + 1, 0);
    struct Pair { int u, v, d; };          // st[u] < st[v], d = udaljenost
    vector<Pair> pairs;
    for (int i = 1; i <= n; i++) {
        int c;
        scanf("%d", &c);
        if (first[c]) pairs.push_back({first[c], i, 0});
        else first[c] = i;
    }
    adj.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // iterativni DFS iz korijena 1: st, en, dubine, roditelji
    while ((1 << LOG) < n) LOG++;
    up.assign(LOG, vector<int>(n + 1, 1));
    st.assign(n + 1, 0); en.assign(n + 1, 0); dep.assign(n + 1, 0);
    {
        vector<int> stack = {1}, idx(n + 1, 0);
        int timer = 0;
        st[1] = ++timer;
        while (!stack.empty()) {
            int v = stack.back();
            if (idx[v] < (int)adj[v].size()) {
                int w = adj[v][idx[v]++];
                if (w == up[0][v]) continue;
                up[0][w] = v;
                dep[w] = dep[v] + 1;
                st[w] = ++timer;
                stack.push_back(w);
            } else {
                en[v] = timer;
                stack.pop_back();
            }
        }
    }
    for (int k = 1; k < LOG; k++)
        for (int v = 1; v <= n; v++) up[k][v] = up[k - 1][up[k - 1][v]];

    int answer = 1;                        // jedna kuglica je uvijek palindrom
    if (pairs.empty()) { printf("%d\n", answer); return 0; }

    for (auto& p : pairs) {
        if (st[p.u] > st[p.v]) swap(p.u, p.v);
        p.d = dep[p.u] + dep[p.v] - 2 * dep[lca(p.u, p.v)];
    }
    // točke (st[u], st[v]) poredane po x; rang točke = njezin indeks u tom poretku
    sort(pairs.begin(), pairs.end(), [](const Pair& a, const Pair& b) { return st[a.u] < st[b.u]; });
    vector<pair<int, int>> pts;
    for (auto& p : pairs) pts.push_back({st[p.u], st[p.v]});
    build2d(pts);

    // obrada silazno po udaljenosti
    vector<int> order(pairs.size());
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) { return pairs[a].d > pairs[b].d; });

    for (int id : order) {
        int u = pairs[id].u, v = pairs[id].v, d = pairs[id].d;
        int best;
        if (en[u] < st[v]) {
            // u nije predak od v: jedan kraj u podstablu od u, drugi u podstablu od v
            best = query2d(st[u], en[u], st[v], en[v]);
        } else {
            // u je predak od v: p = dijete od u prema v
            int p = 0;
            for (int w : adj[u])
                if (w != up[0][u] && st[w] <= st[v] && st[v] <= en[w]) { p = w; break; }
            // jedan kraj izvan podstabla od p, drugi u podstablu od v
            best = max(query2d(1, st[p] - 1, st[v], en[v]),
                       query2d(st[v], en[v], en[p] + 1, n));
        }
        int f = best + 2;
        answer = max(answer, f + (d >= 2 ? 1 : 0));   // srednja kuglica ako put ima unutarnji vrh
        update2d(id, st[v], f);
    }
    printf("%d\n", answer);
    return 0;
}
