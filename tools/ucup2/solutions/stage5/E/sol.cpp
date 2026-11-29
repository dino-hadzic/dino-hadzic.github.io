// 2nd Universal Cup, Stage 5: Northern – E "Elimination Race"
// Za svakog natjecatelja p: bipartitni graf utrke – ostali natjecatelji, brid (r, q) postoji
// ako je p u utrci r brži od q. p može pobijediti <=> postoji savršeno sparivanje.
// Sparivanje: Kuhnov algoritam s bitsetovima + ponovna uporaba sparivanja prethodnog natjecatelja.
// Redoslijed utrka iz sparivanja: šetnja po funkcijskom grafu "spareni -> zadnji živi", O(n^2).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long ull;
const int MAXN = 500, W = (MAXN + 63) / 64;

int n, m;                               // m = n - 1 utrka
static int ord_[MAXN][MAXN];            // ord_[r][i] = natjecatelj na mjestu i u utrci r
static int pos_[MAXN][MAXN];            // pos_[r][q] = mjesto natjecatelja q u utrci r
static ull suf[MAXN][MAXN][W];          // suf[r][i] = skup natjecatelja na mjestima > i u utrci r

int cur;                                // natjecatelj za kojeg trenutno rješavamo
int matchR[MAXN], matchP[MAXN];         // utrka -> natjecatelj, natjecatelj -> utrka (-1 = slobodan)
ull freeP[W], unvis[W];                 // slobodni natjecatelji; neposjećeni u trenutnom DFS-u

// susjedi utrke r u grafu natjecatelja cur: svi sporiji od cur u toj utrci
inline const ull* row(int r) { return suf[r][pos_[r][cur]]; }

// Kuhnov DFS: pokušaj naći povećavajući put iz utrke r (dubina rekurzije <= n - 1 < 500)
bool dfs(int r) {
    const ull* a = row(r);
    // prvo pogledaj postoji li slobodan susjed (kraj povećavajućeg puta)
    for (int k = 0; k < W; k++) {
        ull w = a[k] & freeP[k];
        if (w) {
            int q = k * 64 + __builtin_ctzll(w);
            freeP[k] &= ~(1ULL << (q & 63));
            matchR[r] = q; matchP[q] = r;
            return true;
        }
    }
    // inače probaj preusmjeriti utrku nekog još neposjećenog susjeda
    for (int k = 0; k < W; k++) {
        ull w;
        while ((w = a[k] & unvis[k]) != 0) {
            int q = k * 64 + __builtin_ctzll(w);
            unvis[k] &= ~(1ULL << (q & 63));
            if (dfs(matchP[q])) {
                matchR[r] = q; matchP[q] = r;
                return true;
            }
        }
    }
    return false;
}

// Savršeno sparivanje za natjecatelja cur; kreće od ostatka sparivanja prethodnog natjecatelja.
bool savrsenoSparivanje() {
    for (int q = 0; q < n; q++) matchP[q] = -1;
    for (int r = 0; r < m; r++) {
        int q = matchR[r];
        // stari brid vrijedi i dalje samo ako je cur u utrci r brži od q (q == cur također otpada)
        if (q != -1 && pos_[r][cur] < pos_[r][q]) matchP[q] = r;
        else matchR[r] = -1;
    }
    memset(freeP, 0, sizeof freeP);
    for (int q = 0; q < n; q++)
        if (q != cur && matchP[q] == -1) freeP[q >> 6] |= 1ULL << (q & 63);
    for (int r = 0; r < m; r++) {
        if (matchR[r] != -1) continue;
        memset(unvis, 0, sizeof unvis);
        for (int q = 0; q < n; q++)
            if (q != cur) unvis[q >> 6] |= 1ULL << (q & 63);
        if (!dfs(r)) return false;      // utrka r se ne može spariti => nema savršenog sparivanja
    }
    return true;
}

// Iz savršenog sparivanja (matchP) složi redoslijed utrka u kojem cur pobjeđuje.
void redoslijed(vector<int>& res) {
    static bool ziv[MAXN], naStogu[MAXN];
    static int ptr[MAXN], stog[MAXN], gdje[MAXN];
    for (int q = 0; q < n; q++) { ziv[q] = true; naStogu[q] = false; }
    for (int r = 0; r < m; r++) ptr[r] = n - 1;
    res.clear();
    int vrh = 0, kandidat = 0;
    while ((int)res.size() < m) {
        if (vrh == 0) {                 // započni novu šetnju od bilo kojeg živog natjecatelja
            while (!ziv[kandidat] || kandidat == cur) kandidat++;
            stog[vrh] = kandidat; gdje[kandidat] = vrh; naStogu[kandidat] = true; vrh++;
        }
        int v = stog[vrh - 1], r = matchP[v];
        while (!ziv[ord_[r][ptr[r]]]) ptr[r]--;         // pokazivač se samo smanjuje
        int u = ord_[r][ptr[r]];        // zadnji živi u utrci sparenoj s v (nikad nije cur)
        if (!naStogu[u]) {
            stog[vrh] = u; gdje[u] = vrh; naStogu[u] = true; vrh++;
            continue;
        }
        // ciklus stog[j..vrh-1]: utrka natjecatelja stog[i] izbacuje sljedećeg na ciklusu
        int j = gdje[u];
        for (int i = j; i < vrh; i++) res.push_back(matchP[stog[i]]);
        for (int i = j; i < vrh; i++) { ziv[stog[i]] = false; naStogu[stog[i]] = false; }
        vrh = j;
    }
}

int main() {
    if (scanf("%d", &n) != 1) return 0;
    m = n - 1;
    for (int r = 0; r < m; r++) {
        for (int i = 0; i < n; i++) {
            if (scanf("%d", &ord_[r][i]) != 1) return 0;
            ord_[r][i]--;
            pos_[r][ord_[r][i]] = i;
        }
        // suf[r][n-1] je prazan; suf[r][i] = suf[r][i+1] + natjecatelj na mjestu i+1
        for (int i = n - 2; i >= 0; i--) {
            memcpy(suf[r][i], suf[r][i + 1], sizeof(ull) * W);
            int q = ord_[r][i + 1];
            suf[r][i][q >> 6] |= 1ULL << (q & 63);
        }
    }
    for (int r = 0; r < m; r++) matchR[r] = -1;
    string out;
    vector<int> res;
    for (cur = 0; cur < n; cur++) {
        if (!savrsenoSparivanje()) { out += "No\n"; continue; }
        redoslijed(res);
        out += "Yes\n";
        for (int i = 0; i < m; i++) {
            out += to_string(res[i] + 1);
            out += (i + 1 < m ? ' ' : '\n');
        }
    }
    fputs(out.c_str(), stdout);
    return 0;
}
