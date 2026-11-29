// 2nd Universal Cup, Stage 3: Binjiang - D "Discrete Fourier Transform"
// Izravni DFT u O(n^2), zatim ternarno pretraživanje po cjelobrojnom pomaku d = f_k' - f_k.
#include <bits/stdc++.h>
using namespace std;

typedef long double ld;

int n, k;
vector<ld> a, b; // G_t = a_t + i*b_t = F_t * e^{2*pi*i*k*t/n} ("zarotirani" F_t)

// h(d) = max_t |G_t + d|^2 -- kvadrat najvećeg modula nakon što f_k povećamo za d.
// Strogo konveksna funkcija od d.
ld h(long long d) {
    ld best = 0;
    for (int t = 0; t < n; t++) {
        ld x = a[t] + (ld)d;
        ld v = x * x + b[t] * b[t];
        if (v > best) best = v;
    }
    return best;
}

int main() {
    if (scanf("%d %d", &n, &k) != 2) return 0;
    vector<int> f(n);
    for (int i = 0; i < n; i++) scanf("%d", &f[i]);

    // n-ti korijeni iz jedinice: w^j = cos(2*pi*j/n) + i*sin(2*pi*j/n)
    const ld PI = acosl(-1.0L);
    vector<ld> co(n), si(n);
    for (int j = 0; j < n; j++) {
        co[j] = cosl(2 * PI * j / n);
        si[j] = sinl(2 * PI * j / n);
    }

    // G_t = F_t * w^{kt} = sum_s f_s * w^{(k-s)t}.
    // Eksponent (k-s)*t mod n održavamo cjelobrojno, pa se kut nikad ne računa s pogreškom.
    a.assign(n, 0);
    b.assign(n, 0);
    for (int t = 0; t < n; t++) {
        int idx = (int)((long long)k * t % n); // (k - s) * t mod n za s = 0
        ld re = 0, im = 0;
        for (int s = 0; s < n; s++) {
            re += f[s] * co[idx];
            im += f[s] * si[idx];
            idx -= t;
            if (idx < 0) idx += n;
        }
        a[t] = re;
        b[t] = im;
    }

    // Za d = 0 svi su moduli <= M = 2000 * n. Kako je G_0 = F_0 realan i |G_0| <= M,
    // za |d| > 2M vrijedi |G_0 + d| > M, pa je optimalni d u [-2M, 2M].
    long long M = 2000LL * n;
    long long lo = -2 * M - 5, hi = 2 * M + 5;

    // Ternarno pretraživanje po cijelim brojevima (h je strogo konveksna).
    while (hi - lo > 2) {
        long long m1 = lo + (hi - lo) / 3;
        long long m2 = hi - (hi - lo) / 3;
        if (h(m1) < h(m2)) hi = m2; // minimum je lijevo od m2
        else lo = m1;               // minimum je desno od m1 (ili između m1 i m2)
    }
    ld best = h(lo);
    for (long long d = lo + 1; d <= hi; d++) best = min(best, h(d));

    printf("%.12Lf\n", sqrtl(best));
    return 0;
}
