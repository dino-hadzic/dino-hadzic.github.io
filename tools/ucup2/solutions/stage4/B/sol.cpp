// 2nd Universal Cup, Stage 4: Taipei – B "Bocchi the Rock"
//
// Ideja: bojenje je dobro ako i samo ako je zbroj "težina" svih točaka jednak 0, gdje točka
// između lukova različitih boja ima težinu +1 ili -1 (ovisno o svojoj boji i o smjeru promjene),
// a točka između dvaju lukova iste boje težinu 0.
// Točki pridružimo 2x2 matricu polinoma (stanje = boja luka, eksponent = zbroj težina),
// sve matrice pomnožimo metodom "podijeli pa vladaj" uz NTT i pročitamo jedan koeficijent traga.
// Složenost: O(n log^2 n).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long ull;
typedef vector<unsigned> Poly;
const unsigned MOD = 998244353, G = 3;

unsigned potencija(unsigned a, unsigned e) {
    ull r = 1, b = a;
    for (; e; e >>= 1, b = b * b % MOD)
        if (e & 1) r = r * b % MOD;
    return (unsigned)r;
}

// Iterativni NTT nad poljem Z_MOD; duljina niza je potencija broja 2.
void ntt(Poly &a, bool inverzno) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int len = 2; len <= n; len <<= 1) {
        unsigned w = potencija(G, (MOD - 1) / len);
        if (inverzno) w = potencija(w, MOD - 2);
        vector<unsigned> korijeni(len / 2);
        korijeni[0] = 1;
        for (int k = 1; k < len / 2; k++) korijeni[k] = (ull)korijeni[k - 1] * w % MOD;
        for (int i = 0; i < n; i += len)
            for (int k = 0; k < len / 2; k++) {
                unsigned u = a[i + k], v = (ull)a[i + k + len / 2] * korijeni[k] % MOD;
                a[i + k] = u + v >= MOD ? u + v - MOD : u + v;
                a[i + k + len / 2] = u >= v ? u - v : u + MOD - v;
            }
    }
    if (inverzno) {
        unsigned ninv = potencija(n, MOD - 2);
        for (auto &x : a) x = (ull)x * ninv % MOD;
    }
}

// 2x2 matrica polinoma: m[c][d], c = boja luka lijevo, d = boja luka desno (0 = Y, 1 = P).
struct Mat {
    Poly m[2][2];
};

int n;
string s;

// Smije li luk s rednim brojem j (0-indeksirano, ciklički) imati boju c?
bool lukSmije(int j, int c) {
    char z = s[2 * (j % n)];
    return z == '?' || z == (c == 0 ? 'Y' : 'P');
}

// Matrica točke i (0-indeksirano): točka leži između luka i i luka i+1.
// Svaki je eksponent pomaknut za +1 (težine -1, 0, +1 postaju eksponenti 0, 1, 2).
Mat matricaTocke(int i) {
    char z = s[2 * i + 1];
    unsigned crvena = (z != 'B'), plava = (z != 'R');   // je li boja dopuštena
    Mat A;
    for (int c = 0; c < 2; c++)
        for (int d = 0; d < 2; d++) {
            Poly p(3, 0);
            if (lukSmije(i + 1, d)) {
                if (c == d) {
                    p[1] = crvena + plava;              // nema promjene: težina 0
                } else if (c == 0) {                    // Y -> P: crvena +1, plava -1
                    p[2] = crvena;
                    p[0] = plava;
                } else {                                // P -> Y: crvena -1, plava +1
                    p[0] = crvena;
                    p[2] = plava;
                }
            }
            A.m[c][d] = p;
        }
    return A;
}

// Umnožak dviju matrica polinoma. Stupanj svih elemenata A je najviše da, a elemenata B najviše db.
Mat pomnozi(const Mat &A, const Mat &B) {
    int da = A.m[0][0].size() - 1, db = B.m[0][0].size() - 1;
    int vel = da + db + 1;
    Mat C;
    if (min(da, db) < 32) {                             // mali polinomi: školsko množenje
        for (int c = 0; c < 2; c++)
            for (int d = 0; d < 2; d++) {
                vector<ull> r(vel, 0);
                for (int k = 0; k < 2; k++) {
                    const Poly &x = A.m[c][k], &y = B.m[k][d];
                    for (int i = 0; i <= da; i++) {
                        if (!x[i]) continue;
                        for (int j = 0; j <= db; j++) r[i + j] = (r[i + j] + (ull)x[i] * y[j]) % MOD;
                    }
                }
                C.m[c][d].assign(r.begin(), r.end());
            }
        return C;
    }
    int N = 1;
    while (N < vel) N <<= 1;
    Poly fa[2][2], fb[2][2];
    for (int c = 0; c < 2; c++)
        for (int d = 0; d < 2; d++) {
            fa[c][d] = A.m[c][d]; fa[c][d].resize(N); ntt(fa[c][d], false);
            fb[c][d] = B.m[c][d]; fb[c][d].resize(N); ntt(fb[c][d], false);
        }
    // Matrice množimo "po točkama" u NTT domeni: 8 izravnih i samo 4 inverzne transformacije.
    for (int c = 0; c < 2; c++)
        for (int d = 0; d < 2; d++) {
            Poly r(N);
            for (int i = 0; i < N; i++)
                r[i] = ((ull)fa[c][0][i] * fb[0][d][i] + (ull)fa[c][1][i] * fb[1][d][i]) % MOD;
            ntt(r, true);
            r.resize(vel);
            C.m[c][d] = r;
        }
    return C;
}

// Umnožak matrica točaka l, l+1, ..., r-1 (dubina rekurzije je samo O(log n)).
Mat umnozak(int l, int r) {
    if (r - l == 1) return matricaTocke(l);
    int mid = (l + r) / 2;
    return pomnozi(umnozak(l, mid), umnozak(mid, r));
}

int main() {
    cin >> n >> s;
    // Zarotiramo zapis tako da ide: luk 0, točka 0, luk 1, točka 1, ... (to već vrijedi za ulaz).
    Mat P = umnozak(0, n);
    // Trag: luk 0 mora na kraju kruga imati istu boju kao na početku (dopuštenost boje luka 0
    // provjerena je u matrici zadnje točke). Koeficijent uz x^n odgovara zbroju težina 0.
    unsigned odgovor = (P.m[0][0][n] + P.m[1][1][n]) % MOD;
    printf("%u\n", odgovor);
    return 0;
}
