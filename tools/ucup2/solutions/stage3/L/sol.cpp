// 2nd Universal Cup, Stage 3: Binjiang - L. Partially Free Meal
// Sortiramo jela po b. Ako je x-to jelo ono s najvećim b, ostalih k-1 jela su
// k-1 najmanjih a među prvih x-1 jela: w(k,x) = S(x-1,k-1) + a_x + b_x.
// S(x,j) daje perzistentno segmentno stablo, a optimalni x je monoton po k,
// pa sve odgovore računamo tehnikom "podijeli pa vladaj". Složenost O(n log^2 n).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int MAXN = 200000;
const int MAXNODES = MAXN * 19 + 5;

// Perzistentno segmentno stablo nad rangovima vrijednosti a.
int lijevo[MAXNODES], desno[MAXNODES], broj[MAXNODES];
ll zbroj[MAXNODES];
int brojCvorova = 0;

int n;
int korijen[MAXN + 1];      // korijen[x] = verzija stabla s prvih x jela (po b)
ll a[MAXN + 1], b[MAXN + 1]; // jela sortirana po b, indeksi 1..n
ll odgovor[MAXN + 1];

// Nova verzija stabla: u verziju "stari" dodaje element ranga "poz" vrijednosti "vr".
// Iterativno: kopiramo čvorove na putu od korijena do lista.
int dodaj(int stari, int poz, ll vr) {
    int noviKorijen = ++brojCvorova;
    int cvor = noviKorijen, lo = 0, hi = n - 1;
    while (true) {
        lijevo[cvor] = lijevo[stari];
        desno[cvor] = desno[stari];
        broj[cvor] = broj[stari] + 1;
        zbroj[cvor] = zbroj[stari] + vr;
        if (lo == hi) break;
        int mid = (lo + hi) / 2;
        int novi = ++brojCvorova;
        if (poz <= mid) {
            lijevo[cvor] = novi;
            stari = lijevo[stari];
            hi = mid;
        } else {
            desno[cvor] = novi;
            stari = desno[stari];
            lo = mid + 1;
        }
        cvor = novi;
    }
    return noviKorijen;
}

// Zbroj j najmanjih elemenata u verziji s korijenom "cvor" (pretpostavka: j <= broj[cvor]).
ll najmanjih(int cvor, int j) {
    ll rez = 0;
    while (j > 0) {
        if (broj[cvor] == j) { rez += zbroj[cvor]; break; }
        // svaki list sadrži najviše jedan element, pa ovdje cvor nije list
        if (broj[lijevo[cvor]] >= j) {
            cvor = lijevo[cvor];
        } else {
            rez += zbroj[lijevo[cvor]];
            j -= broj[lijevo[cvor]];
            cvor = desno[cvor];
        }
    }
    return rez;
}

// Cijena najboljeg izbora k jela u kojem je x-to jelo (po b) ono s najvećim b; x >= k.
inline ll w(int k, int x) {
    return najmanjih(korijen[x - 1], k - 1) + a[x] + b[x];
}

// Računa odgovore za k iz [kl, kr] znajući da optimalni x leži u [xl, xr].
void rijesi(int kl, int kr, int xl, int xr) {
    if (kl > kr) return;
    int k = (kl + kr) / 2;
    ll najbolje = LLONG_MAX;
    int gdje = -1;
    for (int x = max(xl, k); x <= xr; x++) {
        ll c = w(k, x);
        if (c < najbolje) { najbolje = c; gdje = x; }
    }
    odgovor[k] = najbolje;
    rijesi(kl, k - 1, xl, gdje);   // dubina rekurzije je O(log n)
    rijesi(k + 1, kr, gdje, xr);
}

int main() {
    if (scanf("%d", &n) != 1) return 0;
    vector<pair<ll, ll>> jela(n); // (b, a)
    for (auto &j : jela) scanf("%lld %lld", &j.second, &j.first);
    sort(jela.begin(), jela.end());
    for (int i = 1; i <= n; i++) { b[i] = jela[i - 1].first; a[i] = jela[i - 1].second; }

    // rang[i] = položaj jela i u poretku po a (izjednačenja po indeksu), svi rangovi različiti
    vector<int> red(n), rang(n + 1);
    iota(red.begin(), red.end(), 1);
    sort(red.begin(), red.end(), [](int p, int q) { return a[p] != a[q] ? a[p] < a[q] : p < q; });
    for (int r = 0; r < n; r++) rang[red[r]] = r;

    korijen[0] = 0; // čvor 0 je prazno stablo (sva polja 0, djeca pokazuju na 0)
    for (int i = 1; i <= n; i++) korijen[i] = dodaj(korijen[i - 1], rang[i], a[i]);

    rijesi(1, n, 1, n);
    for (int k = 1; k <= n; k++) printf("%lld\n", odgovor[k]);
    return 0;
}
