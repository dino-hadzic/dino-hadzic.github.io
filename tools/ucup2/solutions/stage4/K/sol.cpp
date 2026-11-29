// UCup 2, Stage 4 (Taipei), K. Keychain
// Za fiksno središte O najbolji je polumjer kružnice Γ jednak (dmax + dmin) / 2, a potreban
// R = (dmax - dmin) / 2. Tražimo dakle točku O s najmanjom razlikom udaljenosti do najdalje i
// najbliže zadane točke (prsten najmanje širine), a pravac odgovara "središtu u beskonačnosti":
// tada je R polovica širine skupa točaka (rotirajuća šestila na konveksnoj ljusci).
// Minimum po O postiže se u vrhu Voronoijeva dijagrama (VD), u vrhu dijagrama najdalje točke
// (FPVD) ili u sjecištu brida VD-a s bridom FPVD-a. Oba dijagrama gradimo presjekom
// poluravnina (ćeliju po ćeliju), a sve se usporedbe rade egzaktno u cijelim brojevima (__int128).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef __int128 lll;
typedef long double ld;

// Poluravnina a*x + b*y <= c. id je indeks točke s kojom je simetrala povučena (-1 za okvir).
struct Polurav {
    ll a, b, c;
    int id;
};

// Okvir koji ćelije čini omeđenima. Sjecište dviju simetrala ima koordinate manje od 8e15,
// pa okvir od 1e17 ne odsijeca nijednog kandidata.
const ll OKVIR = 100000000000000000LL;

int n;
vector<ll> px, py;

static inline int poluKrug(const Polurav& h) { return (h.b > 0 || (h.b == 0 && h.a > 0)) ? 0 : 1; }

// Uređaj po kutu normale (a, b); kod jednakog smjera prva dolazi stroža poluravnina.
static bool manjiKut(const Polurav& p, const Polurav& q) {
    int hp = poluKrug(p), hq = poluKrug(q);
    if (hp != hq) return hp < hq;
    ll v = p.a * q.b - q.a * p.b;
    if (v != 0) return v > 0;
    return (lll)p.c * (llabs(q.a) + llabs(q.b)) < (lll)q.c * (llabs(p.a) + llabs(p.b));
}
static bool istiSmjer(const Polurav& p, const Polurav& q) {
    return poluKrug(p) == poluKrug(q) && p.a * q.b - q.a * p.b == 0;
}

// Predznak izraza h.a*x + h.b*y - h.c u sjecištu rubnih pravaca poluravnina p i q
// (> 0 znači da je sjecište izvan h, 0 da leži na njezinu rubu).
static int strana(const Polurav& p, const Polurav& q, const Polurav& h) {
    lll Z = (lll)p.a * q.b - (lll)q.a * p.b;
    lll X = (lll)p.c * q.b - (lll)q.c * p.b;
    lll Y = (lll)p.a * q.c - (lll)q.a * p.c;
    lll s = h.a * X + h.b * Y - (lll)h.c * Z;
    if (Z < 0) s = -s;
    return s > 0 ? 1 : (s < 0 ? -1 : 0);
}

// Presjek poluravnina (uvijek omeđen zbog okvira i s nepraznom unutrašnjošću).
// Vraća rubne pravce u smjeru suprotnom od kazaljke na satu; suvišne poluravnine su izbačene.
static vector<Polurav> presjek(vector<Polurav>& v) {
    v.push_back({1, 0, OKVIR, -1});
    v.push_back({-1, 0, OKVIR, -1});
    v.push_back({0, 1, OKVIR, -1});
    v.push_back({0, -1, OKVIR, -1});
    sort(v.begin(), v.end(), manjiKut);
    vector<Polurav> q(v.size());
    int glava = 0, rep = 0;                       // red je q[glava .. rep-1]
    for (size_t i = 0; i < v.size(); ++i) {
        if (i > 0 && istiSmjer(v[i - 1], v[i])) continue;      // blaža paralelna poluravnina
        while (rep - glava >= 2 && strana(q[rep - 2], q[rep - 1], v[i]) >= 0) --rep;
        while (rep - glava >= 2 && strana(q[glava], q[glava + 1], v[i]) >= 0) ++glava;
        q[rep++] = v[i];
    }
    while (rep - glava > 2 && strana(q[rep - 2], q[rep - 1], q[glava]) >= 0) --rep;
    while (rep - glava > 2 && strana(q[glava], q[glava + 1], q[rep - 1]) >= 0) ++glava;
    return vector<Polurav>(q.begin() + glava, q.begin() + rep);
}

