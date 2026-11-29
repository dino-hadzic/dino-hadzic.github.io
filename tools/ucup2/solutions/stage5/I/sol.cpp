// 2nd Universal Cup, Stage 5: Northern - I "Endless Road"
// Ocekivani maksimum triju zetona nakon t = 1..n koraka, O(n + max koordinata).
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef unsigned long long ull;
const ll MOD = 998244353;

ll pot(ll b, ll e) {
    ll r = 1;
    b %= MOD;
    while (e > 0) {
        if (e & 1) r = r * b % MOD;
        b = b * b % MOD;
        e >>= 1;
    }
    return r;
}

vector<int> fakt, ifakt;  // k! i 1/k! modulo MOD

// 1/i preko faktorijela: 1/i = (i-1)! / i!
inline ll inverz(int i) { return (ll)ifakt[i] * fakt[i - 1] % MOD; }

// Rubna suma za jedan par zetona (i, j) i treci zeton k, uz p_i <= p_j:
//   G(m) = suma w(x, z) po x, z >= 0, 2x + d + z = m, z <= x + e,
//   w(x, z) = 1 / (x! (x+d)! z!),  d = p_j - p_i >= 0,  e = p_j - p_k.
// (zeton j napravio je x koraka, zeton i x + d koraka, zeton k z koraka;
//  i i j su izjednaceni, a k nije ispred njih)
struct Par {
    int d, e;
    ll g1 = 0, g2 = 0;  // G(m-1), G(m-2)

    // clan w(x, z) na pravcu z = x + e + k, 2x + d + z = m (0 ako takva tocka ne postoji)
    ll rub(int m, int k) const {
        ll s = (ll)m - d - e - k;  // = 3x
        if (s < 0 || s % 3 != 0) return 0;
        ll x = s / 3, z = x + e + k;
        if (z < 0) return 0;
        return (ll)ifakt[x] * ifakt[x + d] % MOD * ifakt[z] % MOD;
    }

    // izracunaj G(m) iz G(m-1), G(m-2); pozivati redom za m = 0, 1, 2, ...
    ll korak(int m) {
        ll g;
        if (m < d) {
            g = 0;
        } else if (m == d) {
            g = (e >= 0) ? ifakt[d] : 0;  // jedina tocka je x = z = 0
        } else {
            // (m^2 - d^2) G(m) = 3 G(m-2) + 4 T(m-2, 1) + T(m-2, 0) + T(m-2, -1)
            //                    + (2m - 1) (G(m-1) - T(m-1, 0))
            ll desno = (3 * g2 + 4 * rub(m - 2, 1) + rub(m - 2, 0) + rub(m - 2, -1)) % MOD;
            desno = (desno + (2LL * m - 1) % MOD * ((g1 - rub(m - 1, 0) + MOD) % MOD)) % MOD;
            g = desno * inverz(m - d) % MOD * inverz(m + d) % MOD;
        }
        g2 = g1;
        g1 = g;
        return g;
    }
};

int main() {
    int a, b, c, n;
    if (scanf("%d %d %d %d", &a, &b, &c, &n) != 4) return 0;
    // ulaz jamci a <= b <= c, ali sortiranje nista ne kosta
    int p[3] = {a, b, c};
    sort(p, p + 3);
    a = p[0]; b = p[1]; c = p[2];

    // faktorijeli do n + (c - a) + 1 (treba nam inverz od m + d <= n + c - a)
    int F = n + (c - a) + 2;
    fakt.assign(F + 1, 1);
    ifakt.assign(F + 1, 1);
    for (int i = 1; i <= F; i++) fakt[i] = (ll)fakt[i - 1] * i % MOD;
    ifakt[F] = (int)pot(fakt[F], MOD - 2);
    for (int i = F; i >= 1; i--) ifakt[i - 1] = (ll)ifakt[i] * i % MOD;

    // tri para: (a, b | c), (a, c | b), (b, c | a)
    Par parovi[3];
    parovi[0].d = b - a; parovi[0].e = b - c;
    parovi[1].d = c - a; parovi[1].e = c - b;
    parovi[2].d = c - b; parovi[2].e = c - a;

    const ll inv3 = pot(3, MOD - 2);
    ll ocekivanje = c % MOD;  // E[M_0] = c
    ll tezina = 1;            // m! / 3^m
    ll zbroj = (ll)a + b + c;

    string izlaz;
    izlaz.reserve((size_t)n * 11);
    char buf[16];

    for (int m = 0; m < n; m++) {
        if (m > 0) tezina = tezina * m % MOD * inv3 % MOD;
        // zbroj rubnih suma za tri para
        ll g = 0;
        for (int i = 0; i < 3; i++) g += parovi[i].korak(m);
        g %= MOD;
        // sva tri zetona u istoj tocki L: 3L = m + a + b + c, L >= c
        ll sva3 = 0;
        if ((m + zbroj) % 3 == 0) {
            ll L = (m + zbroj) / 3;
            if (L >= c) sva3 = (ll)ifakt[L - a] * ifakt[L - b] % MOD * ifakt[L - c] % MOD;
        }
        // E[broj zetona na maksimumu u trenutku m] = 1 + (P_ab + P_ac + P_bc) - P_abc
        ll naVrhu = (1 + tezina * ((g - sva3 + MOD) % MOD)) % MOD;
        // maksimum raste za 1 tocno kad je izabran zeton koji je na maksimumu
        ocekivanje = (ocekivanje + inv3 * naVrhu) % MOD;

        // brzi ispis
        int len = 0;
        ll v = ocekivanje;
        if (v == 0) buf[len++] = '0';
        while (v > 0) { buf[len++] = char('0' + v % 10); v /= 10; }
        while (len > 0) izlaz.push_back(buf[--len]);
        izlaz.push_back('\n');
    }
    fwrite(izlaz.data(), 1, izlaz.size(), stdout);
    return 0;
}
