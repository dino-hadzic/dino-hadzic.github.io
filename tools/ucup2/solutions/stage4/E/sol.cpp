// 2nd Universal Cup, Stage 4: Taipei – E "Except One"
// Odgovor je (-k)^t mod p.
//
// Neka je e_m elementarni simetrični polinom stupnja m brojeva 1, 2, ..., p-1,
// a f(m) isti takav zbroj nad skupom S (bez broja k). Vrijedi
//     e_m = f(m) + k * f(m-1)        (podskup ili ne sadrži k, ili ga sadrži)
// i e_m ≡ 0 (mod p) za 1 <= m <= p-2, pa je f(m) ≡ -k * f(m-1), f(0) = 1.
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

// brzo potenciranje: baza^eksp mod m (m <= 1e9, pa umnožak stane u 64 bita)
ll potencija(ll baza, ll eksp, ll m) {
    ll rez = 1 % m;
    baza %= m;
    while (eksp > 0) {
        if (eksp & 1) rez = rez * baza % m;
        baza = baza * baza % m;
        eksp >>= 1;
    }
    return rez;
}

int main() {
    ll p, k, t;
    if (scanf("%lld %lld %lld", &p, &k, &t) != 3) return 0;
    // -k mod p je p - k (u rasponu 1..p-1 jer je 1 <= k <= p-1)
    printf("%lld\n", potencija(p - k, t, p));
    return 0;
}