// Brid dijagrama: dio pravca L omeđen susjednim poluravninama iste ćelije.
struct Brid {
    Polurav L, prije, poslije;
    int tocka;        // točka čija je ovo ćelija (najbliža na bridu VD-a, najdalja na bridu FPVD-a)
};
// Vrh dijagrama: sjecište dvaju susjednih rubnih pravaca ćelije točke `tocka`.
struct Vrh {
    ll X, Y, Z;       // koordinate (X/Z, Y/Z), Z > 0
    int tocka;
};

// Gradi ćeliju točke i (najbliža: predznak = +1, najdalja: predznak = -1) u odnosu na točke
// iz popisa `ostale` i dodaje njezine bridove i vrhove. Svaki brid i vrh pripada više ćelija,
// pa ga bilježimo samo u ćeliji točke s najmanjim indeksom.
static void celija(int i, const vector<int>& ostale, int predznak, vector<Brid>& bridovi, vector<Vrh>& vrhovi) {
    vector<Polurav> v;
    v.reserve(ostale.size() + 4);
    for (int j : ostale) {
        if (j == i) continue;
        // |O - p_i| <= |O - p_j|  <=>  2 (p_j - p_i) . O <= |p_j|^2 - |p_i|^2
        ll a = 2 * (px[j] - px[i]), b = 2 * (py[j] - py[i]);
        ll c = px[j] * px[j] + py[j] * py[j] - px[i] * px[i] - py[i] * py[i];
        v.push_back({predznak * a, predznak * b, predznak * c, j});
    }
    vector<Polurav> q = presjek(v);
    int m = q.size();
    for (int k = 0; k < m; ++k) {
        const Polurav& L = q[k];
        const Polurav& sljed = q[(k + 1) % m];
        if (L.id < 0) continue;
        if (i < L.id) bridovi.push_back({L, q[(k + m - 1) % m], sljed, i});
        if (sljed.id >= 0 && i < L.id && i < sljed.id) {
            ll Z = L.a * sljed.b - sljed.a * L.b;
            ll X = L.c * sljed.b - sljed.c * L.b;
            ll Y = L.a * sljed.c - sljed.a * L.c;
            if (Z < 0) { Z = -Z; X = -X; Y = -Y; }
            vrhovi.push_back({X, Y, Z, i});
        }
    }
}

// Najbolje do sada pronađeno središte.
ld najR = 1e30L, najr = 0;
ll najX = 0, najY = 0, najZ = 1;

// Središte O = (X/Z, Y/Z), Z > 0, najbliža točka je `bl`, najdalja `dl`.
// dmax - dmin računamo kao (dmax^2 - dmin^2) / (dmax + dmin): brojnik je egzaktan cijeli broj,
// pa nema poništavanja znamenki ni kad je središte vrlo daleko.
static inline void kandidat(ll X, ll Y, ll Z, int bl, int dl) {
    lll brojnik = (lll)(px[bl] - px[dl]) * (2 * X - (px[bl] + px[dl]) * Z)
                + (lll)(py[bl] - py[dl]) * (2 * Y - (py[bl] + py[dl]) * Z);
    ld ux = (ld)(X - px[bl] * Z), uy = (ld)(Y - py[bl] * Z);
    ld vx = (ld)(X - px[dl] * Z), vy = (ld)(Y - py[dl] * Z);
    ld zbroj = (sqrtl(ux * ux + uy * uy) + sqrtl(vx * vx + vy * vy)) / (ld)Z;   // dmin + dmax
    ld R = (ld)brojnik / (ld)Z / zbroj / 2;
    if (R < najR) { najR = R; najr = zbroj / 2; najX = X; najY = Y; najZ = Z; }
}

// Je li točka (X/Z, Y/Z), Z > 0, u poluravnini h (rub uključen)?
static inline bool unutra(const Polurav& h, ll X, ll Y, ll Z) {
    return (lll)h.a * X + (lll)h.b * Y - (lll)h.c * Z <= 0;
}

