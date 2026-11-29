// UCup 2, Stage 5 (Northern), C. Courses
// Neka je P(x, y) = sum_i n_i * y^{c_i} * x^{d_i}. Broj načina da se potroši t bitcoina i završi
// s IQ-om j je koeficijent uz y^t x^j u 1 / (1 - P(x, y)).
// Zbroj koeficijenata uz x^j za j >= k dobivamo "filtrom korijena jedinice": za N > 2n i
// primitivni N-ti korijen jedinice w (mod 998244353) vrijedi
//     odgovor(y) = sum_{s=0}^{N-1} koef_s / (1 - P(w^s, y)),
//     koef_s = (1/N) * sum_{j=k}^{n} w^{-s j}.
// Svaki pribrojnik je racionalna funkcija u y s nazivnikom stupnja <= max c <= 9. Zbrajamo ih
// "podijeli pa vladaj" (svodimo na zajednički nazivnik), pri čemu sve polinome režemo na prvih
// n + 1 koeficijenata, i na kraju jednom dijelimo redove potencija. Složenost O(n * max c * log^2 n).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned int u32;
typedef unsigned long long u64;
typedef vector<u32> Poly;

const u32 MOD = 998244353, G = 3;

u32 potencija(u32 a, ll e) {
    u64 r = 1, b = a;
    for (; e > 0; e >>= 1, b = b * b % MOD)
        if (e & 1) r = r * b % MOD;
    return (u32)r;
}

// NTT duljine a.size() (potencija broja 2); inverzna = true radi inverznu transformaciju
void ntt(Poly &a, bool inverzna) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        u32 w = potencija(G, (MOD - 1) / len);
        if (inverzna) w = potencija(w, MOD - 2);
        int pola = len >> 1;
        vector<u32> korijeni(pola);
        korijeni[0] = 1;
        for (int i = 1; i < pola; i++) korijeni[i] = (u64)korijeni[i - 1] * w % MOD;
        for (int i = 0; i < n; i += len)
            for (int j = 0; j < pola; j++) {
                u32 u = a[i + j], v = (u64)a[i + j + pola] * korijeni[j] % MOD;
                a[i + j] = u + v >= MOD ? u + v - MOD : u + v;
                a[i + j + pola] = u >= v ? u - v : u + MOD - v;
            }
    }
    if (inverzna) {
        u32 inv = potencija(n, MOD - 2);
        for (u32 &x : a) x = (u64)x * inv % MOD;
    }
}

// umnožak a * b, odrezan na prvih 'granica' koeficijenata
Poly pomnozi(const Poly &a, const Poly &b, int granica) {
    int puna = a.size() + b.size() - 1;
    Poly c;
    if (min(a.size(), b.size()) <= 16) {
        c.assign(puna, 0);
        for (size_t i = 0; i < a.size(); i++)
            for (size_t j = 0; j < b.size(); j++)
                c[i + j] = (c[i + j] + (u64)a[i] * b[j]) % MOD;
    } else {
        int vel = 1;
        while (vel < puna) vel <<= 1;
        Poly fa(a), fb(b);
        fa.resize(vel); fb.resize(vel);
        ntt(fa, false); ntt(fb, false);
        for (int i = 0; i < vel; i++) fa[i] = (u64)fa[i] * fb[i] % MOD;
        ntt(fa, true);
        c.swap(fa);
    }
    c.resize(min(puna, granica));
    return c;
}

// zbroj razlomaka b1/n1 + b2/n2 = (b1*n2 + b2*n1) / (n1*n2), sve odrezano na 'granica' koeficijenata
void zbroji(const Poly &b1, const Poly &n1, const Poly &b2, const Poly &n2, int granica,
            Poly &brojnik, Poly &nazivnik) {
    int puna = max(max(b1.size() + n2.size(), b2.size() + n1.size()), n1.size() + n2.size()) - 1;
    if (puna <= 64) {
        Poly x = pomnozi(b1, n2, granica), y = pomnozi(b2, n1, granica);
        if (x.size() < y.size()) x.swap(y);
        for (size_t i = 0; i < y.size(); i++) x[i] = (x[i] + y[i]) % MOD;
        brojnik.swap(x);
        nazivnik = pomnozi(n1, n2, granica);
        return;
    }
    // četiri transformacije unaprijed, dvije unatrag
    int vel = 1;
    while (vel < puna) vel <<= 1;
    Poly fb1(b1), fn1(n1), fb2(b2), fn2(n2);
    fb1.resize(vel); fn1.resize(vel); fb2.resize(vel); fn2.resize(vel);
    ntt(fb1, false); ntt(fn1, false); ntt(fb2, false); ntt(fn2, false);
    for (int i = 0; i < vel; i++) {
        fb1[i] = ((u64)fb1[i] * fn2[i] + (u64)fb2[i] * fn1[i]) % MOD;
        fn1[i] = (u64)fn1[i] * fn2[i] % MOD;
    }
    ntt(fb1, true); ntt(fn1, true);
    fb1.resize(min(puna, granica));
    fn1.resize(min(puna, granica));
    brojnik.swap(fb1);
    nazivnik.swap(fn1);
}

