// 2nd Universal Cup, Stage 5: Northern - L "LCSLCSLCS"
// LCS(A^n, B^m) pomoću ljepljivih pletenica (sticky braids / seaweed).
//  1) pletenica riječi A prema beskonačnoj periodičnoj riječi B^inf: periodična permutacija pi,
//     pi(j + q) = pi(j) + q, izračunata u O(|A||B|);
//  2) pletenica riječi A^n = n-ta "ljepljiva potencija" od pi (binarno potenciranje);
//     jedan ljepljivi umnožak periodičnih pletenica svodi se na konačan umnožak nad 3 perioda;
//  3) konačan ljepljivi umnožak = tropski (min,+) umnožak jediničnih Mongeovih matrica,
//     u O(N^2) zahvaljujući monotonosti položaja minimuma (Knuthova optimizacija);
//  4) LCS(A^n, B^m) = m*q - #{ s u [0, m*q) : pi_n(s) < m*q }.
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef __int128 big;            // pomaci niti mogu doseći n*|A|*|B| ~ 2.5e20
typedef unsigned short u16;

static int q;                    // duljina perioda (riječi B nakon izbacivanja suvišnih slova)

static big floorDiv(big a, big b) {          // b > 0
    big d = a / b;
    if (a % b != 0 && a < 0) d--;
    return d;
}

// Konačan ljepljivi umnožak permutacija P (vrh -> sredina) i Q (sredina -> dno) veličine N.
// DA(i,j) = #{ s >= i : P(s) < j },  DB(j,k) = #{ s >= j : Q(s) < k },
// DC(i,k) = min_j DA(i,j) + DB(j,k);  R(i) < k  <=>  DC(i,k) - DC(i+1,k) = 1.
static vector<int> stickyFinite(const vector<int>& P, const vector<int>& Q) {
    int N = P.size(), W = N + 1;
    static vector<u16> DA, DBt, DC, opt;
    DA.assign((size_t)W * W, 0);
    DBt.assign((size_t)W * W, 0);            // DBt[k][j] = DB(j,k) (transponirano radi brzine)
    DC.assign((size_t)W * W, 0);
    opt.assign((size_t)W * W, 0);
    for (int i = N - 1; i >= 0; i--) {
        const u16* nxt = &DA[(size_t)(i + 1) * W];
        u16* cur = &DA[(size_t)i * W];
        int p = P[i];
        for (int j = 0; j <= N; j++) cur[j] = nxt[j] + (p < j ? 1 : 0);
    }
    vector<int> Qinv(N);
    for (int j = 0; j < N; j++) Qinv[Q[j]] = j;
    for (int k = 1; k <= N; k++) {
        const u16* prv = &DBt[(size_t)(k - 1) * W];
        u16* cur = &DBt[(size_t)k * W];
        int pos = Qinv[k - 1];
        for (int j = 0; j <= N; j++) cur[j] = prv[j] + (pos >= j ? 1 : 0);
    }
    // najmanji položaj minimuma opt(i,k) ne pada ni po i ni po k:
    //   opt(i-1,k) <= opt(i,k) <= opt(i,k+1);
    // obilazimo dijagonale d = i - k rastućim redom pa su obje granice već poznate
    for (int d = -N; d <= N; d++) {
        for (int i = max(0, d), k = i - d; i <= N && k <= N; i++, k++) {
            int lo = (i > 0) ? opt[(size_t)(i - 1) * W + k] : 0;
            int hi = (k < N) ? opt[(size_t)i * W + k + 1] : N;
            const u16* a = &DA[(size_t)i * W];
            const u16* b = &DBt[(size_t)k * W];
            int best = INT_MAX, arg = lo;
            for (int j = lo; j <= hi; j++) {
                int v = (int)a[j] + (int)b[j];
                if (v < best) { best = v; arg = j; }
            }
            DC[(size_t)i * W + k] = (u16)best;
            opt[(size_t)i * W + k] = (u16)arg;
        }
    }
    vector<int> R(N);
    for (int i = 0; i < N; i++) {
        const u16* c0 = &DC[(size_t)i * W];
        const u16* c1 = &DC[(size_t)(i + 1) * W];
        int cnt = 0;                         // broj k iz [1, N] za koje R(i) >= k
        for (int k = 1; k <= N; k++) cnt += (c0[k] == c1[k]);
        R[i] = cnt;
    }
    return R;
}

