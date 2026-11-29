// UCup 2, Stage 3 (Binjiang), K. Sequence Shift
// Ideja: svi su brojevi slučajni, pa je odgovor gotovo uvijek "velik".
// Odaberemo prag lim. Par (a_i, B_j) zovemo teškim ako je a_i + B_j >= lim.
// Kad stigne novi B_j, prođemo po nizu a silazno dok je zbroj >= lim i svaki
// teški par upišemo u ans[j - i] (to je trenutak u kojem su a_i i B_j poravnati).
// Ako je ans[t] != 0, to je odgovor; inače (rijetko) odgovor računamo u O(n).
// Očekivano vrijeme O((n + q) log(n + q)); točnost NE ovisi o slučajnosti.
#include <bits/stdc++.h>
using namespace std;

static char buf[1 << 25];
static size_t bufLen = 0, bufPos = 0;

static inline int citajZnak() {
    if (bufPos == bufLen) {
        bufLen = fread(buf, 1, sizeof(buf), stdin);
        bufPos = 0;
        if (bufLen == 0) return -1;
    }
    return buf[bufPos++];
}

static inline long long citajBroj() {
    int c = citajZnak();
    while (c != -1 && (c < '0' || c > '9')) c = citajZnak();
    long long x = 0;
    while (c >= '0' && c <= '9') {
        x = x * 10 + (c - '0');
        c = citajZnak();
    }
    return x;
}

int main() {
    int n = (int)citajBroj();
    int q = (int)citajBroj();
    int m = n + q;                               // ukupan broj elemenata niza B

    vector<int> a(n + 1);
    for (int i = 1; i <= n; i++) a[i] = (int)citajBroj();

    // indeksi niza a poredani silazno po vrijednosti
    vector<int> red(n);
    iota(red.begin(), red.end(), 1);
    sort(red.begin(), red.end(), [&](int x, int y) { return a[x] > a[y]; });
    vector<int> vrijednost(n);                   // a[red[p]], da prolaz bude slijedan
    for (int p = 0; p < n; p++) vrijednost[p] = a[red[p]];

    // Prag: želimo P(a + b >= lim) = L / n, gdje je L = max(1, ln(nq / m)).
    // Za brojeve jednolike na [1, 1e9] to je lim = 2e9 - s * 1e9, s = sqrt(2L / n).
    const double MAKS = 1e9;
    double L = 1.0;
    if (q > 0) L = max(1.0, log((double)n * (double)q / (double)m));
    double s = sqrt(2.0 * L / (double)n);
    long long lim = (s >= 2.0) ? 0 : (long long)ceil(2.0 * MAKS - s * MAKS);

    vector<int> B(m + 1);                        // B[1..n] početni b, B[n+t] = t-ti dodani broj
    vector<unsigned> ans(q + 1, 0);              // najveći teški zbroj za pomak t (0 = nema ga)

    // obradi novi element B[j]: svi teški parovi (i, j) idu u ans[j - i]
    auto dodaj = [&](int j) {
        long long v = B[j];
        for (int p = 0; p < n && vrijednost[p] + v >= lim; p++) {
            int t = j - red[p];                  // pomak pri kojem je a_i ispod B_j
            if (t < 0 || t > q) continue;
            unsigned zbroj = (unsigned)(vrijednost[p] + v);
            if (zbroj > ans[t]) ans[t] = zbroj;
        }
    };

    // odgovor za pomak t: ili je već zapisan, ili ga računamo izravno
    auto odgovor = [&](int t) -> long long {
        if (ans[t] != 0) return ans[t];
        long long naj = 0;
        const int *pa = a.data(), *pb = B.data() + t;
        for (int i = 1; i <= n; i++) {
            long long z = (long long)pa[i] + pb[i];
            if (z > naj) naj = z;
        }
        return naj;
    };

    for (int j = 1; j <= n; j++) {
        B[j] = (int)citajBroj();
        dodaj(j);
    }

    string izlaz;
    izlaz.reserve((size_t)(q + 1) * 11);
    long long zadnji = odgovor(0);
    izlaz += to_string(zadnji);
    izlaz += '\n';
    for (int t = 1; t <= q; t++) {
        long long v = citajBroj() ^ zadnji;      // dešifriranje
        B[n + t] = (int)v;
        dodaj(n + t);
        zadnji = odgovor(t);
        izlaz += to_string(zadnji);
        izlaz += '\n';
    }
    fwrite(izlaz.data(), 1, izlaz.size(), stdout);
    return 0;
}
