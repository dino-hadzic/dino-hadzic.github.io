// 2nd Universal Cup, Stage 4: Taipei – D "Digit DP"
// Perzistentno (dijeljeno) segmentno stablo nad 2^n pozicija, O(n) po upitu.
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef unsigned long long ull;
const ll MOD = 998244353;
const ll INV2 = (MOD + 1) / 2;
const ll INV6 = 166374059; // 6^{-1} mod MOD

// Sažetak skupa brojeva: c = broj elemenata (mod MOD), e1 = zbroj,
// e2 = zbroj umnožaka svih parova, e3 = zbroj umnožaka svih trojki.
struct Agg {
    ll c, e1, e2, e3;
};

// Sažetak unije dvaju disjunktnih skupova.
static inline Agg spoji(const Agg &a, const Agg &b) {
    Agg r;
    r.c = (a.c + b.c) % MOD;
    r.e1 = (a.e1 + b.e1) % MOD;
    r.e2 = (a.e2 + b.e2 + a.e1 * b.e1) % MOD;
    r.e3 = (a.e3 + b.e3 + a.e2 * b.e1 % MOD + a.e1 * b.e2) % MOD;
    return r;
}

// Sažetak skupa u kojem je svakom elementu dodan x.
static inline Agg pomakni(const Agg &a, ll x) {
    if (x == 0) return a;
    ll c = a.c;
    ll c1 = (c - 1 + MOD) % MOD, c2 = (c - 2 + MOD) % MOD;
    ll b2 = c * c1 % MOD * INV2 % MOD;            // C(c, 2)
    ll b2m = c1 * c2 % MOD * INV2 % MOD;          // C(c-1, 2)
    ll b3 = c * c1 % MOD * c2 % MOD * INV6 % MOD; // C(c, 3)
    ll x2 = x * x % MOD, x3 = x2 * x % MOD;
    Agg r;
    r.c = c;
    r.e1 = (a.e1 + c * x) % MOD;
    r.e2 = (a.e2 + c1 * x % MOD * a.e1 + b2 * x2) % MOD;
    r.e3 = (a.e3 + c2 * x % MOD * a.e2 + b2m * x2 % MOD * a.e1 + b3 * x3) % MOD;
    return r;
}

// Čvor razine m pokriva 2^m uzastopnih pozicija. Vrijednosti e1, e2, e3 opisuju
// njegovo podstablo "u vlastitom okviru"; stvarne vrijednosti dobiju se pomakom
// za zbroj oznaka na bridovima od korijena do čvora.
struct Cvor {
    int dijete[2]; // indeksi djece
    int oznaka[2]; // oznaka na bridu prema djetetu: toliko se dodaje cijelom podstablu djeteta
    int e1, e2, e3;
};

int n, q;
vector<Cvor> st;
ll pot[105];     // pot[m] = 2^m mod MOD = broj listova čvora razine m
int L[105], R[105]; // L[m], R[m] = bit težine 2^m granica upita
ll X;            // vrijednost koja se dodaje u trenutnoj izmjeni

static inline Agg sazetak(int v, int m) {
    return Agg{pot[m], st[v].e1, st[v].e2, st[v].e3};
}

// Ponovno izračunaj sažetak čvora v (razine m) iz djece i oznaka na bridovima.
static void osvjezi(int v, int m) {
    Agg a = pomakni(sazetak(st[v].dijete[0], m - 1), st[v].oznaka[0]);
    Agg b = pomakni(sazetak(st[v].dijete[1], m - 1), st[v].oznaka[1]);
    Agg r = spoji(a, b);
    st[v].e1 = (int)r.e1; st[v].e2 = (int)r.e2; st[v].e3 = (int)r.e3;
}

// Izmjena: čvor v razine m >= 1 djelomično je pokriven intervalom [l, r].
// tl = prefiks čvora jednak je prefiksu od l (donja granica još "steže"),
// tr = isto za r. Vraća indeks (možda novog) čvora.
// Dubina rekurzije je najviše n <= 100.
int izmijeni(int v, int m, bool tl, bool tr) {
    if (v <= n) { // čvor početnog stabla dijele mnoge pozicije: kopiraj ga
        Cvor kopija = st[v];
        st.push_back(kopija);
        v = (int)st.size() - 1;
    }
    for (int b = 0; b < 2; b++) {
        if (b == 0 && tl && L[m - 1] == 1) continue; // lijevo dijete je cijelo ispod l
        if (b == 1 && tr && R[m - 1] == 0) continue; // desno dijete je cijelo iznad r
        bool ntl = tl && L[m - 1] == b;
        bool ntr = tr && R[m - 1] == b;
        if (m - 1 == 0 || (!ntl && !ntr)) {
            // dijete je potpuno pokriveno: samo povećaj oznaku na bridu
            st[v].oznaka[b] = (int)((st[v].oznaka[b] + X) % MOD);
        } else {
            int novo = izmijeni(st[v].dijete[b], m - 1, ntl, ntr);
            st[v].dijete[b] = novo;
        }
    }
    osvjezi(v, m);
    return v;
}

// Upit: sažetak presjeka podstabla čvora v (razine m >= 1) s [l, r], u okviru čvora v.
Agg upit(int v, int m, bool tl, bool tr) {
    Agg rez{0, 0, 0, 0};
    for (int b = 0; b < 2; b++) {
        if (b == 0 && tl && L[m - 1] == 1) continue;
        if (b == 1 && tr && R[m - 1] == 0) continue;
        bool ntl = tl && L[m - 1] == b;
        bool ntr = tr && R[m - 1] == b;
        int d = st[v].dijete[b];
        Agg a;
        if (m - 1 == 0 || (!ntl && !ntr)) a = sazetak(d, m - 1);
        else a = upit(d, m - 1, ntl, ntr);
        rez = spoji(rez, pomakni(a, st[v].oznaka[b]));
    }
    return rez;
}

int main() {
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<ll> a(n);
    for (int i = 0; i < n; i++) {
        scanf("%lld", &a[i]);
        a[i] %= MOD;
    }
    pot[0] = 1;
    for (int m = 1; m <= n; m++) pot[m] = pot[m - 1] * 2 % MOD;

    // Početno stablo: čvor s indeksom m je stablo T_m nad a_0..a_{m-1};
    // oba djeteta su isti čvor T_{m-1}, desnom se na bridu dodaje a_{m-1}.
    st.reserve((size_t)n + 2 + (size_t)2 * n * q);
    st.push_back(Cvor{{-1, -1}, {0, 0}, 0, 0, 0}); // T_0: jedan stroj s potrošnjom 0
    for (int m = 1; m <= n; m++) {
        st.push_back(Cvor{{m - 1, m - 1}, {0, (int)a[m - 1]}, 0, 0, 0});
        osvjezi(m, m);
    }
    int korijen = n;

    static char sl[128], sr[128];
    while (q--) {
        int t;
        scanf("%d %s %s", &t, sl, sr);
        // niz je zadan od najvišeg bita; L[m] je bit težine 2^m
        for (int i = 0; i < n; i++) {
            L[n - 1 - i] = sl[i] - '0';
            R[n - 1 - i] = sr[i] - '0';
        }
        if (t == 1) {
            scanf("%lld", &X);
            X %= MOD;
            korijen = izmijeni(korijen, n, true, true);
        } else {
            Agg r = upit(korijen, n, true, true);
            printf("%lld\n", r.e3);
        }
    }
    return 0;
}