int main() {
    if (scanf("%d", &n) != 1) return 0;
    px.resize(n); py.resize(n);
    for (int i = 0; i < n; ++i) scanf("%lld %lld", &px[i], &py[i]);

    // --- konveksna ljuska (samo pravi vrhovi), suprotno od kazaljke na satu ---
    vector<int> red(n);
    iota(red.begin(), red.end(), 0);
    sort(red.begin(), red.end(), [](int a, int b) { return px[a] != px[b] ? px[a] < px[b] : py[a] < py[b]; });
    auto vekt = [](int o, int a, int b) {
        return (px[a] - px[o]) * (py[b] - py[o]) - (py[a] - py[o]) * (px[b] - px[o]);
    };
    vector<int> lj;
    for (int prolaz = 0; prolaz < 2; ++prolaz) {
        size_t donja = lj.size();
        for (int t = 0; t < n; ++t) {
            int p = prolaz == 0 ? red[t] : red[n - 1 - t];
            while (lj.size() >= donja + 2 && vekt(lj[lj.size() - 2], lj.back(), p) <= 0) lj.pop_back();
            lj.push_back(p);
        }
        lj.pop_back();
    }
    int h = lj.size();

    // --- sve točke kolinearne (uključujući n <= 2): pravac kroz njih, R = 0 ---
    if (h < 3) {
        ll a = 1, b = 0;
        if (n >= 2) { a = -(py[red[n - 1]] - py[red[0]]); b = px[red[n - 1]] - px[red[0]]; }
        printf("0\nL %lld %lld %lld\n", a, b, a * px[red[0]] + b * py[red[0]]);
        return 0;
    }

    // --- pravac: polovica širine skupa, rotirajuća šestila ---
    // Najuža traka ima jedan rub na stranici ljuske; za stranicu (u, v) tražimo najdalji vrh.
    ld linR = 1e30L;
    ll linA = 0, linB = 0, linC = 0;
    for (int i = 0, j = 1; i < h; ++i) {
        int u = lj[i], v = lj[(i + 1) % h];
        while (vekt(u, v, lj[(j + 1) % h]) > vekt(u, v, lj[j])) j = (j + 1) % h;
        ll dx = px[v] - px[u], dy = py[v] - py[u];
        ld R = (ld)vekt(u, v, lj[j]) / sqrtl((ld)(dx * dx + dy * dy)) / 2;
        if (R < linR) {
            linR = R;
            // pravac po sredini trake: normala (-dy, dx), sve pomnoženo s 2 da c bude cijeli
            ll su = -dy * px[u] + dx * py[u], sj = -dy * px[lj[j]] + dx * py[lj[j]];
            linA = -2 * dy; linB = 2 * dx; linC = su + sj;
        }
    }

    // --- Voronoijev dijagram (sve točke) i dijagram najdalje točke (vrhovi ljuske) ---
    vector<int> sve(n);
    iota(sve.begin(), sve.end(), 0);
    vector<Brid> bridVD, bridFP;
    vector<Vrh> vrhVD, vrhFP;
    for (int i = 0; i < n; ++i) celija(i, sve, +1, bridVD, vrhVD);
    for (int i : lj) celija(i, lj, -1, bridFP, vrhFP);

    // --- kandidati 1: vrhovi VD-a (najbliža točka poznata, najdalju tražimo po ljusci) ---
    // |O - p|^2 = |p|^2 - 2 O.p + |O|^2, pa uspoređujemo Z |p|^2 - 2 (X x + Y y).
    auto kljuc = [](const Vrh& w, int p) {
        return (lll)w.Z * (px[p] * px[p] + py[p] * py[p]) - 2 * ((lll)w.X * px[p] + (lll)w.Y * py[p]);
    };
    for (const Vrh& w : vrhVD) {
        int dl = lj[0];
        lll naj = kljuc(w, dl);
        for (int p : lj) { lll k = kljuc(w, p); if (k > naj) { naj = k; dl = p; } }
        kandidat(w.X, w.Y, w.Z, w.tocka, dl);
    }
    // --- kandidati 2: vrhovi FPVD-a (najdalja točka poznata, najbližu tražimo među svima) ---
    for (const Vrh& w : vrhFP) {
        int bl = 0;
        lll naj = kljuc(w, 0);
        for (int p = 1; p < n; ++p) { lll k = kljuc(w, p); if (k < naj) { naj = k; bl = p; } }
        kandidat(w.X, w.Y, w.Z, bl, w.tocka);
    }
    // --- kandidati 3: sjecišta brida VD-a i brida FPVD-a ---
    for (const Brid& e : bridVD) {
        for (const Brid& f : bridFP) {
            ll Z = e.L.a * f.L.b - f.L.a * e.L.b;
            if (Z == 0) continue;                 // paralelni bridovi: krajevi su već pokriveni vrhovima
            ll X = e.L.c * f.L.b - f.L.c * e.L.b;
            ll Y = e.L.a * f.L.c - f.L.a * e.L.c;
            if (Z < 0) { Z = -Z; X = -X; Y = -Y; }
            if (!unutra(e.prije, X, Y, Z) || !unutra(e.poslije, X, Y, Z)) continue;
            if (!unutra(f.prije, X, Y, Z) || !unutra(f.poslije, X, Y, Z)) continue;
            kandidat(X, Y, Z, e.tocka, f.tocka);
        }
    }

    if (linR <= najR) {
        printf("%.12Lf\nL %lld %lld %lld\n", linR, linA, linB, linC);
    } else {
        printf("%.12Lf\nC %lld %lld %lld %.12Lf\n", najR, najX, najY, najZ, najr);
    }
    return 0;
}