// prvih 'granica' koeficijenata reda 1 / a(y), uz a[0] != 0 (Newtonova iteracija)
Poly inverz(const Poly &a, int granica) {
    Poly b(1, potencija(a[0], MOD - 2));
    for (int duljina = 1; duljina < granica;) {
        duljina = min(2 * duljina, granica);
        // b <- b * (2 - a * b) mod y^duljina
        Poly odrezak(a.begin(), a.begin() + min((int)a.size(), duljina));
        Poly ab = pomnozi(odrezak, b, duljina);
        for (u32 &x : ab) x = x ? MOD - x : 0;
        ab[0] = (ab[0] + 2) % MOD;
        b = pomnozi(b, ab, duljina);
    }
    b.resize(granica);
    return b;
}

int main() {
    int m;
    scanf("%d", &m);
    vector<int> c(m), d(m), kol(m);
    for (int i = 0; i < m; i++) scanf("%d %d %d", &c[i], &d[i], &kol[i]);
    int n, k;
    scanf("%d %d", &n, &k);
    int granica = n + 1;  // zanimaju nas koeficijenti uz y^0, ..., y^n

    // N > 2n: eksponenti IQ-a su u [-n, n], pa se modulo N ne preklapaju
    int N = 1;
    while (N < 2 * n + 1) N <<= 1;
    u32 w = potencija(G, (MOD - 1) / N);
    vector<u32> pw(N);  // pw[e] = w^e
    pw[0] = 1;
    for (int e = 1; e < N; e++) pw[e] = (u64)pw[e - 1] * w % MOD;
    u32 invN = potencija(N, MOD - 2);

    // listovi: razlomak koef_s / (1 - P(w^s, y))
    vector<Poly> brojnik(N), nazivnik(N);
    ll L = n - k + 1;  // broj dopuštenih vrijednosti IQ-a: k, k+1, ..., n
    int stupanj = 0;
    for (int i = 0; i < m; i++) stupanj = max(stupanj, c[i]);
    for (int s = 0; s < N; s++) {
        u32 koef;
        if (s == 0) {
            koef = (u64)(L % MOD) * invN % MOD;
        } else {
            // geometrijski zbroj sum_{j=k}^{n} r^j = r^k (r^L - 1) / (r - 1), r = w^{-s} != 1
            u32 r = pw[N - s];
            u32 rk = pw[(((-(ll)s * k) % N) + N) % N];
            u32 rL = pw[(((-(ll)s * L) % N) + N) % N];
            koef = (u64)rk * ((rL + MOD - 1) % MOD) % MOD * potencija((r + MOD - 1) % MOD, MOD - 2) % MOD;
            koef = (u64)koef * invN % MOD;
        }
        brojnik[s] = Poly(1, koef);
        Poly naz(stupanj + 1, 0);
        naz[0] = 1;
        for (int i = 0; i < m; i++) {
            int e = (((ll)s * d[i]) % N + N) % N;  // x^{d_i} -> w^{s d_i}
            naz[c[i]] = (naz[c[i]] + MOD - (u64)kol[i] * pw[e] % MOD) % MOD;
        }
        if ((int)naz.size() > granica) naz.resize(granica);
        nazivnik[s].swap(naz);
    }

    // podijeli pa vladaj odozdo prema gore: u svakoj razini zbrajamo susjedne parove razlomaka
    for (int broj = N; broj > 1; broj >>= 1) {
        for (int i = 0; i < broj / 2; i++) {
            Poly b, z;
            zbroji(brojnik[2 * i], nazivnik[2 * i], brojnik[2 * i + 1], nazivnik[2 * i + 1], granica, b, z);
            brojnik[i].swap(b);
            nazivnik[i].swap(z);
        }
        brojnik.resize(broj / 2);
        nazivnik.resize(broj / 2);
    }

    // odgovor(y) = brojnik / nazivnik mod y^{n+1}
    Poly odgovor = pomnozi(brojnik[0], inverz(nazivnik[0], granica), granica);
    odgovor.resize(granica);
    string izlaz;
    for (int t = 1; t <= n; t++) {
        izlaz += to_string(odgovor[t]);
        izlaz += '\n';
    }
    fputs(izlaz.c_str(), stdout);
    return 0;
}
