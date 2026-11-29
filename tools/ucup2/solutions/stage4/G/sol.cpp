// Game (Boundle) - brojimo konzistentne podskupove upita.
//
// Svaki upit s odgovorom opisuje "kutiju": po svakoj od 5 pozicija interval slova koja tajna
// riječ smije imati. Podskup upita je konzistentan akko je presjek njihovih kutija neprazan.
// Neka je f(k) broj konzistentnih podskupova veličine k. Tada je
//     odgovor(i) = (i-1)! * ( (n-i+1) * f(i-1) - i * f(i) ).
//
// f(k) dobivamo trikom "vrhovi minus bridovi": interval [l, r] sadrži r-l+1 točaka i r-l
// "bridova" (parova susjednih slova), razlika je točno 1. U 5 dimenzija radimo s udvostručenim
// koordinatama 0..50 (parna = slovo, neparna = brid između dva susjedna slova): svaka neprazna
// kutija sadrži točno jednu ćeliju više s parnim nego s neparnim brojem neparnih koordinata.
// Zato je f(k) = suma po svih 51^5 ćelija od  predznak(ćelija) * C(pokriva(ćelija), k),
// gdje je pokriva(ćelija) broj upita čija kutija sadrži ćeliju.
// Brojeve pokriva(...) računamo 4D prefiksnim sumama, sloj po sloj po prvoj koordinati,
// a sumu binomnih koeficijenata za sve k odjednom jednom konvolucijom (NTT).
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef unsigned long long ull;
const ll MOD = 998244353;
const int S = 51;                    // broj udvostručenih koordinata po dimenziji
const int S2 = S * S, S3 = S2 * S, S4 = S3 * S;

ll potencija(ll a, ll e) {
    ll r = 1;
    a %= MOD;
    while (e > 0) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}

// Iterativni NTT modulo 998244353 (primitivni korijen 3).
void ntt(vector<ll> &a, bool inverzno) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        ll w = potencija(3, (MOD - 1) / len);
        if (inverzno) w = potencija(w, MOD - 2);
        vector<ll> korijeni(len / 2);
        korijeni[0] = 1;
        for (int i = 1; i < len / 2; i++) korijeni[i] = korijeni[i - 1] * w % MOD;
        for (int i = 0; i < n; i += len)
            for (int j = 0; j < len / 2; j++) {
                ll u = a[i + j], v = a[i + j + len / 2] * korijeni[j] % MOD;
                a[i + j] = u + v >= MOD ? u + v - MOD : u + v;
                a[i + j + len / 2] = u - v < 0 ? u - v + MOD : u - v;
            }
    }
    if (inverzno) {
        ll inv = potencija(n, MOD - 2);
        for (ll &x : a) x = x * inv % MOD;
    }
}

struct Kutija {
    int lo[5], hi[5];                // granice u udvostručenim koordinatama (uključivo)
};

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<Kutija> kutije;
    vector<vector<int>> dodaj(S + 1), makni(S + 1);   // po sloju prve koordinate
    for (int i = 0; i < n; i++) {
        char upit[16], odg[16];
        scanf("%15s %15s", upit, odg);
        Kutija k;
        bool prazna = false;
        for (int p = 0; p < 5; p++) {
            int c = upit[p] - 'A', l, r;
            if (odg[p] == '=') l = r = c;
            else if (odg[p] == '<') l = 0, r = c - 1;     // tajno slovo je manje od c
            else l = c + 1, r = 25;                       // tajno slovo je veće od c
            if (l > r) prazna = true;
            k.lo[p] = 2 * l;
            k.hi[p] = 2 * r;
        }
        // Upit koji sam sebi proturječi (npr. "A" uz '<') nije ni u jednom konzistentnom podskupu.
        if (prazna) continue;
        dodaj[k.lo[0]].push_back(kutije.size());
        makni[k.hi[0] + 1].push_back(kutije.size());
        kutije.push_back(k);
    }

    // razlike[] je 4D polje razlika (po koordinatama 1..4) kutija aktivnih u trenutnom sloju.
    vector<int> razlike(S4, 0), pokriva(S4);
    auto azuriraj = [&](const Kutija &k, int predznak) {
        for (int maska = 0; maska < 16; maska++) {
            int indeks = 0, z = predznak;
            bool izvan = false;
            for (int d = 0; d < 4; d++) {
                int x;
                if (maska >> d & 1) { x = k.hi[d + 1] + 1; z = -z; }
                else x = k.lo[d + 1];
                if (x >= S) { izvan = true; break; }
                indeks = indeks * S + x;
            }
            if (!izvan) razlike[indeks] += z;
        }
    };

    // predznak4[indeks] = +1/-1 prema parnosti broja neparnih koordinata (dimenzije 1..4)
    vector<signed char> predznak4(S4);
    for (int i = 0; i < S4; i++) {
        int x = i, neparnih = 0;
        for (int d = 0; d < 4; d++) { neparnih += (x % S) & 1; x /= S; }
        predznak4[i] = (neparnih & 1) ? -1 : 1;
    }

    // hist[c] = (broj ćelija s predznakom +) - (broj ćelija s predznakom -) koje pokriva točno c upita
    vector<ll> hist(n + 1, 0);
    const int koraci[4] = {1, S, S2, S3};
    for (int sloj = 0; sloj < S; sloj++) {
        for (int id : dodaj[sloj]) azuriraj(kutije[id], +1);
        for (int id : makni[sloj]) azuriraj(kutije[id], -1);
        pokriva = razlike;
        // prefiksne sume redom po svakoj od 4 dimenzije
        for (int d = 0; d < 4; d++) {
            int korak = koraci[d], blok = korak * S;
            for (int baza = 0; baza < S4; baza += blok) {
                int *p = pokriva.data() + baza;
                for (int i = korak; i < blok; i++) p[i] += p[i - korak];
            }
        }
        int z = (sloj & 1) ? -1 : 1;
        for (int i = 0; i < S4; i++) hist[pokriva[i]] += z * predznak4[i];
    }

    // f(k) = suma_c hist[c] * C(c, k)  =>  k! f(k) = suma_c (hist[c] c!) * (1 / (c-k)!)
    vector<ll> fakt(n + 1), invFakt(n + 1);
    fakt[0] = 1;
    for (int i = 1; i <= n; i++) fakt[i] = fakt[i - 1] * i % MOD;
    invFakt[n] = potencija(fakt[n], MOD - 2);
    for (int i = n; i > 0; i--) invFakt[i - 1] = invFakt[i] * i % MOD;

    int vel = 1;
    while (vel < 2 * n + 2) vel <<= 1;
    vector<ll> A(vel, 0), B(vel, 0);
    for (int c = 0; c <= n; c++) {
        A[n - c] = ((hist[c] % MOD) + MOD) % MOD * fakt[c] % MOD;   // okrenuto polje
        B[c] = invFakt[c];
    }
    ntt(A, false);
    ntt(B, false);
    for (int i = 0; i < vel; i++) A[i] = A[i] * B[i] % MOD;
    ntt(A, true);
    vector<ll> f(n + 1);
    for (int k = 0; k <= n; k++) f[k] = A[n - k] * invFakt[k] % MOD;

    for (int i = 1; i <= n; i++) {
        ll parovi = ((ll)(n - i + 1) * f[i - 1] - (ll)i * f[i]) % MOD;
        if (parovi < 0) parovi += MOD;
        printf("%lld%c", parovi * fakt[i - 1] % MOD, i == n ? '\n' : ' ');
    }
    return 0;
}
