// UCup 2, Stage 3 (Binjiang), E. Robot Experiment
// Simuliramo naredbe redom. Kad robot prvi put ispituje neko polje, granamo se:
// polje je slobodno ili je na njemu prepreka. Kad ga ispituje ponovno, odgovor
// je već određen. Najviše 2^n grana, svaka završava jednim mogućim položajem.
#include <bits/stdc++.h>
using namespace std;

const int POMAK = 20;                 // koordinate su u [-20, 20]
const int VEL = 2 * POMAK + 1;

enum { NEPOZNATO = 0, SLOBODNO = 1, PREPREKA = 2 };

int n;
char s[32];
int stanje[VEL][VEL];                 // što u trenutnoj grani znamo o polju
bool moguce[VEL][VEL];                // može li robot završiti na polju

// Obradi naredbe i, i+1, ..., n-1 ako je robot trenutno na (x, y).
// Dubina rekurzije je najviše n <= 20.
void pretrazi(int i, int x, int y) {
    if (i == n) {
        moguce[x + POMAK][y + POMAK] = true;
        return;
    }
    int nx = x, ny = y;
    if (s[i] == 'L') nx--;
    else if (s[i] == 'R') nx++;
    else if (s[i] == 'D') ny--;
    else ny++;

    int &st = stanje[nx + POMAK][ny + POMAK];
    if (st == SLOBODNO) {             // već znamo da je slobodno: robot se pomiče
        pretrazi(i + 1, nx, ny);
    } else if (st == PREPREKA) {      // već znamo da je prepreka: robot ostaje
        pretrazi(i + 1, x, y);
    } else {                          // polje se ispituje prvi put: obje mogućnosti
        st = SLOBODNO;
        pretrazi(i + 1, nx, ny);
        st = PREPREKA;
        pretrazi(i + 1, x, y);
        st = NEPOZNATO;               // vraćanje unatrag (backtracking)
    }
}

int main() {
    if (scanf("%d %31s", &n, s) != 2) return 0;
    stanje[POMAK][POMAK] = SLOBODNO;  // u ishodištu sigurno nema prepreke
    pretrazi(0, 0, 0);

    // prolazak po x pa po y daje traženi poredak
    vector<pair<int, int>> odgovor;
    for (int x = 0; x < VEL; x++)
        for (int y = 0; y < VEL; y++)
            if (moguce[x][y]) odgovor.push_back({x - POMAK, y - POMAK});

    printf("%d\n", (int)odgovor.size());
    for (auto &p : odgovor) printf("%d %d\n", p.first, p.second);
    return 0;
}
