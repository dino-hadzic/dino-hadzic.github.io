// 2nd Universal Cup, Stage 2: SPb – F "Forward-Capturing Pawns"
// Retrogradna analiza svih pozicija "bijeli kralj + bijela figura protiv crnog kralja".
// Figura je pješak (koji tuče ravno naprijed) ili ono u što se pješak promaknuo.
#include <bits/stdc++.h>
using namespace std;

// Vrste bijele figure. Polje je broj 8 * red + stupac (red 0 = prvi red, stupac 0 = "a").
enum { PAWN = 0, KNIGHT = 1, BISHOP = 2, ROOK = 3, QUEEN = 4, KINDS = 5 };
enum { WHITE = 0, BLACK = 1 };

static const int DR[8] = {1, 1, 1, 0, 0, -1, -1, -1};      // kraljevi pomaci (i smjerovi dame)
static const int DC[8] = {1, 0, -1, 1, -1, 1, 0, -1};
static const int NR[8] = {1, 2, 2, 1, -1, -2, -2, -1};     // skakačevi pomaci
static const int NC[8] = {2, 1, -1, -2, -2, -1, 1, 2};

static bool adjacentSq[64][64];          // jesu li dva polja susjedna (stranicom ili vrhom)
static vector<int> kingTo[64];           // polja susjedna zadanom polju

// win[s] = 1: u stanju s bijeli pobjeđuje (ako je crni na potezu, to znači da je crni izgubljen).
static vector<unsigned char> win;
// movesLeft[s] (samo crni na potezu): broj legalnih poteza crnog koji još NE vode u dobiveno stanje.
static vector<unsigned char> movesLeft;

static inline int encode(int kind, int wk, int x, int bk, int side) {
    return ((((kind * 64 + wk) * 64 + x) * 64 + bk) << 1) | side;
}

static inline bool inside(int r, int c) { return 0 <= r && r < 8 && 0 <= c && c < 8; }

// Smije li se figura vrste kind kretati u smjeru d (indeks u DR/DC)?
static inline bool slides(int kind, int d) {
    bool straight = (DR[d] == 0 || DC[d] == 0);
    if (kind == QUEEN) return true;
    if (kind == ROOK) return straight;
    if (kind == BISHOP) return !straight;
    return false;
}

// Napada li bijela figura (kind, na polju x) polje t, ako joj smeta samo bijeli kralj na wk?
// Crnog kralja namjerno ne brojimo kao prepreku: kad se on pomakne, linija kroz njegovo
// staro polje ostaje otvorena, a do njegova novog polja t figura ionako "vidi".
static bool attacks(int kind, int x, int t, int wk) {
    if (x == t) return false;
    int xr = x >> 3, xc = x & 7, tr = t >> 3, tc = t & 7;
    if (kind == PAWN) {
        if (xc != tc) return false;
        if (tr == xr + 1) return true;                          // polje ispred pješaka
        return xr == 1 && tr == 3 && x + 8 != wk;               // dva polja ispred, iz 2. reda
    }
    if (kind == KNIGHT) {
        int a = abs(xr - tr), b = abs(xc - tc);
        return (a == 1 && b == 2) || (a == 2 && b == 1);
    }
    int dr = tr - xr, dc = tc - xc;
    bool straight = (dr == 0 || dc == 0), diagonal = (abs(dr) == abs(dc));
    if (!straight && !diagonal) return false;
    if (kind == ROOK && !straight) return false;
    if (kind == BISHOP && !diagonal) return false;
    int sr = (dr > 0) - (dr < 0), sc = (dc > 0) - (dc < 0);
    for (int r = xr + sr, c = xc + sc; r != tr || c != tc; r += sr, c += sc)
        if (r * 8 + c == wk) return false;                      // bijeli kralj zaklanja liniju
    return true;
}

// Je li stanje "razumno" (u smislu teksta zadatka, prošireno na promaknute figure)?
static bool valid(int kind, int wk, int x, int bk, int side) {
    if (wk == x || wk == bk || x == bk) return false;
    if (adjacentSq[wk][bk]) return false;
    if (kind == PAWN && ((x >> 3) == 0 || (x >> 3) == 7)) return false;
    if (side == WHITE && attacks(kind, x, bk, wk)) return false; // crni ne smije biti u šahu
    return true;
}

// Broj legalnih poteza crnog kralja u stanju (kind, wk, x, bk), crni na potezu.
static int countBlackMoves(int kind, int wk, int x, int bk) {
    int cnt = 0;
    for (int t : kingTo[bk]) {
        if (t == wk || adjacentSq[t][wk]) continue;             // polje pod kontrolom bijelog kralja
        if (t == x) { cnt++; continue; }                        // uzimanje nebranjene figure
        if (!attacks(kind, x, t, wk)) cnt++;
    }
    return cnt;
}

