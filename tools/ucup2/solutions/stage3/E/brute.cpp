// Brute force: isprobamo SVE karte prepreka i za svaku doslovno simuliramo robota.
// Robot ne može izaći iz pravokutnika [-#L, #R] x [-#D, #U], pa su bitna samo
// polja tog pravokutnika (osim ishodišta). Radi za mali n (do 25 bitnih polja).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    string s;
    cin >> n >> s;
    int cl = 0, cr = 0, cd = 0, cu = 0;
    for (char c : s) {
        if (c == 'L') cl++;
        if (c == 'R') cr++;
        if (c == 'D') cd++;
        if (c == 'U') cu++;
    }
    int w = cl + cr + 1, h = cd + cu + 1;
    int polja = w * h;
    if (polja > 26) { fprintf(stderr, "prevelik ulaz za brute\n"); return 1; }
    int ishodiste = cl * h + cd;                 // indeks polja (0, 0)
    set<pair<int, int>> rez;
    for (long long maska = 0; maska < (1LL << polja); maska++) {
        if (maska >> ishodiste & 1) continue;    // u ishodištu nema prepreke
        int x = 0, y = 0;
        for (char c : s) {
            int nx = x, ny = y;
            if (c == 'L') nx--;
            if (c == 'R') nx++;
            if (c == 'D') ny--;
            if (c == 'U') ny++;
            int id = (nx + cl) * h + (ny + cd);
            if (!(maska >> id & 1)) { x = nx; y = ny; }
        }
        rez.insert({x, y});
    }
    printf("%d\n", (int)rez.size());
    for (auto &p : rez) printf("%d %d\n", p.first, p.second);
    return 0;
}
