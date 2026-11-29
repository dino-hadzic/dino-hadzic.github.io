// 2nd Universal Cup, Stage 5: Northern – J "Sets May Be Good"
// Brojimo nultočke kvadratnog polinoma P(x) = zbroj x_u x_v (po bridovima) nad F_2.
// Eliminiramo varijablu po varijablu: P = x_v * L + Q. Na dijelu L = 1 točno je pola
// pridruživanja dobro, a na dijelu L = 0 supstitucijom jedne varijable iz L dobivamo
// isti zadatak s dvije varijable manje. Složenost O(n^3 / 64).
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 1000;
const long long MOD = 998244353;
typedef bitset<MAXN> Bits;

Bits A[MAXN];   // A[i][j] = 1 ako polinom sadrži monom x_i x_j (simetrično, dijagonala 0)
Bits b;         // b[i] = 1 ako polinom sadrži linearni monom x_i
int c = 0;      // slobodni član
Bits alive;     // varijable koje još nisu eliminirane

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    for (int i = 0; i < m; i++) {
        int u, v;
        scanf("%d %d", &u, &v);
        u--; v--;
        A[u][v] = 1;
        A[v][u] = 1;
    }
    for (int i = 0; i < n; i++) alive[i] = 1;

    // Računamo S = (broj x s P(x) = 0) - (broj x s P(x) = 1) = mult * (zbroj po preostalim varijablama).
    long long mult = 1;
    bool zero = false;  // S = 0 (polinom je "uravnotežen")

    for (int v = 0; v < n && !zero; v++) {
        if (!alive[v]) continue;
        alive[v] = 0;
        // P = x_v * L + Q,  L = zbroj x_i (i u N) + b[v]
        Bits N = A[v] & alive;
        if (N.none()) {
            if (b[v]) zero = true;                  // P = x_v + Q: točno pola pridruživanja daje 0
            else mult = mult * 2 % MOD;             // x_v se ne pojavljuje: slobodna varijabla
            continue;
        }
        // L nije konstanta. Dio L = 1 doprinosi S s 0, a na dijelu L = 0 vrijedi P = Q i x_v je slobodna.
        // Iz L = 0 izrazimo x_j = T, T = zbroj x_i (i u T0) + t.
        int j = (int)N._Find_first();
        Bits T0 = N;
        T0[j] = 0;
        int t = b[v];
        alive[j] = 0;
        // U Q se x_j pojavljuje kao x_j * M, M = zbroj x_i (i u M0) + mm.
        Bits M0 = A[j] & alive;
        int mm = b[j];
        // Dodajemo T * M = (T0 + t)(M0 + mm) polinomu.
        // Kvadratni dio T0 * M0: za i u T0 i k u M0 mijenja se koeficijent uz x_i x_k.
        for (int i = T0._Find_first(); i < MAXN; i = T0._Find_next(i)) A[i] ^= M0;
        for (int i = M0._Find_first(); i < MAXN; i = M0._Find_next(i)) A[i] ^= T0;
        // Za i u oba skupa dobili smo x_i^2 = x_i (dijagonala se gore dvaput promijenila, tj. ostala 0).
        b ^= (T0 & M0);
        if (t) b ^= M0;       // t * M0
        if (mm) b ^= T0;      // mm * T0
        c ^= (t & mm);        // t * mm
        mult = mult * 2 % MOD;  // slobodna x_v
    }

    long long S = 0;
    if (!zero) S = c ? (MOD - mult) % MOD : mult;

    long long pw = 1;
    for (int i = 0; i < n; i++) pw = pw * 2 % MOD;
    // broj dobrih skupova = (2^n + S) / 2
    long long ans = (pw + S) % MOD * ((MOD + 1) / 2) % MOD;
    printf("%lld\n", ans);
    return 0;
}
