// 2nd Universal Cup, Stage 2: SPb – B "I Flipped The Calendar..."
// Broj redaka kalendara = broj dana u godini koji su ponedjeljak ili prvi dan mjeseca
// (svaki takav dan otvara točno jedan novi redak).
#include <bits/stdc++.h>
using namespace std;

// Prijestupna godina: djeljiva s 400, ili djeljiva s 4 ali ne sa 100.
static bool prijestupna(int g) {
    return g % 400 == 0 || (g % 4 == 0 && g % 100 != 0);
}

int main() {
    int y;
    if (scanf("%d", &y) != 1) return 0;

    // Dan u tjednu kao broj 0..6 (0 = ponedjeljak, ..., 6 = nedjelja).
    // 1. siječnja 1970. bio je četvrtak, dakle 3.
    int dan = 3;
    for (int g = 1970; g < y; g++)
        dan = (dan + (prijestupna(g) ? 366 : 365)) % 7;   // sada: 1. siječnja godine g + 1

    int duljina[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (prijestupna(y)) duljina[1] = 29;

    // Prođemo sve dane godine redom i brojimo one koji otvaraju novi redak.
    int redaka = 0;
    for (int m = 0; m < 12; m++) {
        for (int d = 1; d <= duljina[m]; d++) {
            if (d == 1 || dan == 0) redaka++;   // prvi u mjesecu ili ponedjeljak (oboje => i dalje +1)
            dan = (dan + 1) % 7;
        }
    }
    printf("%d\n", redaka);
    return 0;
}
