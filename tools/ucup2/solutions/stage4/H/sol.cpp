// 2nd Universal Cup, Stage 4: Taipei – H "Harumachi Kaze" (interaktivni zadatak)
//
// Sluzbeni pristup: svaki "dragi" k nadopunimo vodecim nulama do k' = 2^T - 1.
// Za to drzimo najvise 8 pomaknutih kopija niza a i najvise 8 pomaknutih kopija
// niza b (kopija s pomakom s ima s nula ispred pravih elemenata), svaku u svom
// stablu odsjecaka velicine 2^T. Upit se tada svodi na istodobni silazak po dva
// stabla: na svakoj razini jedna usporedba odluci koje stablo ide desno, a koje lijevo.
//
// Sve vrijednosti u programu su "kodovi" (brojevi x koji predstavljaju skrivenu
// vrijednost p(x)); kod 0 jedini ima poznatu vrijednost: p(0) = 0.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

// ---- pozivi sucu -----------------------------------------------------------
static u64 ask(char t, u64 x, u64 y) {
    printf("%c %llu %llu\n", t, x, y);
    fflush(stdout);
    u64 z;
    if (scanf("%llu", &z) != 1) exit(0);
    return z;
}
// zbroj dvaju kodova; zbrajanje s nulom ne trosi poziv jer je p(0) = 0
static u64 add(u64 x, u64 y) {
    if (x == 0) return y;
    if (y == 0) return x;
    return ask('A', x, y);
}
// vraca true ako je p(x) <= p(y)
static bool lessEq(u64 x, u64 y) {
    if (x == y || x == 0) return true;
    if (y == 0) return false;
    return ask('C', x, y) == x;
}

int T, S; // stabla imaju S = 2^T listova
int n;

// Stablo odsjecaka nad nizom "s nula, zatim pravi elementi", odrezanim na S mjesta.
// sum[v] je kod zbroja podstabla; korijen (v = 1) nikad ne trebamo.
struct Tree {
    int shift = 0;   // broj dodanih nula na pocetku
    int real = 0;    // mjesta 0..real-1 postoje, ostala se ponasaju kao +beskonacno
    vector<u64> sum; // hrpa: djeca cvora v su 2v i 2v+1, listovi su S..2S-1

    void build(int s, const vector<u64>& x) {
        shift = s;
        real = min(S, s + n);
        sum.assign(2 * S, 0);
        for (int i = 0; i < n && s + i < S; i++) sum[S + s + i] = x[i];
        for (int v = S - 1; v >= 2; v--) sum[v] = add(sum[2 * v], sum[2 * v + 1]);
    }
    void update(int i, u64 val) { // i je 0-indeksirana pozicija u izvornom nizu
        if (shift + i >= S) return; // element je odrezan, nikad ne utjece na odgovor
        int v = S + shift + i;
        sum[v] = val;
        for (v >>= 1; v >= 2; v >>= 1) sum[v] = add(sum[2 * v], sum[2 * v + 1]);
    }
};

// (2^T - 1)-vi najmanji medu prefiksnim zbrojevima dvaju stabala.
// Odredujemo koliko elemenata svakog niza ulazi medu k najmanjih (cA + cB = k);
// odgovor je veci od zadnjih uzetih elemenata A[cA] i B[cB].
static u64 query(const Tree& A, const Tree& B) {
    int u = 1, v = 1;       // trenutni cvorovi
    int offA = 0, offB = 0; // indeks prvog lista trenutnog cvora = broj vec uzetih elemenata
    u64 prefA = 0, prefB = 0; // zbroj svega lijevo od trenutnog cvora = zadnji uzeti element
    for (int h = S / 2; h >= 1; h /= 2) {
        // h-ti prefiksni zbroj unutar trenutnog prozora = pref + zbroj lijevog djeteta
        bool infA = offA + h - 1 >= A.real;
        bool infB = offB + h - 1 >= B.real;
        u64 x = infA ? 0 : add(prefA, A.sum[2 * u]);
        u64 y = infB ? 0 : add(prefB, B.sum[2 * v]);
        bool aWins; // je li A[h] <= B[h]
        if (infA) aWins = false;
        else if (infB) aWins = true;
        else aWins = lessEq(x, y);
        if (aWins) { // prvih h elemenata prozora od A je medu k najmanjih, iz B ih je najvise h-1
            prefA = x; offA += h;
            u = 2 * u + 1; v = 2 * v;
        } else {
            prefB = y; offB += h;
            v = 2 * v + 1; u = 2 * u;
        }
    }
    // k-ti najmanji je veci od dva zadnja uzeta elementa (ako iz nekog niza nije uzet
    // nijedan, njegov je pref jednak 0 pa ispravno "gubi")
    return lessEq(prefA, prefB) ? prefB : prefA;
}

