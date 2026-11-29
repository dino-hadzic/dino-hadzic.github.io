// 2nd Universal Cup, Stage 3: Binjiang – A. Almost Prefix Concatenation
// Za svaki početak i odredimo najdulji "skoro prefiks" od T koji počinje u S[i]
// (LCP, preskok jednog znaka, opet LCP; LCP = hash + binarno pretraživanje),
// zatim DP po pozicijama s razlikovnim nizovima koji prati sume C(n,0), C(n,1), C(n,2).
// Složenost: O((|S| + |T|) log |T|).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long u64;
const u64 M61 = (1ULL << 61) - 1;   // modul za hash (Mersenneov prosti broj)
const int MOD = 998244353;

// množenje modulo 2^61 - 1
static inline u64 mulmod(u64 a, u64 b) {
    __uint128_t c = (__uint128_t)a * b;
    u64 r = (u64)(c & M61) + (u64)(c >> 61);
    return r >= M61 ? r - M61 : r;
}

int n, m;                 // n = |S|, m = |T|
vector<u64> hs, ht, pw;   // prefiksni hashevi od S i T, potencije baze

// hash podniza [l, l + len) iz prefiksnog niza h
static inline u64 dio(const vector<u64>& h, int l, int len) {
    u64 x = h[l + len] + M61 - mulmod(h[l], pw[len]);
    return x >= M61 ? x - M61 : x;
}

// duljina najduljeg zajedničkog prefiksa sufiksa S[i..] i sufiksa T[j..]
int lcp(int i, int j) {
    int lo = 0, hi = min(n - i, m - j);   // odgovor je u [lo, hi]
    while (lo < hi) {
        int mid = (lo + hi + 1) / 2;
        if (dio(hs, i, mid) == dio(ht, j, mid)) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}

int main() {
    static char bs[1000005], bt[1000005];
    if (scanf("%1000000s %1000000s", bs, bt) != 2) return 0;
    n = strlen(bs); m = strlen(bt);

    // slučajna baza, da se protuprimjer ne može unaprijed pripremiti
    mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
    u64 baza = rng() % (M61 - 1000) + 500;

    int mx = max(n, m);
    pw.assign(mx + 1, 1);
    for (int i = 1; i <= mx; i++) pw[i] = mulmod(pw[i - 1], baza);
    hs.assign(n + 1, 0);
    for (int i = 0; i < n; i++) hs[i + 1] = (mulmod(hs[i], baza) + (u64)bs[i]) % M61;
    ht.assign(m + 1, 0);
    for (int i = 0; i < m; i++) ht[i + 1] = (mulmod(ht[i], baza) + (u64)bt[i]) % M61;

    // d0, d1, d2: razlikovni nizovi za f(i, 0), f(i, 1), f(i, 2), gdje je
    // f(i, j) = suma C(broj dijelova, j) po svim valjanim podjelama prefiksa S[0..i)
    vector<int> d0(n + 2, 0), d1(n + 2, 0), d2(n + 2, 0);
    // prazan prefiks: jedna podjela s 0 dijelova, vrijedi samo za i = 0
    d0[0] = 1; d0[1] = MOD - 1;
    long long f0 = 0, f1 = 0, f2 = 0;   // tekuće prefiksne sume razlikovnih nizova = f(i, 0..2)
    for (int i = 0; ; i++) {
        f0 = (f0 + d0[i]) % MOD;
        f1 = (f1 + d1[i]) % MOD;
        f2 = (f2 + d2[i]) % MOD;
        if (i == n) break;

        // L = duljina najduljeg skoro prefiksa od T koji počinje na poziciji i
        int a = lcp(i, 0);
        int L = a;
        if (a < n - i && a < m) {
            // znak S[i+a] se ne podudara s T[a]: potrošimo jedinu dopuštenu razliku
            L = a + 1 + lcp(i + a + 1, a + 1);
        }

        // dio koji počinje u i smije završiti na bilo kojoj granici i+1 .. i+L;
        // broj dijelova raste s k na k+1, a C(k+1, j) = C(k, j) + C(k, j-1)
        long long g[3] = {f0, (f1 + f0) % MOD, (f2 + f1) % MOD};
        vector<int>* d[3] = {&d0, &d1, &d2};
        for (int j = 0; j < 3; j++) {
            int& lijevo = (*d[j])[i + 1];
            int& desno = (*d[j])[i + L + 1];
            lijevo = (lijevo + g[j]) % MOD;
            desno = (desno - g[j] + MOD) % MOD;
        }
    }
    // n^2 = 2 * C(n, 2) + C(n, 1)
    printf("%lld\n", (2 * f2 + f1) % MOD);
    return 0;
}