int main() {
    for (int a = 0; a < 64; a++)
        for (int d = 0; d < 8; d++) {
            int r = (a >> 3) + DR[d], c = (a & 7) + DC[d];
            if (inside(r, c)) { adjacentSq[a][r * 8 + c] = true; kingTo[a].push_back(r * 8 + c); }
        }

    const int STATES = KINDS * 64 * 64 * 64 * 2;
    win.assign(STATES, 0);
    movesLeft.assign(STATES, 0);
    vector<int> queue_;                                         // red stanja čiji je ishod "pobjeda bijelog"
    queue_.reserve(STATES);

    // Početna stanja: crni na potezu. Mat = odmah izgubljeno; pat = remi (ništa ne radimo).
    for (int kind = 0; kind < KINDS; kind++)
        for (int wk = 0; wk < 64; wk++)
            for (int x = 0; x < 64; x++)
                for (int bk = 0; bk < 64; bk++) {
                    if (!valid(kind, wk, x, bk, BLACK)) continue;
                    int s = encode(kind, wk, x, bk, BLACK);
                    int cnt = countBlackMoves(kind, wk, x, bk);
                    movesLeft[s] = (unsigned char)cnt;
                    if (cnt == 0 && attacks(kind, x, bk, wk)) { win[s] = 1; queue_.push_back(s); }
                }

    // Bijelo stanje iz kojeg postoji potez u izgubljeno crno stanje je dobiveno.
    auto markWhite = [&](int kind, int wk, int x, int bk) {
        if (!valid(kind, wk, x, bk, WHITE)) return;
        int s = encode(kind, wk, x, bk, WHITE);
        if (!win[s]) { win[s] = 1; queue_.push_back(s); }
    };

    for (size_t head = 0; head < queue_.size(); head++) {
        int s = queue_[head];
        int side = s & 1, bk = (s >> 1) & 63, x = (s >> 7) & 63, wk = (s >> 13) & 63, kind = s >> 19;
        if (side == WHITE) {
            // Prethodnici: crni kralj je došao na bk s nekog susjednog polja p.
            // (Legalnost dolaska na bk slijedi iz toga što je stanje s razumno.)
            for (int p : kingTo[bk]) {
                if (!valid(kind, wk, x, p, BLACK)) continue;
                int q = encode(kind, wk, x, p, BLACK);
                if (win[q]) continue;
                if (--movesLeft[q] == 0) { win[q] = 1; queue_.push_back(q); }
            }
        } else {
            // Prethodnici: bijeli je zadnjim potezom napravio stanje s.
            // 1) potez kralja: kralj je stajao na susjednom polju p
            for (int p : kingTo[wk]) markWhite(kind, p, x, bk);
            // 2) potez figure
            int xr = x >> 3, xc = x & 7;
            if (kind == PAWN) {
                if (xr >= 2) markWhite(PAWN, wk, x - 8, bk);    // korak naprijed
                if (xr == 3 && x - 8 != wk && x - 8 != bk)      // dvokorak iz 2. reda
                    markWhite(PAWN, wk, x - 16, bk);
            } else {
                if (xr == 7) markWhite(PAWN, wk, x - 8, bk);    // promocija pješaka sa 7. reda
                if (kind == KNIGHT) {
                    for (int d = 0; d < 8; d++) {
                        int r = xr + NR[d], c = xc + NC[d];
                        if (inside(r, c)) markWhite(kind, wk, r * 8 + c, bk);
                    }
                } else {
                    for (int d = 0; d < 8; d++) {
                        if (!slides(kind, d)) continue;
                        for (int r = xr + DR[d], c = xc + DC[d]; inside(r, c); r += DR[d], c += DC[d]) {
                            int p = r * 8 + c;
                            if (p == wk || p == bk) break;      // linija je zatvorena
                            markWhite(kind, wk, p, bk);
                        }
                    }
                }
            }
        }
    }

    int t;
    if (scanf("%d", &t) != 1) return 0;
    while (t--) {
        char a[4], b[4], c[4], d[4];
        scanf("%3s %3s %3s %3s", a, b, c, d);
        int wk = (a[1] - '1') * 8 + (a[0] - 'a');
        int x = (b[1] - '1') * 8 + (b[0] - 'a');
        int bk = (c[1] - '1') * 8 + (c[0] - 'a');
        int side = (d[0] == 'w') ? WHITE : BLACK;
        puts(win[encode(PAWN, wk, x, bk, side)] ? "Win" : "Draw");
    }
    return 0;
}
