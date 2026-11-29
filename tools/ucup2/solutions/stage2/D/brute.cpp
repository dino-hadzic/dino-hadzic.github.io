// Brute force: potpuna pretraga. Redom po zbrojnim dijagonalama s = i + j biramo
// najviše jedno polje čija razlikovna dijagonala i - j još nije zauzeta.
// Ispisuje najveći broj lovaca i jedan takav raspored. Samo za male ploče.
#include <bits/stdc++.h>
using namespace std;

int n, m, najbolje = -1;
vector<pair<int, int>> trenutni, najboljiRaspored;
vector<char> zauzeta;   // zauzeta[i - j + m]

void trazi(int s) {
    if (s > n + m) {
        if ((int)trenutni.size() > najbolje) {
            najbolje = trenutni.size();
            najboljiRaspored = trenutni;
        }
        return;
    }
    trazi(s + 1);                                   // dijagonala s ostaje prazna
    for (int i = max(1, s - m); i <= min(n, s - 1); i++) {
        int j = s - i;
        if (zauzeta[i - j + m]) continue;
        zauzeta[i - j + m] = 1;
        trenutni.push_back({i, j});
        trazi(s + 1);
        trenutni.pop_back();
        zauzeta[i - j + m] = 0;
    }
}

int main() {
    scanf("%d %d", &n, &m);
    zauzeta.assign(n + m + 1, 0);
    trazi(2);
    printf("%d\n", najbolje);
    for (auto& [i, j] : najboljiRaspored) printf("%d %d\n", i, j);
}
