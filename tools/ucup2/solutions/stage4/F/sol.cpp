// 2nd Universal Cup, Stage 4: Taipei – F "Fun on Tree"
// HLD + dva segmentna stabla (zbrajanje na intervalu, maksimum s najmanjim indeksom).
// Složenost: O((n + q) log^2 n).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

// Kandidat za odgovor: (vrijednost, indeks čvora). Bolji je onaj s većom
// vrijednošću, a pri jednakoj vrijednosti onaj s manjim indeksom.
struct Kand {
    ll v;
    int id;
};
static const Kand PRAZNO = {LLONG_MIN, INT_MAX};

static inline Kand bolji(const Kand &a, const Kand &b) {
    if (a.v != b.v) return a.v > b.v ? a : b;
    return a.id < b.id ? a : b;
}

// Segmentno stablo: zbrajanje na intervalu, postavljanje jedne pozicije, maksimum na intervalu.
struct SegStablo {
    int n;
    vector<Kand> mx;
    vector<ll> lz;

    void izgradi(const vector<Kand> &a) {
        n = a.size();
        mx.assign(4 * n, PRAZNO);
        lz.assign(4 * n, 0);
        izgradi(1, 0, n - 1, a);
    }
    void izgradi(int o, int l, int r, const vector<Kand> &a) {
        if (l == r) { mx[o] = a[l]; return; }
        int m = (l + r) / 2;
        izgradi(2 * o, l, m, a);
        izgradi(2 * o + 1, m + 1, r, a);
        mx[o] = bolji(mx[2 * o], mx[2 * o + 1]);
    }
    void primijeni(int o, ll d) { mx[o].v += d; lz[o] += d; }
    void spusti(int o) {
        if (lz[o]) {
            primijeni(2 * o, lz[o]);
            primijeni(2 * o + 1, lz[o]);
            lz[o] = 0;
        }
    }
    void dodaj(int o, int l, int r, int a, int b, ll d) {
        if (a <= l && r <= b) { primijeni(o, d); return; }
        spusti(o);
        int m = (l + r) / 2;
        if (a <= m) dodaj(2 * o, l, m, a, b, d);
        if (b > m) dodaj(2 * o + 1, m + 1, r, a, b, d);
        mx[o] = bolji(mx[2 * o], mx[2 * o + 1]);
    }
    void postavi(int o, int l, int r, int p, const Kand &k) {
        if (l == r) { mx[o] = k; return; }
        spusti(o);
        int m = (l + r) / 2;
        if (p <= m) postavi(2 * o, l, m, p, k);
        else postavi(2 * o + 1, m + 1, r, p, k);
        mx[o] = bolji(mx[2 * o], mx[2 * o + 1]);
    }
    Kand upit(int o, int l, int r, int a, int b) {
        if (a <= l && r <= b) return mx[o];
        spusti(o);
        int m = (l + r) / 2;
        Kand res = PRAZNO;
        if (a <= m) res = upit(2 * o, l, m, a, b);
        if (b > m) res = bolji(res, upit(2 * o + 1, m + 1, r, a, b));
        return res;
    }
    // javno sučelje; prazan interval (a > b) je dopušten
    void dodaj(int a, int b, ll d) { if (a <= b) dodaj(1, 0, n - 1, a, b, d); }
    void postavi(int p, const Kand &k) { postavi(1, 0, n - 1, p, k); }
    Kand upit(int a, int b) { return a <= b ? upit(1, 0, n - 1, a, b) : PRAZNO; }
};

int n, q;
vector<int> rod, vel, teski, vrh, poz;
vector<ll> dub;   // dub[u] = udaljenost od korijena do u
SegStablo T1;     // na poziciji poz[j]: f(j) = dub[j] - a[j]
SegStablo T2;     // na poziciji poz[u]: g(u) = max f(j) - 2 dub[u] po j iz "lakog dijela" od u

