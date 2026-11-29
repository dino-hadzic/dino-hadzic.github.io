// Hardcore String Counting (2nd Universal Cup, Stage 2: SPb, zadatak M)
//
// g_k = broj dobrih riječi duljine k. Neka su b_1 < b_2 < ... duljine pravih nepraznih rubova
// (border = istovremeno prefiks i sufiks) riječi s, A = 26 i
//     C(x) = 1 + sum_b x^{n-b},      D(x) = x^n + (1 - A x) * C(x).
// Tada je sum_k g_k x^k = x^n / D(x), tj. g zadovoljava linearnu rekurziju reda n
//     sum_{j=0..n} D_j * g_{k-j} = 0   (k > n),     g_1 = ... = g_{n-1} = 0, g_n = 1.
// Karakteristični polinom je R(x) = x^n * D(1/x) (normiran), pa je
//     g_m = koeficijent uz x^{n-1} u (x^{m-1} mod R(x)).
// x^{m-1} mod R računamo binarnim potenciranjem; dijeljenje s ostatkom radimo Barrettovom
// redukcijom s unaprijed (jednom) izračunatim inverzom reda 1 / D(x) mod x^{n-1}.
// Složenost: O(n log n log m).
#include <bits/stdc++.h>
using namespace std;

typedef unsigned long long u64;
typedef vector<unsigned> poly;
const unsigned MOD = 998244353, G = 3;

unsigned mulmod(unsigned a, unsigned b) { return (u64)a * b % MOD; }
unsigned addmod(unsigned a, unsigned b) { unsigned c = a + b; return c >= MOD ? c - MOD : c; }
unsigned submod(unsigned a, unsigned b) { return a >= b ? a - b : a + MOD - b; }
unsigned powmod(unsigned a, u64 e) {
    unsigned r = 1;
    for (; e; e >>= 1, a = mulmod(a, a))
        if (e & 1) r = mulmod(r, a);
    return r;
}

// Iterativni NTT duljine a.size() (potencija broja 2); inv = true daje inverznu transformaciju.
void ntt(poly &a, bool inv) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    static poly w;
    for (int len = 2; len <= n; len <<= 1) {
        int half = len >> 1;
        unsigned wl = powmod(G, (MOD - 1) / len);
        if (inv) wl = powmod(wl, MOD - 2);
        w.resize(half);
        w[0] = 1;
        for (int i = 1; i < half; i++) w[i] = mulmod(w[i - 1], wl);
        for (int i = 0; i < n; i += len)
            for (int j = 0; j < half; j++) {
                unsigned u = a[i + j], v = mulmod(a[i + j + half], w[j]);
                a[i + j] = addmod(u, v);
                a[i + j + half] = submod(u, v);
            }
    }
    if (inv) {
        unsigned ni = powmod(n, MOD - 2);
        for (auto &x : a) x = mulmod(x, ni);
    }
}

// Inverz reda: vraća B takav da je f * B = 1 (mod x^k); f[0] != 0. Newtonova iteracija B <- B (2 - f B).
poly inverse(const poly &f, int k) {
    poly b(1, powmod(f[0], MOD - 2));
    for (int len = 1; len < k; len <<= 1) {
        int L = 4 * len;                      // f mod x^{2len} puta b^2 ima stupanj < 4 len
        poly fa(L, 0), fb(L, 0);
        for (int i = 0; i < 2 * len && i < (int)f.size(); i++) fa[i] = f[i];
        for (int i = 0; i < len; i++) fb[i] = b[i];
        ntt(fa, false); ntt(fb, false);
        for (int i = 0; i < L; i++) fa[i] = mulmod(fb[i], submod(2, mulmod(fa[i], fb[i])));
        ntt(fa, true);
        b.assign(fa.begin(), fa.begin() + 2 * len);
    }
    b.resize(k);
    return b;
}

