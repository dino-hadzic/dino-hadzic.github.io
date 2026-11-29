// 2nd Universal Cup, Stage 2: SPb – J "Transport Pluses"
// Optimalan put ima jedan od tri oblika:
//   1) ravno pješice od kuće A do izložbe B,
//   2) pješice do plusa i, jedna vožnja plusom i, pješice do B,
//   3) pješice do plusa i, vožnja plusom i do sjecišta s plusom j,
//      vožnja plusom j, pješice do B.
// Udaljenost točke (x, y) od plusa i je min(|x - x_i|, |y - y_i|).
#include <bits/stdc++.h>
using namespace std;

int n, t;
int ax, ay, bx, by;   // kuća A i izložba B
vector<int> px, py;   // središta pluseva

// Udaljenost točke (x, y) od plusa i.
int udaljenost(int x, int y, int i) {
    return min(abs(x - px[i]), abs(y - py[i]));
}

// Najbliža točka plusa i točki (x, y): okomita projekcija na bliži od dva pravca.
pair<int, int> projekcija(int x, int y, int i) {
    if (abs(x - px[i]) <= abs(y - py[i])) return {px[i], y};  // na okomiti pravac x = x_i
    return {x, py[i]};                                        // na vodoravni pravac y = y_i
}

int main() {
    scanf("%d %d", &n, &t);
    scanf("%d %d", &ax, &ay);
    scanf("%d %d", &bx, &by);
    px.resize(n);
    py.resize(n);
    for (int i = 0; i < n; i++) scanf("%d %d", &px[i], &py[i]);

    // Slučaj 1: ravno pješice.
    double izravno = sqrt((double)((ax - bx) * (ax - bx) + (ay - by) * (ay - by)));

    // Slučaj 2: jedan plus. Sve su veličine ovdje cijeli brojevi.
    const int INF = INT_MAX;
    int jedan = INF, jedanI = -1;
    // Slučaj 3: dva plusa – minimumi po i i po j su neovisni.
    int odA = INF, plusA = -1;  // plus najbliži kući
    int odB = INF, plusB = -1;  // plus najbliži izložbi
    for (int i = 0; i < n; i++) {
        int da = udaljenost(ax, ay, i), db = udaljenost(bx, by, i);
        if (da + db + t < jedan) { jedan = da + db + t; jedanI = i; }
        if (da < odA) { odA = da; plusA = i; }
        if (db < odB) { odB = db; plusB = i; }
    }
    int dva = (n > 0) ? odA + odB + 2 * t : INF;

    // Potezi puta: (broj plusa ili 0, x, y).
    vector<array<int, 3>> potezi;
    int cx = ax, cy = ay;  // trenutni položaj
    auto pjesice = [&](int x, int y) {
        if (x == cx && y == cy) return;  // potez duljine 0 ne ispisujemo
        potezi.push_back({0, x, y});
        cx = x; cy = y;
    };
    auto plusom = [&](int i, int x, int y) {
        potezi.push_back({i + 1, x, y});
        cx = x; cy = y;
    };

    double odgovor;
    if (n == 0 || (izravno <= jedan && izravno <= dva)) {
        odgovor = izravno;
        pjesice(bx, by);
    } else if (jedan <= dva) {
        odgovor = jedan;
        int i = jedanI;
        auto [sx, sy] = projekcija(ax, ay, i);  // gdje ulazimo u plus
        auto [ex, ey] = projekcija(bx, by, i);  // gdje izlazimo iz plusa
        pjesice(sx, sy);
        plusom(i, ex, ey);
        pjesice(bx, by);
    } else {
        // Ovdje je dva < jedan, pa je sigurno plusA != plusB.
        odgovor = dva;
        int i = plusA, j = plusB;
        auto [sx, sy] = projekcija(ax, ay, i);
        auto [ex, ey] = projekcija(bx, by, j);
        pjesice(sx, sy);
        plusom(i, px[i], py[j]);  // sjecište okomitog pravca plusa i i vodoravnog pravca plusa j
        plusom(j, ex, ey);
        pjesice(bx, by);
    }

    printf("%.10f\n", odgovor);
    printf("%d\n", (int)potezi.size());
    for (auto& p : potezi) printf("%d %d %d\n", p[0], p[1], p[2]);
    return 0;
}
