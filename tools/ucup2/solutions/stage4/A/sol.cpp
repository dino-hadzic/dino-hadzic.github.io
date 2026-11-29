// UCup 2, Stage 4 (Taipei), A. Abstract
// Potencijal S = sum a_i * c_i, gdje je c_ponor = 1, a inace c_i = 2 * (zbroj c_j po bridovima i -> j).
// Svake sekunde S prelazi u floor(S / 2), pa je odgovor broj binarnih znamenaka od S (0 ako je S = 0).
// c_i i S imaju O(n) bitova, pa ih drzimo kao nizove 64-bitnih rijeci (najmanje znacajna rijec prva).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long u64;
typedef unsigned __int128 u128;

static const long long MOD = 998244353;

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    vector<long long> a(n);
    for (auto &x : a) scanf("%lld", &x);

    vector<vector<int>> izlazni(n);      // izlazni[i] = cvorovi j s bridom i -> j
    vector<int> ulazniStupanj(n, 0);
    for (int e = 0; e < m; e++) {
        int u, v;
        scanf("%d %d", &u, &v);
        --u; --v;
        izlazni[u].push_back(v);
        ulazniStupanj[v]++;
    }

    // Topoloski poredak (Kahnov algoritam, bez rekurzije): svaki brid ide od ranijeg prema kasnijem cvoru.
    vector<int> poredak;
    poredak.reserve(n);
    for (int i = 0; i < n; i++)
        if (ulazniStupanj[i] == 0) poredak.push_back(i);
    for (size_t h = 0; h < poredak.size(); h++) {
        int u = poredak[h];
        for (int v : izlazni[u])
            if (--ulazniStupanj[v] == 0) poredak.push_back(v);
    }

    // c_i <= 3^(n-1) i S < 10^9 * 3^n < 2^(1.6 n + 30), pa je 2n + 64 bita sigurno dovoljno.
    int W = (2 * n + 64) / 64 + 1;
    vector<u64> c((size_t)n * W, 0);     // c_i zauzima rijeci [i*W, (i+1)*W)
    vector<u64> S(W, 0);

    // Obrnutim topoloskim poretkom: kad racunamo c_i, svi c_j njegovih izlaznih susjeda su gotovi.
    for (int k = n - 1; k >= 0; k--) {
        int i = poredak[k];
        u64 *ci = &c[(size_t)i * W];
        if (izlazni[i].empty()) {
            ci[0] = 1;                   // ponor
        } else {
            for (int j : izlazni[i]) {   // ci += c_j
                const u64 *cj = &c[(size_t)j * W];
                unsigned char prijenos = 0;
                for (int w = 0; w < W; w++) {
                    u64 t = ci[w] + cj[w];
                    unsigned char p1 = t < cj[w];
                    u64 r = t + prijenos;
                    unsigned char p2 = r < t;
                    ci[w] = r;
                    prijenos = p1 | p2;
                }
            }
            for (int w = W - 1; w > 0; w--)   // ci *= 2 (pomak ulijevo za jedan bit)
                ci[w] = (ci[w] << 1) | (ci[w - 1] >> 63);
            ci[0] <<= 1;
        }
        if (a[i] != 0) {                 // S += a_i * c_i
            u64 prijenos = 0;
            for (int w = 0; w < W; w++) {
                u128 t = (u128)ci[w] * (u64)a[i] + S[w] + prijenos;
                S[w] = (u64)t;
                prijenos = (u64)(t >> 64);
            }
        }
    }

    // Odgovor je broj binarnih znamenaka od S, tj. 1 + floor(log2 S); za S = 0 odgovor je 0.
    long long odgovor = 0;
    for (int w = W - 1; w >= 0; w--) {
        if (S[w] != 0) {
            odgovor = 64LL * w + (64 - __builtin_clzll(S[w]));
            break;
        }
    }
    printf("%lld\n", odgovor % MOD);
    return 0;
}
