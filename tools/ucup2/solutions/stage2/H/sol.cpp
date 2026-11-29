// 2nd Universal Cup, Stage 2 (SPb) - H "Very Sparse Table"
// Rekurzivna podjela na blokove velicine B ~ sqrt(m):
//   * u svakom bloku [s, e] bridovi "prefiksa" s -> v i "sufiksa" v -> e,
//   * izmedu svake dvije granice blokova izravan brid,
//   * unutrasnjost svakog bloka (s+1 .. e-1) rjesava se rekurzivno.
// Velicinu bloka na svakoj razini bira mali DP koji minimizira broj bridova.
#include <bits/stdc++.h>
using namespace std;

static const int LIM = 1024;      // najveca dopustena velicina bloka
static long long g[LIM + 1];      // g[m] = najmanji broj bridova za segment duljine m <= LIM
static int bestB[LIM + 1];        // optimalna velicina bloka za segment duljine m <= LIM

// Bridovi prefiksa i sufiksa u bloku duljine s (brid s -> e broji se jednom).
static long long blockEdges(long long s) { return s >= 2 ? 2 * s - 3 : 0; }
// Cijena unutrasnjosti bloka duljine s (segment duljine s - 2).
static long long inner(long long s) { return s >= 3 ? g[s - 2] : 0; }

// Najbolja velicina bloka za segment duljine m (m >= 4); tablica g mora biti
// popunjena za sve duljine manje od min(m, LIM + 1).
static pair<long long, int> evaluate(long long m) {
    long long best = LLONG_MAX;
    int arg = 2;
    for (int B = 2; B <= LIM && B < m; B++) {
        long long c = (m + B - 1) / B;          // broj blokova
        long long last = m - (c - 1) * B;       // duljina zadnjeg bloka
        long long cost = (c - 1) * (blockEdges(B) + inner(B)) + blockEdges(last) + inner(last)
                         + c * (c - 1) / 2;     // parovi nesusjednih granica
        if (cost < best) { best = cost; arg = B; }
    }
    return {best, arg};
}

static int topN, topB;

// Velicina bloka za segment duljine m (m >= 4).
static int chooseB(int m) {
    if (m <= LIM) return bestB[m];
    return topB;   // samo cijeli niz moze biti dulji od LIM
}

int main() {
    for (int m = 0; m <= LIM; m++) {
        if (m <= 3) { g[m] = 0; bestB[m] = 0; continue; }
        auto [cost, B] = evaluate(m);
        g[m] = cost; bestB[m] = B;
    }

    int n;
    if (scanf("%d", &n) != 1) return 0;
    topN = n;
    if (n > LIM) topB = evaluate(n).second;

    // ---- izgradnja: iterativno, stogom segmenata [L, R] ----
    vector<array<int, 3>> edges;   // (a, b, c): dodajemo a -> c preko b
    vector<pair<int, int>> st;
    st.push_back({0, n});
    vector<int> bnd;
    while (!st.empty()) {
        auto [L, R] = st.back();
        st.pop_back();
        int m = R - L;
        if (m <= 3) continue;      // put jedinicnim bridovima ima najvise 3 brida
        int B = chooseB(m);
        bnd.clear();
        for (int x = L; x < R; x += B) bnd.push_back(x);
        bnd.push_back(R);
        int c = (int)bnd.size() - 1;
        for (int i = 0; i < c; i++) {
            int s = bnd[i], e = bnd[i + 1];
            // prefiksi: s -> v (ukljucujuci s -> e)
            for (int v = s + 2; v <= e; v++) edges.push_back({s, v - 1, v});
            // sufiksi: v -> e
            for (int v = e - 2; v > s; v--) edges.push_back({v, v + 1, e});
            if (e - s - 2 >= 4) st.push_back({s + 1, e - 1});
        }
        // izravni bridovi izmedu svih parova granica
        for (int i = 0; i < c; i++)
            for (int j = i + 2; j <= c; j++) edges.push_back({bnd[i], bnd[j - 1], bnd[j]});
    }

    printf("%d\n", (int)edges.size());
    for (auto &e : edges) printf("%d %d %d\n", e[0], e[1], e[2]);
    fflush(stdout);

    // ---- upiti ----
    int q;
    if (scanf("%d", &q) != 1) return 0;
    while (q--) {
        int l, r;
        if (scanf("%d %d", &l, &r) != 2) return 0;
        int L = 0, R = n;
        vector<int> path;
        while (true) {
            if (r - l <= 3) {                      // dovoljni su jedinicni bridovi
                for (int v = l; v <= r; v++) path.push_back(v);
                break;
            }
            int B = chooseB(R - L);
            int i = (l - L) / B;                   // blok s pocetkom s <= l < e
            int j = (r - L - 1) / B;               // blok s s' < r <= e'
            int s = L + i * B, e = min(R, s + B);
            if (i != j) {
                int s2 = L + j * B;
                path.push_back(l);
                path.push_back(e);                 // sufiks l -> e
                if (s2 != e) path.push_back(s2);   // brid izmedu granica
                path.push_back(r);                 // prefiks s2 -> r
                break;
            }
            if (l == s || r == e) {                // izravan brid prefiksa ili sufiksa
                path.push_back(l);
                path.push_back(r);
                break;
            }
            L = s + 1; R = e - 1;                  // spustamo se u unutrasnjost bloka
        }
        for (size_t t = 0; t < path.size(); t++) printf(t ? " %d" : "%d", path[t]);
        printf("\n");
        fflush(stdout);
    }
    return 0;
}