// Ljepljivi umnožak periodičnih pletenica: x (gornja, vrh -> sredina) pa y (donja, sredina -> dno).
// x[r], y[r] za r u [0, q) su odredišta niti koje kreću iz stupca r.
static vector<big> stickyPeriodic(const vector<big>& x, const vector<big>& y) {
    int N = 3 * q;
    // niti koje sredinu sijeku u stupcima 0 .. 3q-1
    vector<big> topOfRes(q), top(N), bot(N);
    for (int r = 0; r < q; r++) {
        big mid = x[r];
        big per = floorDiv(mid, q);
        int c = (int)(mid - per * q);
        topOfRes[c] = (big)r - per * q;      // nit koja je u sredini u stupcu c
    }
    for (int m = 0; m < N; m++) {
        big shift = (big)(m / q) * q;
        top[m] = topOfRes[m % q] + shift;
        bot[m] = y[m % q] + shift;
    }
    // sažimanje koordinata: rang vrha i rang dna
    vector<int> byTop(N), byBot(N);
    iota(byTop.begin(), byTop.end(), 0);
    iota(byBot.begin(), byBot.end(), 0);
    sort(byTop.begin(), byTop.end(), [&](int a, int b) { return top[a] < top[b]; });
    sort(byBot.begin(), byBot.end(), [&](int a, int b) { return bot[a] < bot[b]; });
    vector<int> Q(N);
    for (int i = 0; i < N; i++) Q[byBot[i]] = i;
    vector<int> R = stickyFinite(byTop, Q);  // P(rang vrha) = stupac u sredini
    // vrijede samo niti srednjeg perioda (sredina u [q, 2q))
    vector<big> z(q);
    for (int i = 0; i < N; i++) {
        int m = byTop[i];
        if (m < q || m >= 2 * q) continue;
        big t = top[m], b = bot[byBot[R[i]]];
        big per = floorDiv(t, q);
        z[(int)(t - per * q)] = b - per * q;
    }
    return z;
}

int main() {
    ll n, m;
    string A, B;
    cin >> n >> m >> A >> B;
    // slova koja se ne pojavljuju u obje riječi ne mogu biti u zajedničkom podnizu
    bool inA[26] = {}, inB[26] = {};
    for (char c : A) inA[c - 'A'] = true;
    for (char c : B) inB[c - 'A'] = true;
    string a, b;
    for (char c : A) if (inB[c - 'A']) a += c;
    for (char c : B) if (inA[c - 'A']) b += c;
    if (a.empty()) { puts("0"); return 0; }
    q = b.size();

    // pletenica riječi a prema b^inf: cur[c] = polazni stupac niti koja je trenutno u stupcu c
    vector<big> cur(q), nw(q);
    for (int c = 0; c < q; c++) cur[c] = c;
    for (char ch : a) {
        int j0 = 0;
        while (b[j0] != ch) j0++;            // "zid": u toj ćeliji nit odozgo sigurno skreće desno
        big h = cur[j0];                     // nit koja putuje vodoravno
        for (int t = 1; t <= q; t++) {
            int c = j0 + t, cm = c >= q ? c - q : c;
            big v = cur[cm] + (c >= q ? q : 0);   // nit koja dolazi odozgo u stupac c
            if (b[cm] == ch || h > v) {      // podudaranje ili su se niti već križale: skreću
                nw[cm] = h - (c >= q ? q : 0);
                h = v;
            } else {                         // križaju se: v nastavlja dolje, h desno
                nw[cm] = v - (c >= q ? q : 0);
            }
        }
        swap(cur, nw);
    }
    vector<big> base(q);
    for (int c = 0; c < q; c++) {
        big o = cur[c];
        big per = floorDiv(o, q);
        base[(int)(o - per * q)] = (big)c - per * q;
    }

    // binarno potenciranje: pletenica riječi a^n
    vector<big> res;
    bool have = false;
    for (ll e = n; e > 0; e >>= 1) {
        if (e & 1) {
            if (have) res = stickyPeriodic(res, base);
            else { res = base; have = true; }
        }
        if (e > 1) base = stickyPeriodic(base, base);
    }

    // LCS = m*q - broj niti iz [0, m*q) koje završe lijevo od m*q
    big total = (big)m * q, stay = 0;
    for (int r = 0; r < q; r++) {
        // niti r + t*q, t u [0, m): završavaju u res[r] + t*q
        big cnt = floorDiv(total - res[r] - 1, q) + 1;
        if (cnt < 0) cnt = 0;
        if (cnt > m) cnt = m;
        stay += cnt;
    }
    printf("%lld\n", (ll)(total - stay));
    return 0;
}
