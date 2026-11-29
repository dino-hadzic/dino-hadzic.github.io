// 2nd Universal Cup, Stage 4: Taipei – C "Computer Network"
// Nabrajamo broj dijeljenja k. Za fiksni k svaki niz operacija daje
//   a_i -> floor((a_i + X) / 2^k) + T,   0 <= X < 2^k,  T >= 0,
// a cijena mu je k + popcount(X) + T. Svaki par (a_i, b_i) daje nejednakost na X.
// Složenost: O(n log A).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

static char buf[1 << 25];
static size_t bufLen = 0, bufPos = 0;

// brzo čitanje nenegativnog cijelog broja (ulaz ima do 2 * 10^6 brojeva)
static inline int procitajZnak() {
    if (bufPos == bufLen) {
        bufLen = fread(buf, 1, sizeof(buf), stdin);
        bufPos = 0;
        if (bufLen == 0) return -1;
    }
    return buf[bufPos++];
}
static ll procitajBroj() {
    int c = procitajZnak();
    while (c != -1 && (c < '0' || c > '9')) c = procitajZnak();
    ll x = 0;
    while (c >= '0' && c <= '9') {
        x = x * 10 + (c - '0');
        c = procitajZnak();
    }
    return x;
}

// najmanji broj jedinica u binarnom zapisu nekog x iz [lo, hi] (lo <= hi)
static int najmanjePopcount(ll lo, ll hi) {
    int best = __builtin_popcountll(lo);
    // x > lo: na najvišem bitu j u kojem se razlikuju lo ima 0, x ima 1;
    // sve niže bitove isplati se ugasiti
    for (int j = 0; j < 40; j++) {
        if ((lo >> j) & 1) continue;
        ll x = ((lo >> j) | 1) << j;
        if (x <= hi) best = min(best, __builtin_popcountll(x));
    }
    return best;
}

int main() {
    int n = (int)procitajBroj();
    vector<ll> a(n), b(n);
    for (auto &x : a) x = procitajBroj();
    for (auto &x : b) x = procitajBroj();

    const ll INF = LLONG_MAX;
    ll odgovor = INF;
    // a_i < 2^30, pa je više od 30 dijeljenja beskorisno (31 radi sigurnosti)
    for (int k = 0; k <= 31; k++) {
        const ll pot = 1LL << k, maska = pot - 1;
        // d_i = b_i - floor(a_i / 2^k) mora biti T ili T + 1
        ll dmin = INF, dmax = -INF;
        for (int i = 0; i < n; i++) {
            ll d = b[i] - (a[i] >> k);
            dmin = min(dmin, d);
            dmax = max(dmax, d);
        }
        if (dmin < 0 || dmax - dmin > 1) continue;
        if (dmin == dmax) {
            // nitko ne treba prijenos: X = 0, T = dmin
            odgovor = min(odgovor, (ll)k + dmin);
            continue;
        }
        // T = dmin; elementi s d_i = dmax trebaju prijenos (X >= 2^k - r_i),
        // elementi s d_i = dmin ga ne smiju imati (X < 2^k - r_i)
        ll lo = 0, hi = maska;
        for (int i = 0; i < n; i++) {
            ll d = b[i] - (a[i] >> k);
            ll prag = pot - (a[i] & maska);
            if (d == dmax) lo = max(lo, prag);
            else hi = min(hi, prag - 1);
        }
        if (lo > hi) continue;
        odgovor = min(odgovor, (ll)k + dmin + najmanjePopcount(lo, hi));
    }
    printf("%lld\n", odgovor == INF ? -1LL : odgovor);
    return 0;
}
