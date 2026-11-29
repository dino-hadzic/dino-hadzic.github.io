// UCup 2, Stage 4 (Taipei), I. Interval Addition
// 1) Niz razlika b_i = a_i - a_{i-1} za 1 <= i <= n+1 (a_0 = a_{n+1} = 0); zbroj svih b_i je 0.
//    Operacija "dodaj x na [l, r]" mijenja samo b_l (+x) i b_{r+1} (-x): slobodno prebacujemo
//    vrijednost između dva elementa niza b, a njihov zbroj ostaje isti.
// 2) Operacije su bridovi grafa na m = n+1 vrhova. Sve se može poništiti ako i samo ako svaka
//    povezana komponenta ima zbroj 0; komponenta veličine s rješava se sa s-1 operacija.
//    Odgovor = m - (najveći broj skupina zbroja 0 na koje se mogu podijeliti svi elementi).
// 3) dp[maska] = najveći broj disjunktnih podskupova zbroja 0 unutar maske:
//    dp[maska] = max po bitu i u maski dp[maska bez i] + [zbroj(maska) == 0].
//    Složenost O(m * 2^m), m <= 24; memorija 2^m * (8 + 1) bajtova (oko 144 MiB).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n + 2, 0);
    for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);

    int m = n + 1;                       // broj elemenata niza razlika
    vector<long long> b(m);
    for (int i = 0; i < m; i++) b[i] = a[i + 1] - a[i];

    size_t puna = (size_t)1 << m;
    vector<long long> zbroj(puna);       // zbroj elemenata maske (do 2.4e10 po apsolutnoj vrijednosti)
    vector<unsigned char> dp(puna);      // vrijednosti su najviše 24

    zbroj[0] = 0;
    dp[0] = 0;                           // prazan skup se ne broji kao skupina
    for (size_t maska = 1; maska < puna; maska++) {
        int najnizi = __builtin_ctzll(maska);
        zbroj[maska] = zbroj[maska & (maska - 1)] + b[najnizi];

        // najbolje što se može postići nakon izbacivanja jednog elementa
        unsigned char najbolje = 0;
        for (size_t ostatak = maska; ostatak; ostatak &= ostatak - 1) {
            size_t bit = ostatak & (~ostatak + 1);
            unsigned char v = dp[maska ^ bit];
            if (v > najbolje) najbolje = v;
        }
        dp[maska] = najbolje + (zbroj[maska] == 0 ? 1 : 0);
    }

    // cijeli niz b ima zbroj 0, pa dp[puna-1] broji skupine potpune podjele
    printf("%d\n", m - (int)dp[puna - 1]);
    return 0;
}
