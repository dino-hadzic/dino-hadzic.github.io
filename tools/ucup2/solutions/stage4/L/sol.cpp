// UCup 2, Stage 4 (Taipei), L. Lines
// max_i F_i(t) = max_x (a_x + t x) + max_y (b_y + t y) + max_z (c_z + t z).
// F_i je strogo najveća za neki t točno onda kad je i vrh gornje konveksne ljuske
// točaka (i, g_i), a ta je ljuska zbroj (Minkowskog) gornjih ljuski nizova a, b i c:
// bridove triju ljuski spojimo po padajućem nagibu, a bridovi jednakog nagiba
// stapaju se u jedan brid. Ispisujemo sve indekse koji NISU vrhovi.
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

struct Brid {
    ll dx, dy;                      // vektor brida ljuske, dx > 0; nagib je dy / dx
};

// je li nagib brida p strogo veći od nagiba brida q (bez dijeljenja; |umnožak| <= 3e14)
static bool strmiji(const Brid &p, const Brid &q) {
    return p.dy * q.dx > q.dy * p.dx;
}

// bridovi gornje konveksne ljuske točaka (x, v[x]), slijeva nadesno (nagibi strogo padaju)
static vector<Brid> gornjaLjuska(const vector<ll> &v) {
    int n = (int)v.size();
    vector<int> stog;               // x-koordinate vrhova ljuske
    for (int x = 0; x < n; ++x) {
        while (stog.size() >= 2) {
            int p = stog[stog.size() - 2], q = stog.back();
            // q izbacujemo ako nije strogo iznad dužine p -> x
            ll vekt = (ll)(q - p) * (v[x] - v[p]) - (v[q] - v[p]) * (ll)(x - p);
            if (vekt >= 0) stog.pop_back();
            else break;
        }
        stog.push_back(x);
    }
    vector<Brid> bridovi;
    for (size_t j = 1; j < stog.size(); ++j)
        bridovi.push_back({(ll)(stog[j] - stog[j - 1]), v[stog[j]] - v[stog[j - 1]]});
    return bridovi;
}

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<Brid> svi;               // bridovi svih triju ljuski, po padajućem nagibu
    for (int k = 0; k < 3; ++k) {
        vector<ll> v(n + 1);
        for (int x = 0; x <= n; ++x) scanf("%lld", &v[x]);
        vector<Brid> e = gornjaLjuska(v), spojeno(svi.size() + e.size());
        merge(svi.begin(), svi.end(), e.begin(), e.end(), spojeno.begin(), strmiji);
        svi.swap(spojeno);
    }

    // Šetnja po zbroju ljuski: krećemo iz i = 0, a vrh je svako mjesto na kojem se nagib promijeni.
    vector<char> vrh(3 * n + 1, 0);
    vrh[0] = 1;
    ll i = 0;
    for (size_t j = 0; j < svi.size(); ++j) {
        i += svi[j].dx;
        bool istiNagib = j + 1 < svi.size() && !strmiji(svi[j], svi[j + 1]);
        if (!istiNagib) vrh[i] = 1; // sljedeći brid je strogo položeniji (ili ga nema)
    }

    vector<int> odgovor;
    for (int j = 0; j <= 3 * n; ++j)
        if (!vrh[j]) odgovor.push_back(j);
    printf("%d\n", (int)odgovor.size());
    for (size_t j = 0; j < odgovor.size(); ++j)
        printf("%d%c", odgovor[j], j + 1 < odgovor.size() ? ' ' : '\n');
    if (odgovor.empty()) printf("\n");
    return 0;
}
