// Brute force: ista igra, ali potpuno drugačije izvedena.
// Vrijednost svake pozicije računa se ponavljanjem prolaza "unaprijed" (iz pozicije gledamo
// sve poteze) dok se ništa ne mijenja; ploča je eksplicitna matrica, potezi se generiraju
// izravno po šahovskim pravilima.
#include <bits/stdc++.h>
using namespace std;

struct Pos { int kind; int wr, wc, xr, xc, br, bc; int side; }; // kind: 'P','N','B','R','Q'
static const char KINDS[5] = {'P', 'N', 'B', 'R', 'Q'};
static unsigned char W[5][64][64][64][2]; // 1 = bijeli pobjeđuje

static bool ok(int r, int c) { return r >= 0 && r < 8 && c >= 0 && c < 8; }
static int kidx(char k) { for (int i = 0; i < 5; i++) if (KINDS[i] == k) return i; return -1; }
static unsigned char &val(const Pos &p) {
    return W[kidx(p.kind)][p.wr * 8 + p.wc][p.xr * 8 + p.xc][p.br * 8 + p.bc][p.side];
}

// polja na koja bijela figura može doći / koja napada, na ploči s oba kralja
// (crni kralj na (br,bc) ili odsutan ako br < 0)
static vector<pair<int,int>> reach(const Pos &p, int br, int bc) {
    vector<pair<int,int>> res;
    auto occ = [&](int r, int c) { return (r == p.wr && c == p.wc) || (r == br && c == bc); };
    if (p.kind == 'P') {
        if (ok(p.xr + 1, p.xc) && !occ(p.xr + 1, p.xc)) {
            res.push_back({p.xr + 1, p.xc});
            if (p.xr == 1 && !occ(p.xr + 2, p.xc)) res.push_back({p.xr + 2, p.xc});
        }
    } else if (p.kind == 'N') {
        for (int dr = -2; dr <= 2; dr++) for (int dc = -2; dc <= 2; dc++)
            if (abs(dr) + abs(dc) == 3 && ok(p.xr + dr, p.xc + dc) && !occ(p.xr + dr, p.xc + dc))
                res.push_back({p.xr + dr, p.xc + dc});
    } else {
        for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++) {
            if (!dr && !dc) continue;
            bool diag = dr && dc;
            if (p.kind == 'R' && diag) continue;
            if (p.kind == 'B' && !diag) continue;
            for (int r = p.xr + dr, c = p.xc + dc; ok(r, c) && !occ(r, c); r += dr, c += dc)
                res.push_back({r, c});
        }
    }
    return res;
}

// je li polje (r,c) napadnuto bijelom figurom ako je crni kralj maknut s ploče
static bool attacked(const Pos &p, int r, int c) {
    for (auto &q : reach(p, -1, -1)) if (q.first == r && q.second == c) return true;
    return false;
}
static bool kingsTouch(int r1, int c1, int r2, int c2) { return max(abs(r1 - r2), abs(c1 - c2)) <= 1; }

static bool reasonable(const Pos &p) {
    if (p.wr == p.xr && p.wc == p.xc) return false;
    if (p.wr == p.br && p.wc == p.bc) return false;
    if (p.xr == p.br && p.xc == p.bc) return false;
    if (p.kind == 'P' && (p.xr == 0 || p.xr == 7)) return false;
    if (kingsTouch(p.wr, p.wc, p.br, p.bc)) return false;
    if (p.side == 0 && attacked(p, p.br, p.bc)) return false;
    return true;
}

// nova vrijednost pozicije na temelju trenutačnih vrijednosti sljedbenika
static unsigned char evaluate(const Pos &p) {
    if (p.side == 0) {
        for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++) {
            if (!dr && !dc) continue;
            Pos q = p; q.wr += dr; q.wc += dc; q.side = 1;
            if (!ok(q.wr, q.wc)) continue;
            if (q.wr == p.xr && q.wc == p.xc) continue;
            if (kingsTouch(q.wr, q.wc, p.br, p.bc)) continue;
            if (val(q)) return 1;
        }
        for (auto &m : reach(p, p.br, p.bc)) {
            Pos q = p; q.xr = m.first; q.xc = m.second; q.side = 1;
            if (p.kind == 'P' && q.xr == 7) {
                for (char k : {'N', 'B', 'R', 'Q'}) { q.kind = k; if (val(q)) return 1; }
            } else if (val(q)) return 1;
        }
        return 0;
    }
    int moves = 0;
    for (int dr = -1; dr <= 1; dr++) for (int dc = -1; dc <= 1; dc++) {
        if (!dr && !dc) continue;
        int r = p.br + dr, c = p.bc + dc;
        if (!ok(r, c)) continue;
        if (kingsTouch(r, c, p.wr, p.wc)) continue;
        if (r == p.xr && c == p.xc) return 0;      // uzme figuru: goli kraljevi, remi
        if (attacked(p, r, c)) continue;
        moves++;
        Pos q = p; q.br = r; q.bc = c; q.side = 0;
        if (!val(q)) return 0;
    }
    if (moves == 0) return attacked(p, p.br, p.bc) ? 1 : 0; // mat ili pat
    return 1;
}

int main() {
    for (int ki = 4; ki >= 0; ki--) {              // promaknute figure prije pješaka
        vector<Pos> all;
        for (int w = 0; w < 64; w++) for (int x = 63; x >= 0; x--) for (int b = 0; b < 64; b++)
            for (int s = 0; s < 2; s++) {
                Pos p{KINDS[ki], w / 8, w % 8, x / 8, x % 8, b / 8, b % 8, s};
                if (reasonable(p)) all.push_back(p);
            }
        bool changed = true;
        while (changed) {
            changed = false;
            for (auto &p : all) {
                unsigned char &v = val(p);
                if (v) continue;
                if (evaluate(p)) { v = 1; changed = true; }
            }
        }
    }
    int t; scanf("%d", &t);
    while (t--) {
        char a[4], b[4], c[4], d[4];
        scanf("%3s %3s %3s %3s", a, b, c, d);
        Pos p{'P', a[1] - '1', a[0] - 'a', b[1] - '1', b[0] - 'a', c[1] - '1', c[0] - 'a', d[0] == 'w' ? 0 : 1};
        puts(val(p) ? "Win" : "Draw");
    }
}