int main() {
    int n;
    long long m;
    static char buf[100005];
    if (scanf("%d %lld %100000s", &n, &m, buf) != 3) return 0;
    string s(buf);

    // Prefiks-funkcija; rubovi riječi s su pi[n-1], pi[pi[n-1]-1], ...
    vector<int> pi(n, 0);
    for (int i = 1; i < n; i++) {
        int k = pi[i - 1];
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    // C(x) = 1 + sum_{rub b} x^{n-b}  (stupanj < n)
    poly C(n, 0);
    C[0] = 1;
    for (int b = pi[n - 1]; b > 0; b = pi[b - 1]) C[n - b] = 1;

    // D(x) = x^n + (1 - 26 x) C(x), stupanj n, D[0] = 1
    poly D(n + 1, 0);
    for (int i = 0; i < n; i++) {
        D[i] = addmod(D[i], C[i]);
        D[i + 1] = submod(D[i + 1], mulmod(26, C[i]));
    }
    D[n] = addmod(D[n], 1);
    // R(x) = x^n D(1/x): R[i] = D[n-i], normiran (R[n] = 1)
    poly R(D.rbegin(), D.rend());

    // Veličina transformacije: kvadrat polinoma stupnja < n ima najviše 2n-1 koeficijenata.
    int L = 1;
    while (L < 2 * n - 1) L <<= 1;

    // Jedini inverz reda u cijelom rješenju: I = 1 / D mod x^{n-1}; spremamo odmah njegovu transformaciju.
    poly Ihat(L, 0), Rhat(L, 0);
    if (n >= 2) {
        poly I = inverse(D, n - 1);
        copy(I.begin(), I.end(), Ihat.begin());
        ntt(Ihat, false);
    }
    copy(R.begin(), R.end(), Rhat.begin());
    ntt(Rhat, false);

    // a(x) = x^e mod R(x), e = m - 1; bitove eksponenta obrađujemo od najvišeg.
    poly a(n, 0), t(L), q(L);
    a[0] = 1;                                 // x^0
    u64 e = (u64)(m - 1);
    int top = 63;
    while (top > 0 && !((e >> top) & 1)) top--;
    for (int bit = top; bit >= 0; bit--) {
        if (n >= 2) {
            // 1) t = a^2 (stupanj <= 2n-2)
            fill(t.begin(), t.end(), 0);
            copy(a.begin(), a.end(), t.begin());
            ntt(t, false);
            for (int i = 0; i < L; i++) t[i] = mulmod(t[i], t[i]);
            ntt(t, true);
            // 2) kvocijent: rev(q) = rev(t) * I mod x^{n-1}, gdje je rev(t)[i] = t[2n-2-i]
            fill(q.begin(), q.end(), 0);
            for (int i = 0; i < n - 1; i++) q[i] = t[2 * n - 2 - i];
            ntt(q, false);
            for (int i = 0; i < L; i++) q[i] = mulmod(q[i], Ihat[i]);
            ntt(q, true);
            // q trenutno sadrži rev(q) u koeficijentima 0..n-2; okrenemo u pravi q (stupanj <= n-2)
            reverse(q.begin(), q.begin() + (n - 1));
            fill(q.begin() + (n - 1), q.end(), 0);
            // 3) ostatak: a = t - q * R, trebaju nam samo koeficijenti 0..n-1
            ntt(q, false);
            for (int i = 0; i < L; i++) q[i] = mulmod(q[i], Rhat[i]);
            ntt(q, true);
            for (int i = 0; i < n; i++) a[i] = submod(t[i], q[i]);
        }
        // (za n = 1 polinom a je konstanta, a R(x) = x - 25; kvadriranje ne treba redukciju)
        else a[0] = mulmod(a[0], a[0]);

        if ((e >> bit) & 1) {
            // a <- x * a mod R: pomak, a vodeći član c x^n zamijenimo s -c (R(x) - x^n)
            unsigned c = a[n - 1];
            for (int i = n - 1; i > 0; i--) a[i] = submod(a[i - 1], mulmod(c, R[i]));
            a[0] = submod(0, mulmod(c, R[0]));
        }
    }
    // g_m = koeficijent uz x^{n-1}
    printf("%u\n", a[n - 1]);
    return 0;
}
