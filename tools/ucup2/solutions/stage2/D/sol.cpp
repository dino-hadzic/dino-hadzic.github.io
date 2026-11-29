// 2nd Universal Cup, Stage 2: SPb – D "Bishops"
// Najveći broj lovaca koji se međusobno ne napadaju na ploči n x m.
//
// Polje (i, j) leži na "zbrojnoj" dijagonali s = i + j i na "razlikovnoj" dijagonali
// d = i - j. Lovci se ne napadaju točno onda kad nikoja dva ne dijele dijagonalu, pa je
// traženi skup najveće sparivanje u bipartitnom grafu (zbrojne dijagonale, razlikovne
// dijagonale), u kojem je svako polje jedan brid.
//
// Zbrojna dijagonala s siječe razlikovne dijagonale d = 2i - s za i = lo..hi, tj. sve d
// iste parnosti kao s iz segmenta [2*lo - s, 2*hi - s]. Sparivanje "segmenti - točke"
// rješava pohlepni algoritam: segmente obrađujemo po rastućem desnom kraju i svakome
// dajemo najmanju još slobodnu točku (odgovarajuće parnosti) unutar segmenta.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;

    // Razlikovne dijagonale pomičemo za m da indeksi budu pozitivni: e = d + m, 1 <= e <= n + m - 1.
    int brojTocaka = n + m - 1;

    // Segment [L, R] (u pomaknutim indeksima) za svaku zbrojnu dijagonalu s = 2..n+m.
    struct Segment { int L, R, s; };
    vector<Segment> seg;
    seg.reserve(n + m);
    for (int s = 2; s <= n + m; s++) {
        int lo = max(1, s - m);      // najmanji redak na dijagonali s
        int hi = min(n, s - 1);      // najveći redak na dijagonali s
        seg.push_back({2 * lo - s + m, 2 * hi - s + m, s});
    }
    sort(seg.begin(), seg.end(), [](const Segment& a, const Segment& b) {
        return a.R < b.R;
    });

    // sljedeca[e] = kandidat za najmanju slobodnu točku >= e iste parnosti kao e
    // (unija-pronađi sa skokovima po 2; indeksi > brojTocaka znače "nema više").
    vector<int> sljedeca(brojTocaka + 3);
    iota(sljedeca.begin(), sljedeca.end(), 0);
    auto nadji = [&](int e) {
        int korijen = e;
        while (sljedeca[korijen] != korijen) korijen = sljedeca[korijen];
        while (sljedeca[e] != korijen) {      // sažimanje puta, iterativno
            int iduci = sljedeca[e];
            sljedeca[e] = korijen;
            e = iduci;
        }
        return korijen;
    };

    vector<pair<int, int>> lovci;
    for (const Segment& g : seg) {
        int e = nadji(g.L);                   // najmanja slobodna točka >= L, parnosti kao s
        if (e > g.R) continue;                // segment ostaje nesparen
        sljedeca[e] = e + 2;                  // točka e je zauzeta
        int d = e - m;                        // i - j = d, i + j = s
        lovci.push_back({(g.s + d) / 2, (g.s - d) / 2});
    }

    printf("%d\n", (int)lovci.size());
    for (auto& [i, j] : lovci) printf("%d %d\n", i, j);
    return 0;
}