// Laki dio čvora u: podstablo od u bez podstabla njegova teškog djeteta.
// U HLD poretku to su pozicija poz[u] i interval iza teškog podstabla.
Kand lakiDio(int u) {
    Kand k = T1.upit(poz[u], poz[u]);
    if (teski[u]) k = bolji(k, T1.upit(poz[u] + 1 + vel[teski[u]], poz[u] + vel[u] - 1));
    k.v -= 2 * dub[u];
    return k;
}

int main() {
    scanf("%d %d", &n, &q);
    vector<ll> a(n + 1);
    for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
    rod.assign(n + 1, 0); vel.assign(n + 1, 1); teski.assign(n + 1, 0);
    vrh.assign(n + 1, 0); poz.assign(n + 1, 0); dub.assign(n + 1, 0);
    // Roditelj ima manji indeks od djeteta, pa nam ne treba DFS:
    // dubine računamo petljom unaprijed, veličine podstabala petljom unatrag.
    for (int i = 2; i <= n; i++) {
        ll w;
        scanf("%d %lld", &rod[i], &w);
        dub[i] = dub[rod[i]] + w;
    }
    for (int i = n; i >= 2; i--) vel[rod[i]] += vel[i];
    for (int i = 2; i <= n; i++)
        if (!teski[rod[i]] || vel[i] > vel[teski[rod[i]]]) teski[rod[i]] = i;
    // HLD poredak: čvor, zatim cijelo teško podstablo, zatim laka podstabla.
    vector<int> slob(n + 1);   // sljedeća slobodna pozicija za lako dijete
    vrh[1] = 1; poz[1] = 0;
    slob[1] = 1 + (teski[1] ? vel[teski[1]] : 0);
    for (int v = 2; v <= n; v++) {
        int p = rod[v];
        if (v == teski[p]) { poz[v] = poz[p] + 1; vrh[v] = vrh[p]; }
        else { poz[v] = slob[p]; slob[p] += vel[v]; vrh[v] = v; }
        slob[v] = poz[v] + 1 + (teski[v] ? vel[teski[v]] : 0);
    }

    vector<Kand> poc(n);
    for (int j = 1; j <= n; j++) poc[poz[j]] = {dub[j] - a[j], j};
    T1.izgradi(poc);
    for (int u = 1; u <= n; u++) poc[poz[u]] = lakiDio(u);
    T2.izgradi(poc);

    while (q--) {
        int x, y;
        ll v;
        scanf("%d %d %lld", &x, &y, &v);
        // --- promjena: a[j] += v na podstablu od y, tj. f(j) -= v ---
        int l = poz[y], r = poz[y] + vel[y] - 1;
        T1.dodaj(l, r, -v);
        T2.dodaj(l, r, -v);   // za u u podstablu od y cijeli laki dio je u podstablu od y
        // pravi predci od y kojima je y u lakom dijelu: roditelji vrhova lanaca na putu do korijena
        for (int u = y; vrh[u] != 1;) {
            int p = rod[vrh[u]];
            T2.postavi(poz[p], lakiDio(p));
            u = p;
        }
        // --- upit: max po j od dub[x] + f(j) - 2 dub[lca(x, j)] ---
        Kand odg = T1.upit(poz[x], poz[x] + vel[x] - 1);   // lca = x
        odg.v -= 2 * dub[x];
        for (int u = x;;) {
            int t = vrh[u];
            // predci na istom lancu iznad u: put prema x ide teškim bridom
            odg = bolji(odg, T2.upit(poz[t], poz[u] - 1));
            if (t == 1) break;
            // laki brid (p, t): lca = p, j u podstablu od p izvan podstabla od t
            int p = rod[t];
            Kand k = bolji(T1.upit(poz[p], poz[t] - 1),
                           T1.upit(poz[t] + vel[t], poz[p] + vel[p] - 1));
            k.v -= 2 * dub[p];
            odg = bolji(odg, k);
            u = p;
        }
        printf("%d %lld\n", odg.id, odg.v + dub[x]);
    }
    return 0;
}