int main() {
    int q, B;
    if (scanf("%d %d %d", &n, &q, &B) != 3) return 0;
    vector<u64> a(n), b(n);
    for (auto& x : a) scanf("%llu", &x);
    for (auto& x : b) scanf("%llu", &x);
    struct Query { int type, t, pos; u64 x; int k; };
    vector<Query> qs(q);
    for (auto& e : qs) {
        scanf("%d", &e.type);
        if (e.type == 1) scanf("%d %d %llu", &e.t, &e.pos, &e.x);
        else scanf("%d", &e.k);
    }

    // Za B = 16 vrijedi k <= 2n <= 32768, a 32768 nije palindrom, pa je k < 2^15.
    T = min(B, 15);
    S = 1 << T;

    // "Jedinice" dragog broja: par zrcalnih bitova (i, B-1-i) za i < 6 (ili srednji bit).
    // Svaki dragi k je zbroj nekog podskupa tezina w.
    vector<int> w;
    for (int i = 0; i < 6; i++) {
        int j = B - 1 - i;
        if (i > j) break;
        if (j >= T) continue; // taj bi bit dao k >= 2^T, sto je nemoguce
        w.push_back(i == j ? (1 << i) : (1 << i) + (1 << j));
    }
    int m = w.size(), m1 = min(m, 3), m2 = m - m1;
    int base = S - 1;
    for (int x : w) base -= x; // bitovi koji su u svakom dragom k jednaki 0

    // Pomaci: P pokriva prve tri jedinice, Q ostale (i stalni dio "base").
    // Za k = zbroj odabranih w vrijedi (S-1) - k = base + zbroj NEodabranih w.
    vector<int> P(1 << m1), Qs(1 << m2);
    for (int mask = 0; mask < (1 << m1); mask++) {
        P[mask] = 0;
        for (int i = 0; i < m1; i++) if (mask >> i & 1) P[mask] += w[i];
    }
    for (int mask = 0; mask < (1 << m2); mask++) {
        Qs[mask] = base;
        for (int i = 0; i < m2; i++) if (mask >> i & 1) Qs[mask] += w[m1 + i];
    }
    // which[k] = (indeks kopije od a, indeks kopije od b) s P + Q + k = S - 1
    vector<pair<int, int>> which(S, {-1, -1});
    for (int i = 0; i < (int)P.size(); i++)
        for (int j = 0; j < (int)Qs.size(); j++)
            which[S - 1 - P[i] - Qs[j]] = {i, j};

    vector<Tree> ta(P.size()), tb(Qs.size());
    for (int i = 0; i < (int)P.size(); i++) ta[i].build(P[i], a);
    for (int j = 0; j < (int)Qs.size(); j++) tb[j].build(Qs[j], b);

    vector<u64> ans;
    for (auto& e : qs) {
        if (e.type == 1) {
            if (e.t == 1) for (auto& t : ta) t.update(e.pos - 1, e.x);
            else for (auto& t : tb) t.update(e.pos - 1, e.x);
        } else {
            auto [i, j] = which[e.k];
            ans.push_back(query(ta[i], tb[j]));
        }
    }
    printf("! %d\n", (int)ans.size());
    for (size_t i = 0; i < ans.size(); i++) printf("%llu%c", ans[i], i + 1 < ans.size() ? ' ' : '\n');
    if (ans.empty()) printf("\n");
    fflush(stdout);
    return 0;
}
